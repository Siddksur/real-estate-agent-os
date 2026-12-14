#!/usr/bin/env python3
"""Match contacts across two CRM exports by normalized email and phone.

Read-only with respect to the CRMs: it only reads exported files.

Inputs (JSON Lines, one contact per line), default under re-team/crm/raw/:
  crm_a.jsonl   fields used: id, name or firstName/lastName, emails (list or string), phones (list or string)
  crm_b.jsonl   same shape (convert your export to this shape first)

Output: re-team/crm/contact_map.csv

Usage:
  python match_contacts.py --a raw/crm_a.jsonl --b raw/crm_b.jsonl --out contact_map.csv \
      --label-a HighLevel --label-b FollowUpBoss
"""
from __future__ import annotations

import argparse
import csv
import json
import re
from collections import defaultdict
from pathlib import Path

PLACEHOLDER_PHONES = {"5555555555", "0000000000", "1111111111", "1234567890"}


def norm_email(v):
    if not v:
        return None
    s = str(v).strip().lower()
    return s if "@" in s else None


def norm_phone(v):
    if not v:
        return None
    d = re.sub(r"\D", "", str(v))
    if len(d) == 11 and d.startswith("1"):
        d = d[1:]
    elif len(d) > 10:
        d = d[-10:]
    if len(d) < 7 or d in PLACEHOLDER_PHONES:
        return None
    return d


def as_list(v):
    if v is None:
        return []
    if isinstance(v, list):
        out = []
        for x in v:
            if isinstance(x, dict):
                out.append(x.get("value") or x.get("email") or x.get("phone") or x.get("normalized"))
            else:
                out.append(x)
        return out
    return [v]


def unique(seq):
    seen, out = set(), []
    for x in seq:
        if x and x not in seen:
            seen.add(x)
            out.append(x)
    return out


def name_of(c):
    n = c.get("name") or " ".join(x for x in [c.get("firstName"), c.get("lastName")] if x)
    return (n or "").strip()


def load(path):
    rows = {}
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            c = json.loads(line)
            c["_emails"] = unique(norm_email(e) for e in as_list(c.get("emails") or c.get("email")))
            c["_phones"] = unique(norm_phone(p) for p in as_list(c.get("phones") or c.get("phone")))
            rows[str(c["id"])] = c
    return rows


def names_conflict(a, b):
    ta = set(re.findall(r"[a-z0-9]+", a.lower()))
    tb = set(re.findall(r"[a-z0-9]+", b.lower()))
    return bool(ta and tb and ta.isdisjoint(tb))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--a", required=True)
    ap.add_argument("--b", required=False, help="omit to de-duplicate a single CRM")
    ap.add_argument("--out", default="contact_map.csv")
    ap.add_argument("--label-a", default="A")
    ap.add_argument("--label-b", default="B")
    args = ap.parse_args()

    a = load(args.a)
    b = load(args.b) if args.b else {}

    parent = {}

    def find(x):
        parent.setdefault(x, x)
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(x, y):
        rx, ry = find(x), find(y)
        if rx != ry:
            parent[ry] = rx

    index = defaultdict(list)
    for side, data in (("a", a), ("b", b)):
        for cid, c in data.items():
            node = f"{side}:{cid}"
            find(node)
            for k in c["_emails"]:
                index["e:" + k].append(node)
            for k in c["_phones"]:
                index["p:" + k].append(node)
    for nodes in index.values():
        for x, y in zip(nodes, nodes[1:]):
            union(x, y)

    groups = defaultdict(lambda: {"a": [], "b": []})
    for node in list(parent):
        side, cid = node.split(":", 1)
        groups[find(node)][side].append(cid)

    counts = defaultdict(int)
    rows = []
    for g in groups.values():
        ga, gb = unique(g["a"]), unique(g["b"])
        status = "both" if ga and gb else (f"{args.label_a}-only" if ga else f"{args.label_b}-only")
        counts[status] += 1
        flags = []
        if len(ga) > 1:
            flags.append("dup_in_" + args.label_a)
        if len(gb) > 1:
            flags.append("dup_in_" + args.label_b)
        na = unique(name_of(a[i]) for i in ga)
        nb = unique(name_of(b[i]) for i in gb)
        ea = unique(e for i in ga for e in a[i]["_emails"])
        eb = unique(e for i in gb for e in b[i]["_emails"])
        pa = unique(p for i in ga for p in a[i]["_phones"])
        pb = unique(p for i in gb for p in b[i]["_phones"])
        if ga and gb:
            if any(names_conflict(x, y) for x in na for y in nb):
                flags.append("name_conflict")
            if ea and eb and set(ea) != set(eb):
                flags.append("email_set_differs")
            if pa and pb and set(pa) != set(pb):
                flags.append("phone_set_differs")
        if not (ea or eb or pa or pb):
            flags.append("no_email_or_phone")
        rows.append({
            "status": status,
            f"{args.label_a}_ids": "|".join(ga),
            f"{args.label_b}_ids": "|".join(gb),
            f"{args.label_a}_names": " | ".join(na),
            f"{args.label_b}_names": " | ".join(nb),
            "emails": "|".join(unique(ea + eb)),
            "phones": "|".join(unique(pa + pb)),
            "flags": "|".join(flags),
        })

    rows.sort(key=lambda r: r["status"])
    out = Path(args.out)
    with out.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()) if rows else ["status"])
        w.writeheader()
        w.writerows(rows)
    print(f"Loaded {len(a)} from {args.label_a}, {len(b)} from {args.label_b}")
    print(f"Wrote {out} with {len(rows)} person-rows")
    for k, v in sorted(counts.items()):
        print(f"  {k}: {v}")
    print(f"  rows with flags: {sum(1 for r in rows if r['flags'])}")


if __name__ == "__main__":
    main()

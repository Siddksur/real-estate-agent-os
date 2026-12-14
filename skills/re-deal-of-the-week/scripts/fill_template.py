#!/usr/bin/env python3
"""Fill templates/template.html from a weekly picks JSON file.

The locked layout stays in the template. A weekly run only supplies data.

Usage:
  python fill_template.py picks.json --output draft-YYYY-MM-DD.html
  python fill_template.py picks.json --template ../templates/template.html
"""
from __future__ import annotations

import argparse
import html as html_lib
import json
import re
import sys
from pathlib import Path

DASHES = ("\u2014", "\u2013")
PROTECTED = ("{{email.unsubscribe_link}}",)  # sending-tool merge tags left intact
URL_KEYS = {"LOGO_URL", "HERO_IMAGE_URL", "BOOKING_URL"}
RAW_KEYS = URL_KEYS | {"ACCENT_COLOR"}
ADDRESSY = re.compile(
    r"\bmls\s*#?\s*[A-Z]?\d{5,}\b"
    r"|\b[A-Z]\d{7,}\b"
    r"|\b\d{1,5}\s+[A-Za-z]+\s+(Street|St|Avenue|Ave|Road|Rd|Boulevard|Blvd|Drive|Dr|Court|Ct|Crescent|Cres|Circle|Cir|Lane|Ln|Way|Place|Pl|Terrace|Trail)\b",
    re.I,
)
OFFER_WORDS = re.compile(r"offer date|offers? (anytime|reviewed|on)|pre-?emptive|bully", re.I)


def fail(msg: str) -> None:
    print(msg, file=sys.stderr)
    raise SystemExit(1)


def text(v, field):
    if v is None or not str(v).strip():
        fail(f"Missing required field: {field}")
    s = str(v).strip()
    if any(d in s for d in DASHES):
        fail(f"Em or en dash in {field}. Use a comma, period or hyphen.")
    return s


def values_from(data: dict) -> dict:
    hero = data.get("hero") or {}
    brand = data.get("brand") or {}
    bullets = hero.get("bullets") or []
    if len(bullets) != 3:
        fail("hero.bullets must have exactly 3 items")
    v = {
        "LOGO_URL": text(brand.get("logo_url"), "brand.logo_url"),
        "TEAM_NAME": text(brand.get("footer_line_1", "").split("|")[0] or "Logo", "brand.footer_line_1"),
        "ACCENT_COLOR": text(brand.get("accent_color"), "brand.accent_color"),
        "BOOKING_URL": text(brand.get("booking_url"), "brand.booking_url"),
        "SIGNOFF": text(brand.get("signoff"), "brand.signoff"),
        "FOOTER_LINE_1": text(brand.get("footer_line_1"), "brand.footer_line_1"),
        "FOOTER_LINE_2": text(brand.get("footer_line_2"), "brand.footer_line_2"),
        "HERO_DESCRIPTOR": text(hero.get("descriptor"), "hero.descriptor"),
        "HERO_IMAGE_URL": text(hero.get("image_url"), "hero.image_url"),
        "HERO_PRICE": text(hero.get("price"), "hero.price"),
        "HERO_TYPE_LINE": text(hero.get("type_line"), "hero.type_line"),
        "HERO_BULLET_1": text(bullets[0], "hero.bullets[0]"),
        "HERO_BULLET_2": text(bullets[1], "hero.bullets[1]"),
        "HERO_BULLET_3": text(bullets[2], "hero.bullets[2]"),
        "HERO_DETAILS": text(hero.get("details"), "hero.details"),
    }
    if not re.fullmatch(r"#[0-9A-Fa-f]{6}", v["ACCENT_COLOR"]):
        fail("brand.accent_color must look like #RRGGBB")
    for k, s in v.items():
        if k in RAW_KEYS or k.startswith("FOOTER"):
            continue
        if ADDRESSY.search(s):
            print(f"Warning: {k} may contain a street address or MLS number", file=sys.stderr)
        if OFFER_WORDS.search(s):
            fail(f"Offer-date language found in {k}; remove it.")
    subject = data.get("subject", "")
    phrase = data.get("subject_phrase", "Deal of the")
    if subject and phrase not in subject:
        fail(f"Subject must contain the exact phrase '{phrase}'")
    return v


def fill(template: str, v: dict) -> str:
    tokens = {}
    for i, tag in enumerate(PROTECTED):
        tok = f"__PROTECTED_{i}__"
        tokens[tok] = tag
        template = template.replace(tag, tok)
    for k, s in v.items():
        needle = "{{" + k + "}}"
        if needle not in template:
            continue
        template = template.replace(needle, s if k in RAW_KEYS else html_lib.escape(s, quote=True))
    left = re.findall(r"\{\{[A-Z][A-Z0-9_]+\}\}", template)
    if left:
        fail("Unfilled placeholders: " + ", ".join(sorted(set(left))))
    if "mailto:" in template.lower():
        fail("mailto links are not allowed in the teaser")
    for tok, tag in tokens.items():
        template = template.replace(tok, tag)
    return template


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("picks_json")
    ap.add_argument("--template", default=str(Path(__file__).resolve().parent.parent / "templates" / "template.html"))
    ap.add_argument("--output")
    a = ap.parse_args()
    data = json.loads(Path(a.picks_json).read_text(encoding="utf-8"))
    out = fill(Path(a.template).read_text(encoding="utf-8"), values_from(data))
    if a.output:
        Path(a.output).write_text(out, encoding="utf-8")
        print(f"Wrote {a.output}")
    else:
        sys.stdout.write(out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

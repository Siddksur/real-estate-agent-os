"""Small standard-library helpers; no network access."""
import argparse
import datetime as dt
import json
import math
import statistics
import sys
from pathlib import Path

def require(condition, message):
    if not condition:
        raise ValueError(message)

def number(x, name, *, positive=False, nonnegative=False):
    require(isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x), f"{name}: finite number required")
    require(not positive or x > 0, f"{name}: positive required")
    require(not nonnegative or x >= 0, f"{name}: nonnegative required")
    return x

def ident(x, name):
    require(isinstance(x, str) and x.strip(), f"{name}: nonempty string required")
    return x.strip()

def date(x):
    require(isinstance(x, str), "date must be YYYY-MM-DD")
    d = dt.date.fromisoformat(x)
    require(d.isoformat() == x, "date must be YYYY-MM-DD")
    return d

def timestamp(x):
    d = dt.datetime.fromisoformat(x)
    require(d.utcoffset() is not None, "timestamp must include UTC offset")
    return d

def summary(values):
    return {"n": len(values), "mean": statistics.mean(values) if values else None,
            "median": statistics.median(values) if values else None,
            "min": min(values) if values else None, "max": max(values) if values else None}

def cli(func):
    p = argparse.ArgumentParser(description=func.__doc__)
    p.add_argument("input", type=Path)
    p.add_argument("-o", "--output", type=Path)
    args = p.parse_args()
    try:
        data = json.loads(args.input.read_text(encoding="utf-8"))
        result = json.dumps(func(data), indent=2, ensure_ascii=False, allow_nan=False) + "\n"
        if args.output:
            require(args.output.resolve() != args.input.resolve(), "output cannot overwrite input")
            with args.output.open("x", encoding="utf-8") as f:
                f.write(result)
        else:
            print(result, end="")
    except (ValueError, TypeError, KeyError, AttributeError, OSError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        sys.exit(2)

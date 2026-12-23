"""Compare symbol master snapshots by validated ISIN and identify venue-symbol conflicts."""

import argparse
import json
import sys
from datetime import date, datetime, timedelta, timezone
from decimal import Decimal, InvalidOperation
from collections import defaultdict, Counter
from bisect import bisect_right
import re

def number(value):
    if isinstance(value, bool) or value is None:
        raise ValueError("expected finite number")
    try:
        n = Decimal(str(value))
    except (InvalidOperation, TypeError):
        raise ValueError(f"invalid number: {value!r}") from None
    if not n.is_finite():
        raise ValueError("non-finite number")
    return n

def positive(value):
    x = number(value)
    if x <= 0:
        raise ValueError("expected positive number")
    return x

def stamp(value):
    try:
        t = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except (ValueError, AttributeError):
        raise ValueError(f"invalid timestamp: {value!r}") from None
    if t.tzinfo is None or t.utcoffset() is None:
        raise ValueError("timestamps must include a UTC offset")
    return t.astimezone(timezone.utc)

def day(value):
    return date.fromisoformat(value)

def fmt(value):
    return format(value, "f")


def valid_isin(value):
    if not isinstance(value,str) or not re.fullmatch(r"[A-Z]{2}[A-Z0-9]{9}[0-9]",value):
        return False
    digits=''.join(str(int(c,36)) if c.isalpha() else c for c in value)
    return sum((int(x)* (2 if i%2 else 1))//10+(int(x)*(2 if i%2 else 1))%10
               for i,x in enumerate(reversed(digits)))%10==0

def audit(data):
    issues, sides={},{}
    keys=defaultdict(set)
    for side in ("left","right"):
        by_isin=defaultdict(set)
        for row in data[side]:
            isin=row["isin"].strip().upper()
            key=(row["venue"].strip().upper(),row["symbol"].strip().upper())
            if not all(key):
                raise ValueError("blank venue or symbol")
            if not valid_isin(isin):
                issues[("invalid",side,*key)]={"type":"invalid_isin","side":side,"key":list(key)}
                continue
            by_isin[isin].add(key)
            keys[key].add(isin)
        sides[side]=by_isin
    for key,ids in sorted(keys.items()):
        if len(ids)>1:
            issues[("conflict",*key)]={"type":"alias_conflict","key":list(key),"isins":sorted(ids)}
    matches=[]
    for isin in sorted(set(sides["left"]) | set(sides["right"])):
        l=sides["left"].get(isin,set())
        r=sides["right"].get(isin,set())
        matches.append({"isin":isin,"left":[list(x) for x in sorted(l)],"right":[list(x) for x in sorted(r)],
                        "status":"both" if l and r else "left_only" if l else "right_only"})
    return {"matches":matches,"issues":list(issues.values())}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("input", help="JSON input file or - for stdin")
    args = p.parse_args()
    try:
        if args.input == "-":
            data = json.load(sys.stdin)
        else:
            with open(args.input, encoding="utf-8") as source:
                data = json.load(source)
        result = audit(data)
        print(json.dumps(result, indent=2, sort_keys=True))
        return int(bool(result.get("issues")))
    except (ValueError, TypeError, KeyError, InvalidOperation, OSError, OverflowError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

if __name__ == "__main__":
    sys.exit(main())

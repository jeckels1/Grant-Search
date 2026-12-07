#!/usr/bin/env python3
"""Rebuild data/grants.json from the tracker sheet.

Input: the JSON answer of a Claude Docs readCells call on the Grants tab
(range A1:P300), saved to a file. Its "rows" map row numbers to cell lists;
row 1 is the header. The stack, goal and tracker link in data/grants.json are
kept as they are. Usage:

    python3 scripts/sheet_to_json.py grants-read.json [data/grants.json]
"""
import datetime
import json
import sys


def cell(v):
    if isinstance(v, dict):
        if "formula" in v:
            return cell(v.get("value"))
        if "date" in v:
            return v["date"]
        if "shown" in v:
            return v["shown"]
        if "markdown" in v:
            return v["markdown"]
        return ""
    if v is None:
        return ""
    if isinstance(v, float) and v.is_integer():
        return int(v)
    return v


def main():
    src = json.load(open(sys.argv[1]))
    src = src.get("value", src)
    out_path = sys.argv[2] if len(sys.argv) > 2 else "data/grants.json"
    rows = src["rows"]
    header = [cell(h) for h in rows["1"]]
    grants = []
    for key in sorted((k for k in rows if k != "1"), key=int):
        vals = [cell(v) for v in rows[key]] + [""] * len(header)
        g = {h: vals[i] for i, h in enumerate(header) if h and h != "Days left"}
        if g.get("Funder"):
            grants.append(g)
    data = json.load(open(out_path))
    data["grants"] = grants
    data["updated"] = datetime.date.today().isoformat()
    with open(out_path, "w") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
        f.write("\n")
    print(f"{len(grants)} grants written to {out_path}")


if __name__ == "__main__":
    main()

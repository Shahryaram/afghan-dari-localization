#!/usr/bin/env python3
"""Prototype Afghan Dari checker.

Flags prohibited Iranian terms, Iranian month names, Arabic yeh/kaf,
and mixed digit sets. This is a warning tool, not a final editor.
"""
from pathlib import Path
import argparse, re, sys

IRANIAN_MONTHS = ["فروردین","اردیبهشت","خرداد","تیر","مرداد","شهریور","مهر","آبان","آذر","دی","بهمن","اسفند"]

def load_terms(path):
    terms=[]
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        line=line.strip()
        if line and not line.startswith("#"):
            terms.append(line)
    return terms

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("file", help="UTF-8 text file to check, or - for stdin")
    ap.add_argument("--terms", default="data/prohibited-iranian-terms.txt")
    args=ap.parse_args()
    text=sys.stdin.read() if args.file=="-" else Path(args.file).read_text(encoding="utf-8")
    issues=[]
    for term in load_terms(args.terms):
        if term in text:
            issues.append(f"prohibited-term: {term}")
    for month in IRANIAN_MONTHS:
        if re.search(r"(?<!\S)"+re.escape(month)+r"(?!\S)", text):
            issues.append(f"iranian-month: {month}")
    if "ي" in text:
        issues.append("arabic-yeh: use ی U+06CC")
    if "ك" in text:
        issues.append("arabic-kaf: use ک U+06A9")
    digit_sets=sum(bool(re.search(p,text)) for p in [r"[0-9]",r"[۰-۹]",r"[٠-٩]"])
    if digit_sets>1:
        issues.append("mixed-digits: choose one policy per document")
    if issues:
        print("\n".join(sorted(set(issues))))
        return 1
    print("OK: no prototype checker issues found")
    return 0

if __name__=="__main__":
    raise SystemExit(main())

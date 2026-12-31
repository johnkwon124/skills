#!/usr/bin/env python3
"""fact-gate mechanical lint (v1.3), deterministic checks, no model involvement.

Usage:
    python3 lint.py <file.docx|file.txt|file.md> [--mode generic|onepager] [--json]

Exit code 0 = no FAIL findings. Exit code 1 = at least one FAIL.
WARN findings do not affect exit code but must be reviewed in Step 2.
"""
import sys, re, json, argparse

REL_DATE_EN = re.compile(
    r"\b(this|next|last)\s+(year|summer|spring|fall|autumn|winter|quarter|month|half)\b"
    r"|\blater this year\b|\bearly next year\b|\bby year[- ]?end\b"
    r"|\bin the coming (months|weeks|years)\b|\bin the near (term|future)\b",
    re.IGNORECASE)
REL_DATE_KR = re.compile(
    r"\uc62c\ud574|\ub0b4\ub144|\uc791\ub144|\uc62c\s?\uc5ec\ub984|\uc62c\s?\uaca8\uc6b8|\uc62c\s?\uc0c1\ubc18\uae30|\uc62c\s?\ud558\ubc18\uae30|\ub0b4\ub144\s?\ucd08|\ub0b4\ub144\s?\ub9d0|\uc5f0\ub0b4|\uc870\ub9cc\uac04|\uba38\uc9c0\uc54a\uc544")

FIGURE = re.compile(r"\$\s?\d|\d+(\.\d+)?\s?%|\b\d{1,3}(,\d{3})+\b|\b\d+(\.\d+)?\s?(MW|GW|kW|MWh|GWh|million|billion)\b", re.IGNORECASE)
SOURCE_MARK = re.compile(r"\(Company-stated\)|\(unverified\)|\(source[:\s]|\[S\d+\]|according to|per\s+[A-Z]", re.IGNORECASE)

EM_DASH = re.compile("\u2014")
THESIS_BAD = re.compile("\ud22c\uc790\\s*\ud14c\uc81c")
THESIS_ANY = re.compile("\ud14c\uc81c")
PROCESS_PATTERNS = re.compile(
    "\uc6d0\ub798\ub294|\uc7ac\ud655\uc778 (\uacb0\uacfc|\ud6c4)|\uc218\uc815 \uc774\ub825|\uba87 \ucc28\ub840|\uc7ac\uc791\uc5c5"
    "|\uc774\ubc88 \uac1c\uc815|\uac1c\uc815\uc5d0\uc11c \uc81c\uc678|\uc815\uc815\ud588|\uc815\uc815\ud558\uc600"
    "|\uac80\uc218 \uacb0\uacfc|\ud329\ud2b8\uccb4\ud06c \uacb0\uacfc|\uad50\ucc28 \uac80\uc99d(\ud588|\ud558\uc600)")
# AUDIT_VOICE: audit-style phrasing that reports what was or was not verified instead of analysing it.
AUDIT_PATTERNS = re.compile(
    "\ubbf8\ud655\uc778|\ud655\uc778\uc774 \ub418\uc9c0 \uc54a|\ud655\uc778\ub418\uc9c0 \uc54a|\ud655\uc778\ud558\uc9c0 \ubabb|\ud655\uc778 \ud544\uc694|\ud655\uc778 \uc694\ub9dd"
    "|\uc11c\uba74(\uc73c\ub85c)? \ud655\uc778|\uc5f4\ub78c\ud558\uc9c0 \ubabb|\ub370\uc774\ud130\ub8f8"
    "|\ub0b4\ubd80 \ubb38\uc11c v\\d|\uacf5\uac1c \uc790\ub8cc\uc5d0\uc11c \ud655\uc778|not disclosed|not in public materials",
    re.IGNORECASE)

ONEPAGER_SECTIONS = ["Market Pain Points", "Solution", "How It Works",
                     "Funding", "Founders", "Key Milestones"]
ONEPAGER_FOOTER = "Prepared by"


def extract_text(path):
    if path.lower().endswith(".docx"):
        from docx import Document
        doc = Document(path)
        parts = [p.text for p in doc.paragraphs]
        for t in doc.tables:
            for row in t.rows:
                for c in row.cells:
                    parts.append(c.text)
        # footers
        for section in doc.sections:
            for p in section.footer.paragraphs:
                parts.append(p.text)
        return "\n".join(parts)
    with open(path, encoding="utf-8") as f:
        return f.read()


def lint(text, mode="generic"):
    findings = []

    def ctx(s, a, b):
        return re.sub(r"\s+", " ", s[max(0, a - 40):b + 40]).strip()

    # 1. Relative date expressions \u2014 always FAIL
    for rx in (REL_DATE_EN, REL_DATE_KR):
        for m in rx.finditer(text):
            findings.append({"rule": "REL_DATE", "severity": "FAIL",
                             "match": m.group(0), "context": ctx(text, m.start(), m.end())})

    # 1b. Global writing standard (v1.3)
    for m in EM_DASH.finditer(text):
        findings.append({"rule": "EM_DASH", "severity": "FAIL",
                         "match": "U+2014", "context": ctx(text, m.start(), m.end())})
    for m in THESIS_BAD.finditer(text):
        findings.append({"rule": "THESIS_TERM", "severity": "FAIL",
                         "match": m.group(0), "context": ctx(text, m.start(), m.end())})
    for m in THESIS_ANY.finditer(text):
        if not THESIS_BAD.match(text[max(0, m.start() - 4):m.end()].lstrip()) and not THESIS_BAD.search(text[max(0, m.start() - 4):m.end()]):
            findings.append({"rule": "THESIS_TERM", "severity": "WARN",
                             "match": m.group(0), "context": ctx(text, m.start(), m.end())})
    for m in PROCESS_PATTERNS.finditer(text):
        findings.append({"rule": "PROCESS_NARRATION", "severity": "WARN",
                         "match": m.group(0), "context": ctx(text, m.start(), m.end())})
    for m in AUDIT_PATTERNS.finditer(text):
        findings.append({"rule": "AUDIT_VOICE", "severity": "WARN",
                         "match": m.group(0), "context": ctx(text, m.start(), m.end())})

    # 2. Figures without any source marker on the same line \u2014 WARN (verifier must resolve)
    for line in text.splitlines():
        if FIGURE.search(line) and not SOURCE_MARK.search(line):
            findings.append({"rule": "UNSOURCED_FIGURE", "severity": "WARN",
                             "match": line.strip()[:140]})

    # 3. Mode-specific structure checks
    if mode == "onepager":
        low = text.lower()
        for h in ONEPAGER_SECTIONS:
            if h.lower() not in low:
                findings.append({"rule": "MISSING_SECTION", "severity": "FAIL", "match": h})
        if ONEPAGER_FOOTER.lower() not in low:
            findings.append({"rule": "MISSING_FOOTER", "severity": "FAIL", "match": ONEPAGER_FOOTER})

    rules = {}
    for f in findings:
        rules[f["rule"]] = rules.get(f["rule"], 0) + 1
    summary = {
        "rules": rules,
        "fail": sum(1 for f in findings if f["severity"] == "FAIL"),
        "warn": sum(1 for f in findings if f["severity"] == "WARN"),
        "tags": {
            "company_stated": len(re.findall(r"\(Company-stated\)", text, re.IGNORECASE)),
            "unverified": len(re.findall(r"\(unverified\)", text, re.IGNORECASE)),
        },
    }
    return {"summary": summary, "findings": findings}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("file")
    ap.add_argument("--mode", default="generic", choices=["generic", "onepager"])
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    report = lint(extract_text(args.file), args.mode)
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        s = report["summary"]
        print(f"FAIL: {s['fail']}  WARN: {s['warn']}  "
              f"(Company-stated): {s['tags']['company_stated']}  (unverified): {s['tags']['unverified']}")
        for f in report["findings"]:
            print(f"[{f['severity']}] {f['rule']}: {f.get('context', f['match'])}")
    sys.exit(1 if report["summary"]["fail"] > 0 else 0)


if __name__ == "__main__":
    main()

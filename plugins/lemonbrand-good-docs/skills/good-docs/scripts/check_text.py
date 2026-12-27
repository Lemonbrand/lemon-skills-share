#!/usr/bin/env python3
"""Flag the writing habits that make a document read like filler.

    python3 check_text.py draft.md [more files]        warnings, always exit 0
    python3 check_text.py --strict draft.md            exit 1 on any flag
    python3 check_text.py --brand brand-card.md draft.md   also flag your own "Words to avoid"

It flags, it does not fix. Read each flag and decide: some are fine in context.
Works on .md, .txt and .html (tags are stripped).
"""
import re
import sys

CHECKS = [
    ("DASH", r"[—–]|&mdash;|&ndash;", "Long dashes read as machine-written to many readers. Use a colon, a comma or parentheses."),
    ("FILLER", r"\b(?:it'?s|it is)\s+worth\s+(?:noting|mentioning)\b", "Say the thing."),
    ("FILLER", r"\b(?:in today'?s\s+(?:fast-paced|digital)\s+world|let'?s\s+dive\s+in|without\s+further\s+ado)\b", "Cut."),
    ("FILLER", r"\b(?:here'?s\s+the\s+thing|the\s+bottom\s+line|at\s+the\s+end\s+of\s+the\s+day|needless\s+to\s+say)\b", "Cut."),
    ("FILLER", r"\b(?:in\s+order\s+to)\b", "Usually just 'to'."),
    ("POLISH", r"\b(?:genuinely|truly|really|very|incredibly|extremely|basically|essentially|fundamentally|ultimately|arguably|notably|furthermore|moreover)\b", "Polish word. Usually cut."),
    ("BUZZWORD", r"\b(?:leverage|seamless(?:ly)?|robust|holistic|synerg\w*|paradigm|game-?changer|cutting-edge|best-in-class|world-class|delve|unlock|empower|revolutioni[sz]e)\b", "Say what it does in plain words."),
    ("HEDGE", r"\b(?:it\s+seems\s+that|it\s+could\s+be\s+argued|to\s+some\s+extent|in\s+some\s+ways)\b", "Commit or cut."),
    ("VAGUE NUMBER", r"\b(?:many|several|numerous|a\s+lot\s+of|significant(?:ly)?)\b", "Is there a real number? Use it, with its source."),
]


def strip_html(t):
    t = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", t, flags=re.S | re.I)
    return re.sub(r"<[^>]+>", "\n", t)


def avoid_words(brand):
    try:
        text = open(brand, encoding="utf-8").read()
    except OSError:
        return []
    m = re.search(r"##\s*Words to avoid\s*\n(.*?)(?:\n##|\Z)", text, re.S | re.I)
    if not m:
        return []
    return [w.strip() for w in m.group(1).splitlines() if w.strip() and not w.strip().startswith("(")]


def scan(path, extra):
    text = open(path, encoding="utf-8").read()
    if path.endswith((".html", ".htm")):
        text = strip_html(text)
    hits, fence = [], False
    checks = CHECKS + [("YOUR LIST", r"\b" + re.escape(w) + r"\b", "On your Words to avoid list.") for w in extra]
    for i, line in enumerate(text.split("\n"), 1):
        if line.strip().startswith("```"):
            fence = not fence
            continue
        if fence or line.lstrip().startswith(">"):
            continue
        for label, pat, note in checks:
            for m in re.finditer(pat, line, re.I):
                hits.append(f"{path}:{i}  {label}: \"{m.group(0)}\"  {note}")
    for n, para in enumerate(re.split(r"\n\s*\n", text), 1):
        words = len(para.split())
        if words > 120 and not para.lstrip().startswith(("|", "-", "*")):
            hits.append(f"{path}: paragraph {n} has {words} words. Split it or cut it.")
    total = len(text.split())
    return hits, total


def main(argv):
    strict = "--strict" in argv
    argv = [a for a in argv if a != "--strict"]
    extra = []
    if "--brand" in argv:
        i = argv.index("--brand")
        extra = avoid_words(argv[i + 1])
        del argv[i:i + 2]
    if not argv:
        print(__doc__)
        return 2
    count = 0
    for p in argv:
        hits, total = scan(p, extra)
        for h in hits:
            print(h)
        print(f"{p}: {total} words, {len(hits)} flags")
        count += len(hits)
    return 1 if strict and count else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

"""Count the spoken words of a Missing Page script.md and where each line starts.

Usage: python story_lines.py <script.md> [--part N]
Prints one row per spoken line (number, words, % position and ~second at line start, text),
then the first two sentences, the total words and an estimated length. Self-check: python story_lines.py --test
"""
import re, sys

# Algenib at tempo 1.1, 36 finished Shorts S10-S45: 0.275-0.348 s per spoken word, median 0.311
SEC_PER_WORD = (0.275, 0.311, 0.348)
ROW = re.compile(r"^\s*(?:\|\s*(\d+[a-z]?)\s*\|\s*(.*?)\s*\|.*|(\d+[a-z]?)\.\s+(.*)|-\s+(\d+[a-z]?)\.\s+(.*))$")


def script_section(text, part=None):
    """The spoken-lines section: '## The script…' or '## Part N/…'."""
    head = rf"## Part {part}\b" if part else r"## (?:The script|Part 1\b)"
    m = re.search(head + r"[^\n]*\n(.*?)(?=\n## |\Z)", text, re.S)
    if not m:
        sys.exit("no '## The script' / '## Part N' section found")
    return m.group(1)


def spoken(txt):
    if txt.lstrip().startswith("~~"):  # struck-out (cut) line
        return ""
    txt = re.sub(r"\(added[^)]*\)|`\[[A-Z ]+\]`|\[[A-Z ]+\]|\*\*|`|/", " ", txt)
    return " ".join(txt.split())


def lines(section):
    out = []
    for ln in section.splitlines():
        m = ROW.match(ln)
        if not m:
            continue
        num, txt = next((g, h) for g, h in zip(m.groups()[::2], m.groups()[1::2]) if g)
        if txt.strip().lower() in ("line", "---"):
            continue
        s = spoken(txt)
        if s:
            out.append((num, s))
    return out


def table(rows):
    total = sum(len(s.split()) for _, s in rows)
    done, res = 0, []
    for num, s in rows:
        w = len(s.split())
        res.append((num, w, round(100 * done / total), s))
        done += w
    return total, res


def sentences(rows):
    """All sentences in spoken order; a sentence may run over several lines."""
    return re.split(r"(?<=[.!?])[\"”’]?\s+", " ".join(r[-1] for r in rows))


def main(argv):
    if argv[:1] == ["--test"]:
        sample = "## The script\n| # | Line | ~time |\n|---|---|---|\n| 1 | Every night, / she set **two** plates. | 0 s |\n| 2 | `[NAK]` \"Eat.\" | 3 s |\n| ~~3~~ | ~~cut line~~ | |\n## Next"
        total, rows = table(lines(script_section(sample)))
        assert total == 7 and [r[0] for r in rows] == ["1", "2"] and rows[1][2] == 86, rows
        assert sentences(rows) == ["Every night, she set two plates.", '"Eat."'], sentences(rows)
        print("ok")
        return
    part = int(argv[argv.index("--part") + 1]) if "--part" in argv else None
    total, rows = table(lines(script_section(open(argv[0], encoding="utf-8").read(), part)))
    before = 0
    for num, w, pct, s in rows:
        flag = "  <-- long" if w > 20 else ""
        print(f"{num:>4} {w:>3}w {pct:>3}% ~{before * SEC_PER_WORD[1]:>2.0f}s  {s}{flag}")
        before += w
    for name, s in zip(("first", "second"), sentences(rows)):
        print(f"{name} sentence: {len(s.split())} words: {s}")
    lo, mid, hi = (round(total * k) for k in SEC_PER_WORD)
    print(f"\ntotal {total} words -> ~{mid} s (range {lo}-{hi} s at tempo 1.1; target ~63 s = ~200 words, never under 60 s)")


if __name__ == "__main__":
    main(sys.argv[1:])

import glob, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ghslug import github_anchor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "BOOK.md")

FRONT = [
    "# Process Digital Twins",
    "",
    "**What they are, how they break, and what it costs to build one.**",
    "",
    "A practitioner's book in fifteen chapters, written from twenty years on",
    "the process side of the chemical industry. Originally serialised in",
    "Chinese on WeChat; this file is the continuous English edition, one",
    "book rather than a feed of posts.",
    "",
    "Z. Adams",
    "",
    "---",
    "",
    "A glossary of the terms used in this book, with the Chinese original "
    "against the English rendering, is in [glossary.md](glossary.md). An "
    "index of where each named concept is discussed is in "
    "[INDEX.md](INDEX.md).",
    "",
    "## Contents",
    "",
]


def slug_title(path):
    text = open(path, encoding="utf-8").read()
    m = re.search(r"^# (.+)$", text, re.M)
    return m.group(1) if m else os.path.basename(path)


def main():
    files = sorted(glob.glob(os.path.join(ROOT, "chapters", "*.md")))
    out = list(FRONT)
    for f in files:
        t = slug_title(f)
        out.append("- [" + t + "](#" + github_anchor(t) + ")")
    out += ["", "---", ""]
    for f in files:
        text = open(f, encoding="utf-8").read()
        text = text.replace("](../figures/", "](figures/").replace("](../TRANSLATION.md)", "](TRANSLATION.md)")
        out.append(text.rstrip())
        out += ["", "---", ""]
    open(OUT, "w", encoding="utf-8").write("\n".join(out))
    print("BOOK.md:", len(files), "chapters")


if __name__ == "__main__":
    main()

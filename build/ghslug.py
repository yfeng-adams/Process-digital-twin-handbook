#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""GitHub-compatible heading anchors, shared by make_book.py and make_index.py.

GitHub's slugger (github-slugger) works like this:
  1. lowercase the heading text;
  2. drop every character that is not a letter, a digit, a mark,
     "-" (hyphen), "_" (underscore) or " " (space) — punctuation and
     symbols are removed, including the em dash;
  3. replace each remaining space with "-".

The order matters: "Chapter 1 — Title" becomes "chapter-1--title",
with two hyphens, because the em dash is removed but the two spaces
around it each turn into a hyphen. Collapsing runs of non-alphanumeric
characters into one hyphen (the obvious implementation) produces
anchors that do not resolve on GitHub.
"""


def github_anchor(text):
    out = []
    for ch in text.lower():
        if ch in " -_":
            out.append(ch)
        elif ch.isalnum():
            out.append(ch)
    return "".join(out).replace(" ", "-")
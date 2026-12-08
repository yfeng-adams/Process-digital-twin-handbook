#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build book.html and book.epub from chapters/*.md. No third-party deps.

    python3 build/build_book.py

Outputs
    book.html   one self-contained file, images inlined as base64, print-ready
    book.epub   EPUB 3, one XHTML file per chapter, images inside the zip
"""
import base64
import glob
import html
import os
import re
import shutil
import sys
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHAP = os.path.join(ROOT, "chapters")
FIG = os.path.join(ROOT, "figures")

# --- EDIT THESE THREE LINES, then run build/build_book.py -------------------
# Keep them in step with CITATION.cff, which carries the same three values.
TITLE = "Process Digital Twins"
SUBTITLE = "What they are, how they break, and what it costs to build one"
AUTHOR = "Z. Adams"
# -------------------------------------------------------------------------

LB = re.escape("[")
RB = re.escape("]")

COMBINED = re.compile(
    "!" + LB + "(?P<imgalt>[^" + LB + "]*)" + RB + r"\((?P<imgsrc>[^)]+)\)"
    "|" + LB + "(?P<atext>[^" + LB + "]+)" + RB + r"\((?P<aurl>[^)]+)\)"
    r"|\*\*(?P<btext>[^*]+)\*\*"
    r"|(?<!\*)\*(?P<itext>[^*\n]+)\*(?!\*)"
    r"|`(?P<ctext>[^`]+)`"
    r"|\$(?P<mtext>[^$\n]+)\$")


def inline(s):
    out = []
    pos = 0
    for m in COMBINED.finditer(s):
        if m.start() > pos:
            out.append(html.escape(s[pos:m.start()]))
        g = m.groupdict()
        if g["imgalt"] is not None:
            out.append("\x00IMG\x01" + g["imgalt"] + "\x01" + g["imgsrc"] + "\x02")
        elif g["atext"] is not None:
            out.append('<a href="' + html.escape(g["aurl"]) + '">'
                       + html.escape(g["atext"]) + "</a>")
        elif g["btext"] is not None:
            out.append("<strong>" + html.escape(g["btext"]) + "</strong>")
        elif g["itext"] is not None:
            out.append("<em>" + html.escape(g["itext"]) + "</em>")
        elif g["ctext"] is not None:
            out.append("<code>" + html.escape(g["ctext"]) + "</code>")
        else:
            out.append('<span class="math">' + html.escape(g["mtext"]) + "</span>")
        pos = m.end()
    out.append(html.escape(s[pos:]))
    return "".join(out)


def split_row(line):
    line = line.strip()
    if line.startswith("|"):
        line = line[1:]
    if line.endswith("|"):
        line = line[:-1]
    return [c.strip() for c in line.split("|")]


def is_table_row(s):
    if not s.startswith("|"):
        return False
    body = s.strip("| ")
    return all(set(c) <= set(" :|-") for c in body) and "-" in body


def md_to_html(md, figure=None):
    """Convert the Markdown subset this book uses into HTML.

    figure is a callable (alt, src) -> html used for standalone images.
    """
    lines = md.split("\n")
    out = []
    i = 0
    para = []

    def flush():
        if para:
            out.append("<p>" + inline(" ".join(para)) + "</p>")
            del para[:]

    while i < len(lines):
        line = lines[i]
        s = line.strip()
        if not s:
            flush()
            i += 1
            continue
        if figure and s.startswith("!["):
            j = s.find("](")
            if j > 0 and s.endswith(")"):
                flush()
                out.append(figure(s[2:j], s[j + 2:-1]))
                i += 1
                continue
        if s.startswith("|") and i + 1 < len(lines) and is_table_row(lines[i + 1].strip()):
            flush()
            head = split_row(s)
            i += 2
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append(split_row(lines[i].strip()))
                i += 1
            out.append("<table><thead><tr>")
            for c in head:
                out.append("<th>" + inline(c) + "</th>")
            out.append("</tr></thead><tbody>")
            for r in rows:
                out.append("<tr>")
                for c in r:
                    out.append("<td>" + inline(c) + "</td>")
                out.append("</tr>")
            out.append("</tbody></table>")
            continue
        m = re.match(r"^(#{1,4})\s+(.*)$", s)
        if m:
            flush()
            lvl = len(m.group(1))
            out.append("<h" + str(lvl) + ">" + inline(m.group(2)) + "</h" + str(lvl) + ">")
            i += 1
            continue
        if s.startswith(">"):
            flush()
            buf = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                buf.append(lines[i].strip().lstrip(">").strip())
                i += 1
            out.append("<blockquote><p>" + inline(" ".join(buf)) + "</p></blockquote>")
            continue
        if re.match(r"^([-*]|\d+\.)\s+", s):
            flush()
            ordered = bool(re.match(r"^\d+\.\s", s))
            items = []
            while i < len(lines) and re.match(r"^([-*]|\d+\.)\s+", lines[i].strip()):
                items.append(re.sub(r"^([-*]|\d+\.)\s+", "", lines[i].strip()))
                i += 1
            tag = "ol" if ordered else "ul"
            out.append("<" + tag + ">")
            for it in items:
                out.append("<li>" + inline(it) + "</li>")
            out.append("</" + tag + ">")
            continue
        if re.match(r"^(-{3,}|\*{3,}|_{3,})$", s):
            flush()
            out.append("<hr/>")
            i += 1
            continue
        para.append(s)
        i += 1
    flush()
    return "\n".join(out)


CSS = """
:root { --ink:#1c1c1c; --mut:#5b6570; --acc:#C0492B; }
html { font-size: 17px; }
body { font-family: Georgia, 'Iowan Old Style', 'Songti SC', serif;
       line-height: 1.72; color: var(--ink); margin: 0;
       max-width: 42em; margin-inline: auto; padding: 2.5em 1.4em; }
h1, h2, h3, h4 { font-family: -apple-system, 'Helvetica Neue', Arial, sans-serif;
       line-height: 1.28; color: #14202b; margin: 1.7em 0 .55em; }
h1 { font-size: 1.9em; margin-top: 0; }
h2 { font-size: 1.34em; border-left: 4px solid var(--acc); padding-left: .55em; }
h3 { font-size: 1.1em; color: #2b3a48; }
h4 { font-size: 1em; color: var(--mut); }
p { margin: 0 0 1.05em; text-align: justify; hyphens: auto; }
blockquote { margin: 1.2em 0; padding: .75em 1em; background: #faf6f4;
       border-left: 3px solid var(--acc); font-style: italic; color: #3a4450; }
blockquote p { margin: 0; text-align: left; }
table { border-collapse: collapse; width: 100%; margin: 1.3em 0; font-size: .82em;
       font-family: -apple-system, 'Helvetica Neue', Arial, sans-serif; }
th { background: #f4ece8; border: 1px solid #d9d9d9; padding: .4em .55em;
       text-align: left; vertical-align: top; }
td { border: 1px solid #d9d9d9; padding: .4em .55em; vertical-align: top; }
th p, td p { margin: 0; text-align: left; }
img { max-width: 100%; height: auto; display: block; margin: 1.4em auto .4em; }
figure { margin: 1.6em 0; }
figcaption { font-size: .78em; color: var(--mut); text-align: center;
       font-family: -apple-system, 'Helvetica Neue', Arial, sans-serif; }
code { font-family: 'SF Mono', Menlo, Consolas, monospace; font-size: .88em;
       background: #f2f3f5; padding: .08em .3em; border-radius: 3px; }
.math { font-family: 'Latin Modern Math', Cambria, Georgia, serif;
       font-style: italic; }
hr { border: none; border-top: 1px solid #e2e2e2; margin: 2em 0; }
a { color: #1d5fa8; }
.chap { break-before: page; page-break-before: always; }
.toc li { margin: .18em 0; }
@media print {
  html { font-size: 11.5pt; }
  body { max-width: none; padding: 0; }
  h2, h3 { break-after: avoid; page-break-after: avoid; }
  table, img, blockquote { break-inside: avoid; page-break-inside: avoid; }
  .chap { break-before: page; page-break-before: always; }
  a { color: inherit; text-decoration: none; }
}
"""


# Reading order. The display title of each chapter is taken from the
# chapter file's own H1 ("# Chapter N — Title"), so the HTML and EPUB
# headings cannot drift away from the Markdown.
ORDER = [
    "00-preface",
    "01-strata",
    "02-foundations",
    "03-industry-map",
    "04-mechanistic-technology",
    "05-data-technology",
    "06-data-driven-modelling",
    "07-quantum-chemistry",
    "08-reaction-kinetics",
    "09-micro-twins",
    "10-world-models",
    "11-worldview",
    "12-emergence-and-organicity",
    "13-constitution-of-statistics",
    "14-three-futures",
    "15-if-ns-were-solved",
]


def split_h1(md, slug):
    """Split "# Chapter N — Title" into ("Chapter N", "Title")."""
    first = md.split("\n", 1)[0]
    m = re.match(r"^#\s+(.+?)\s+—\s+(.+)$", first)
    if m:
        return m.group(1), m.group(2)
    return "Chapter", slug


def load_chapters():
    chaps = []
    for slug in ORDER:
        path = os.path.join(CHAP, slug + ".md")
        if not os.path.exists(path):
            print("warning: missing chapter " + slug + ".md, skipped",
                  file=sys.stderr)
            continue
        md = open(path, encoding="utf-8").read()
        kind, name = split_h1(md, slug)
        md = re.sub(r"^# .*\n", "", md, count=1)
        chaps.append({"slug": slug, "kind": kind, "name": name, "md": md.strip()})
    return chaps


def data_uri(path):
    ext = os.path.splitext(path)[1].lower()
    mime = {"png": "image/png", "jpg": "image/jpeg", "gif": "image/gif",
            "svg": "image/svg+xml"}.get(ext.lstrip("."), "application/octet-stream")
    with open(path, "rb") as fh:
        return "data:" + mime + ";base64," + base64.b64encode(fh.read()).decode()


def resolve_img(src, base):
    if src.startswith(("http://", "https://", "data:")):
        return src
    return os.path.normpath(os.path.join(base, src))


HTML_TMPL = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1"/>
<title>%(title)s</title>
<style>%(css)s</style>
</head>
<body>
<header>
<h1>%(title)s</h1>
<p><strong>%(subtitle)s</strong></p>
<p>%(author)s</p>
</header>
<nav><h2>Contents</h2><ul class="toc">
%(toc)s
</ul></nav>
%(body)s
</body>
</html>
"""


def build_html(chaps):
    toc = []
    body = []

    def figure(alt, src):
        return ('<figure><img alt="' + html.escape(alt) + '" src="'
                + data_uri(resolve_img(src, FIG)) + '"/>'
                '<figcaption>' + html.escape(alt) + "</figcaption></figure>")

    for c in chaps:
        title = c["kind"] + " — " + c["name"]
        toc.append('<li><a href="#' + c["slug"] + '">'
                   + html.escape(title) + "</a></li>")
        h = md_to_html(c["md"], figure)
        body.append('<section class="chap" id="' + c["slug"] + '"><h1>'
                    + html.escape(title) + "</h1>" + h + "</section>")
    return HTML_TMPL % {
        "title": html.escape(TITLE),
        "subtitle": html.escape(SUBTITLE),
        "author": html.escape(AUTHOR),
        "css": CSS,
        "toc": "\n".join(toc),
        "body": "\n".join(body),
    }


XHTML_TMPL = """<?xml version="1.0" encoding="utf-8"?>
<!DOCTYPE html>
<html xmlns="http://www.w3.org/1999/xhtml" xml:lang="en">
<head>
<meta charset="utf-8"/>
<title>%(title)s</title>
<link rel="stylesheet" type="text/css" href="../style.css"/>
</head>
<body>
%(body)s
</body>
</html>
"""

NAV_TMPL = """<?xml version="1.0" encoding="utf-8"?>
<!DOCTYPE html>
<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" xml:lang="en">
<head><meta charset="utf-8"/><title>%(title)s</title></head>
<body>
<nav epub:type="toc" id="toc"><h1>Contents</h1><ol>
%(items)s
</ol></nav>
</body>
</html>
"""

NCX_TMPL = """<?xml version="1.0" encoding="utf-8"?>
<ncx xmlns="http://www.daisy.org/z3986/2005/ncx/" version="2005-1">
<head><meta name="dtb:uid" content="%(title)s"/><meta name="dtb:depth" content="2"/>
<meta name="dtb:totalPageCount" content="0"/><meta name="dtb:maxPageNumber" content="0"/></head>
<docTitle><text>%(title)s</text></docTitle>
<navMap>
%(items)s
</navMap>
</ncx>
"""


OPF_TMPL = """<?xml version="1.0" encoding="utf-8"?>
<package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="pub-id">
<metadata xmlns:dc="http://purl.org/dc/elements/1.1/">
  <dc:identifier id="pub-id">%(uid)s</dc:identifier>
  <dc:title>%(title)s</dc:title>
  <dc:creator>%(author)s</dc:creator>
  <dc:language>en</dc:language>
  <dc:description>%(subtitle)s</dc:description>
  <meta property="dcterms:modified">%(modified)s</meta>
</metadata>
<manifest>
%(manifest)s
</manifest>
<spine toc="ncx">
%(spine)s
</spine>
</package>
"""


def build_epub(chaps, out_path):
    import datetime
    import uuid
    import xml.sax.saxutils as sx

    items = []
    spine = []
    used_images = {}

    def img_map(src):
        if src.startswith(("http://", "https://", "data:")):
            return src
        p = resolve_img(src, FIG)
        if p not in used_images:
            ext = os.path.splitext(p)[1].lower().lstrip(".")
            used_images[p] = "images/img%03d.%s" % (len(used_images) + 1, ext)
        return "../" + used_images[p]

    def figure(alt, src):
        return ('<figure><img alt="' + sx.escape(alt) + '" src="'
                + img_map(src) + '"/>'
                '<figcaption>' + sx.escape(alt) + "</figcaption></figure>")

    files = {}
    for c in chaps:
        h = md_to_html(c["md"], figure)
        title = c["kind"] + " — " + c["name"]
        files["text/" + c["slug"] + ".xhtml"] = XHTML_TMPL % {
            "title": sx.escape(title),
            "css": CSS,
            "body": h,
        }
        items.append((c["slug"], title))
        spine.append(c["slug"])

    # nav.xhtml and toc.ncx live in OEBPS/text/ together with the chapter
    # files, so their links are plain filenames relative to that directory.
    files["text/nav.xhtml"] = NAV_TMPL % {
        "title": sx.escape(TITLE),
        "items": "\n".join('<li><a href="' + slug + '.xhtml">'
                            + sx.escape(name) + "</a></li>" for slug, name in items),
    }
    files["text/toc.ncx"] = NCX_TMPL % {
        "title": sx.escape(TITLE),
        "items": "\n".join(
            '<navPoint id="' + slug + '" playOrder="' + str(i + 1) + '">'
            "<navLabel><text>" + sx.escape(name) + "</text></navLabel>"
            '<content src="' + slug + '.xhtml"/></navPoint>'
            for i, (slug, name) in enumerate(items)),
    }

    manifest = ['<item id="nav" href="text/nav.xhtml" media-type="application/xhtml+xml" properties="nav"/>',
                '<item id="ncx" href="text/toc.ncx" media-type="application/x-dtbncx+xml"/>',
                '<item id="css" href="style.css" media-type="text/css"/>']
    for slug, name in items:
        manifest.append('<item id="' + slug + '" href="text/' + slug
                        + '.xhtml" media-type="application/xhtml+xml"/>')
    for src, name in used_images.items():
        ext = os.path.splitext(name)[1].lower().lstrip(".")
        mime = {"png": "image/png", "jpg": "image/jpeg",
                "svg": "image/svg+xml"}.get(ext, "image/png")
        manifest.append('<item id="' + name.replace("/", "_") + '" href="'
                        + name + '" media-type="' + mime + '"/>')

    opf = OPF_TMPL % {
        "title": sx.escape(TITLE),
        "subtitle": sx.escape(SUBTITLE),
        "author": sx.escape(AUTHOR),
        "uid": "urn:uuid:" + str(uuid.uuid4()),
        "modified": datetime.datetime.now(datetime.timezone.utc)
                    .strftime("%Y-%m-%dT%H:%M:%SZ"),
        "manifest": "\n".join(manifest),
        "spine": "\n".join('<itemref idref="' + s + '"/>' for s in spine),
    }
    files["content.opf"] = opf
    files["style.css"] = CSS

    container = ('<?xml version="1.0" encoding="UTF-8"?>\n'
                 '<container version="1.0" '
                 'xmlns="urn:oasis:names:tc:opendocument:xmlns:container">\n'
                 "  <rootfiles>\n"
                 '    <rootfile full-path="OEBPS/content.opf" '
                 'media-type="application/oebps-package+xml"/>\n'
                 "  </rootfiles>\n</container>\n")

    if os.path.exists(out_path):
        os.remove(out_path)
    with zipfile.ZipFile(out_path, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr(zipfile.ZipInfo("mimetype"), "application/epub+zip",
                   compress_type=zipfile.ZIP_STORED)
        z.writestr("META-INF/container.xml", container)
        for name, data in files.items():
            z.writestr("OEBPS/" + name, data.encode("utf-8"))
        for src, name in used_images.items():
            z.write(src, "OEBPS/" + name)
    return out_path


def main():
    chaps = load_chapters()
    hpath = os.path.join(ROOT, "book.html")
    open(hpath, "w", encoding="utf-8").write(build_html(chaps))
    print("book.html  %.1f KB" % (os.path.getsize(hpath) / 1024))
    epub = build_epub(chaps, os.path.join(ROOT, "book.epub"))
    print("book.epub  %.1f KB" % (os.path.getsize(epub) / 1024))


if __name__ == "__main__":
    main()

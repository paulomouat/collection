#!/usr/bin/env python3
"""Checks local links in the site: broken hrefs and srcs, missing #anchors,
duplicate ids, and composer pages that composerlist.html does not link to.
Run from anywhere: python3 check-links.py. Exits 1 if it finds a problem."""
import glob, os, re, sys, urllib.parse

root = os.path.dirname(os.path.abspath(__file__))
os.chdir(root)
problems = []
pages = glob.glob("*.html") + glob.glob("contempworks/*.html")
text = {}
for f in pages:
    with open(f, encoding="utf-8", errors="replace") as fh:
        text[f] = fh.read()

def ids(t):
    return re.findall(r'\bid="([^"]+)"', t)

for f, t in text.items():
    base = os.path.dirname(f)
    found = ids(t)
    for i in set(found):
        if found.count(i) > 1:
            problems.append(f"{f}: duplicate id {i!r}")
    for h in re.findall(r'(?:href|src)="([^"]+)"', t):
        if re.match(r"(https?:|mailto:)", h):
            continue
        path, _, frag = urllib.parse.unquote(h).partition("#")
        target = os.path.normpath(os.path.join(base, path)) if path else f
        if not os.path.exists(target):
            problems.append(f"{f}: broken link {h!r}")
        elif frag and target in text and frag not in ids(text[target]) and frag != "top":
            problems.append(f"{f}: missing anchor {h!r}")

listed = {urllib.parse.unquote(h) for h in re.findall(r'href="([^"#]+\.html)"', text["contempworks/composerlist.html"])}
for f in pages:
    name = os.path.basename(f)
    if f.startswith("contempworks/") and name != "composerlist.html" and name not in listed:
        problems.append(f"{f}: not linked from composerlist.html")

print("\n".join(problems) or "No problems found.")
sys.exit(1 if problems else 0)

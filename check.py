#!/usr/bin/env python3
"""Pre-push checks: python3 check.py (run from the repo root). Exits 1 on any problem."""
import glob, os, re, sys

read = {p: open(p).read() for p in sorted(glob.glob("**/*.html", recursive=True))}
read = {p: s for p, s in read.items() if 'http-equiv="refresh"' not in s}  # skip redirect stubs
read = {p: s for p, s in read.items() if not re.match(r"google[0-9a-f]+\.html$", p)}  # skip Search Console verification file
pages = sorted(read)
errors = []

def block(s, start, end):
    i = s.index(start)
    return re.sub(r' aria-current="page"', "", s[i:s.index(end, i)])

# header and footer must be identical on every page
for tag in ("header", "footer"):
    blocks = {p: block(s, f"<{tag}>", f"</{tag}>") for p, s in read.items()}
    base = blocks["index.html"]
    errors += [f"{p}: {tag} differs from index.html" for p, b in blocks.items() if b != base]

# internal links, assets and anchors
def target(u):
    u = u.split("#")[0].split("?")[0]
    return (u + "index.html" if u.endswith("/") else u).lstrip("/")
ids = {p: set(re.findall(r'id="([^"]+)"', s)) for p, s in read.items()}
for p, s in read.items():
    for u in re.findall(r'(?:href|src)="(/[^"]*)"', s):
        t = target(u)
        if t and not os.path.exists(t) and not t.startswith("assets/team/"):  # team photos optional; initials show until added
            errors.append(f"{p}: missing file for {u}")
        elif "#" in u and t in ids and u.split("#")[1] not in ids[t]:
            errors.append(f"{p}: missing anchor {u}")

# sitemap lists every public page and nothing else
sm = set(re.findall(r"<loc>https://jarvix.in(/[^<]*)</loc>", open("sitemap.xml").read()))
def url(p): return "/" if p == "index.html" else "/" + p.replace("index.html", "")
public = {url(p) for p in pages if p not in ("404.html", "thank-you/index.html")}
errors += [f"sitemap: {u} is listed but has no page" for u in sorted(sm - public - {"/thank-you/"})]
errors += [f"sitemap: {u} is missing" for u in sorted(public - sm)]

# every blog filter chip must match at least one post
blog = read["blog/index.html"]
used = {t for tags in re.findall(r'data-tags="([^"]+)"', blog) for t in tags.split()}
errors += [f"blog filter chip '{c}' matches no post" for c in re.findall(r'data-tag="([^"]+)"', blog) if c and c not in used]

# the RSS feed lists every post
feed = open("feed.xml").read()
errors += [f"feed.xml: {p} is missing" for p in pages if p.startswith("blog/") and p != "blog/index.html" and url(p) + "<" not in feed]

# no third-party font requests (privacy policy promises none)
errors += [f"{p}: missing <script src=\"/theme.js\">" for p, s in read.items() if "/theme.js" not in s]
errors += [f"{p}: loads Google Fonts" for p, s in read.items() if "fonts.googleapis.com" in s]

print("\n".join(errors) if errors else f"OK: {len(pages)} pages checked")
sys.exit(1 if errors else 0)

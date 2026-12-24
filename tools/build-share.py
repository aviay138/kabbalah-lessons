#!/usr/bin/env python3
"""Generates one small share page per lesson (l/<id>.html) with Open Graph tags
and the summary text, plus sitemap.xml. Run after changing lessons.json:
    python3 tools/build-share.py
"""
import json, os, re, html
BASE = "https://razin.avihaydigital.com/"
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
d = json.load(open(os.path.join(root, "lessons.json"), encoding="utf-8"))
def clean(s):
    s = re.sub(r'([א-ת])"(?=[א-ת])', r'\1״', s)
    s = re.sub(r"(^|[\s(])([א-ת]{1,2})'", r'\1\2׳', s)
    return s
os.makedirs(os.path.join(root, "l"), exist_ok=True)
urls = [BASE]
for l in d["lessons"]:
    title = clean(re.sub(r'^זהר(?![א-ת])', 'זוהר', l["title"]))
    sm = l.get("summary") or {}
    lead = clean(sm.get("lead", "") if isinstance(sm, dict) else "")
    desc = lead or f"שיעור בנושא {clean(l['topic'])} מפי הרב אברהם גיא"
    body = ""
    if isinstance(sm, dict):
        for sec in sm.get("sections", []):
            body += f"<h2>{html.escape(clean(sec.get('h','')))}</h2>" + "".join(f"<p>{html.escape(clean(p))}</p>" for p in sec.get("p", []))
    page = f"""<!doctype html>
<html lang="he" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)} · רזין</title>
<meta name="description" content="{html.escape(desc, quote=True)}">
<link rel="canonical" href="{BASE}l/{l['id']}.html">
<meta property="og:type" content="article"><meta property="og:site_name" content="רזין">
<meta property="og:title" content="{html.escape(title, quote=True)} · רזין">
<meta property="og:description" content="{html.escape(desc, quote=True)}">
<meta property="og:url" content="{BASE}l/{l['id']}.html"><meta property="og:image" content="{BASE}img/share.jpg?v=3"><meta property="og:image:type" content="image/jpeg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:locale" content="he_IL">
<meta name="twitter:card" content="summary_large_image">
<script>location.replace('../#/l/{l['id']}')</script></head>
<body><h1>{html.escape(title)}</h1><p>{html.escape(desc)}</p>{body}
<p><a href="../#/l/{l['id']}">לשיעור באתר רזין</a></p></body></html>"""
    open(os.path.join(root, "l", f"{l['id']}.html"), "w", encoding="utf-8").write(page)
    urls.append(f"{BASE}l/{l['id']}.html")
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{u}</loc></url>\n" for u in urls) + "</urlset>\n"
open(os.path.join(root, "sitemap.xml"), "w", encoding="utf-8").write(sm)
open(os.path.join(root, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n")
print("pages:", len(d["lessons"]))

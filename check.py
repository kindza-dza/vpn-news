#!/usr/bin/env python3
"""Проверка репозитория: формат постов и повторы ссылок."""
import glob, json, re, sys
from html.parser import HTMLParser
bad = []
def norm(u):
    return re.sub(r"^https?://(www\.)?", "", re.sub(r"[?#].*$", "", u.lower())).rstrip("/")
class P(HTMLParser):
    def __init__(s): super().__init__(); s.st = []; s.hrefs = []
    def handle_starttag(s, t, a):
        if t not in ("b", "i", "a", "u", "s", "code", "blockquote"): bad.append("тег " + t)
        s.st.append(t)
        if t == "a": s.hrefs.append(dict(a).get("href", ""))
    def handle_endtag(s, t):
        if not s.st or s.st.pop() != t: bad.append("незакрытый тег " + t)
seen = {}
for f in sorted(glob.glob("posts/*.json")) + sorted(glob.glob("reserve/[0-9]*.json")):
    d = json.load(open(f))
    p = P(); p.feed(d["text"]); p.close()
    if p.st: bad.append(f + ": незакрытые теги")
    if not 50 <= len(d["text"]) <= 3800: bad.append(f + ": длина")
    if f.startswith("posts/") and d.get("date") != f[6:-5]: bad.append(f + ": date")
    links = {norm(u) for u in d.get("links", [])}
    if {norm(u) for u in p.hrefs} - links: bad.append(f + ": ссылка из текста не указана в links")
    old = [l for l in links if l in seen]
    if old and (not d.get("followup") or len(old) == len(links)): bad.append(f"{f}: повтор {old}")
    for l in links: seen[l] = f
for n in json.load(open("reserve/index.json")):
    json.load(open("reserve/" + n))
json.load(open("history.json"))
print("\n".join(bad) or "OK"); sys.exit(bool(bad))

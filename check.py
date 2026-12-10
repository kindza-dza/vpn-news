#!/usr/bin/env python3
"""Проверка репозитория: формат, объём, источники и повторы."""
import glob, json, re, sys
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
from html.parser import HTMLParser
bad = []
def norm(u):
    return re.sub(r"^https?://(www\.)?", "", re.sub(r"[?#].*$", "", u.lower())).rstrip("/")
class P(HTMLParser):
    def __init__(s): super().__init__(); s.st = []; s.hrefs = []; s.text = ""
    def handle_starttag(s, t, a):
        if t not in ("b", "i", "a", "u", "s", "code", "blockquote"): bad.append("тег " + t)
        s.st.append(t)
        if t == "a": s.hrefs.append(dict(a).get("href", ""))
    def handle_endtag(s, t):
        if not s.st or s.st.pop() != t: bad.append("незакрытый тег " + t)
    def handle_data(s, d): s.text += d
seen, titles = {}, {}
for f in sorted(glob.glob("posts/*.json")) + sorted(glob.glob("reserve/[0-9]*.json")):
    d = json.load(open(f, encoding='utf-8'))
    p = P(); p.feed(d["text"]); p.close()
    n = len(p.text)
    if p.st: bad.append(f + ": незакрытые теги")
    if f.startswith("posts/"):
        name = f[6:-5]
        if d.get("date") != name: bad.append(f + ": date")
        if name.endswith("-tip"):
            if not 150 <= n <= 900: bad.append(f"{f}: совет должен быть 150-900 знаков, сейчас {n}")
            t = p.text.split("\n")[2].strip().lower()
            if t in titles: bad.append(f"{f}: тема совета уже была в {titles[t]}")
            titles[t] = f
        elif name >= "2026-12-04":
            if not 2200 <= n <= 3800: bad.append(f"{f}: новости должны быть 2200-3800 видимых знаков, сейчас {n}")
            if len(set(d.get("sources", []))) < 5: bad.append(f + ": в sources нужно минимум 5 изученных сайтов")
    elif not 50 <= n <= 3800: bad.append(f + ": длина")
    links = {norm(u) for u in d.get("links", [])}
    if {norm(u) for u in p.hrefs} - links: bad.append(f + ": ссылка из текста не указана в links")
    old = [l for l in links if l in seen]
    if old and (not d.get("followup") or len(old) == len(links)): bad.append(f"{f}: повтор {old}")
    for l in links: seen[l] = f
for n in json.load(open("reserve/index.json")):
    json.load(open('reserve/' + n, encoding='utf-8'))
json.load(open('history.json', encoding='utf-8')); json.load(open('tips-plan.json', encoding='utf-8'))
print("\n".join(bad) or "OK"); sys.exit(bool(bad))

#!/usr/bin/env python3
"""Turns news.json into the magazine: issues/<n>.json (one per week, never deleted) + issues/index.json.
Run after every change of news.json:  python3 issues.py
Issue 1 = everything up to Sun 6 Dec 2026; then one issue per week, Monday to Sunday."""
import datetime as dt, json, os, re, sys, unicodedata
from urllib.parse import urlparse
ROOT = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(ROOT, "issues")
START = dt.date(2026, 11, 30)                       # Monday of issue 1
CATS = ("instruments", "effects", "hardware", "modular", "studio")

def slug(t):
    t = unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")[:70].strip("-")

def number(day): return max(1, (dt.date.fromisoformat(day) - START).days // 7 + 1)

def is_article(url):
    u = urlparse(url)
    return u.scheme == "https" and len(u.path) >= 12 and not re.search(r"round-?up|/(tag|tags|category|categories|topics?|author|page|search)/", u.path, re.I) and "page=" not in u.query

def load(p, d):
    try: return json.load(open(p, encoding="utf-8"))
    except FileNotFoundError: return d

def main(source):
    os.makedirs(OUT, exist_ok=True)
    issues = {}
    for f in os.listdir(OUT):
        if f[:-5].isdigit(): issues[int(f[:-5])] = load(os.path.join(OUT, f), {})["items"]
    news = load(source, {"items": []})["items"]
    urls = {}
    for i in news: urls[i["url"]] = urls.get(i["url"], 0) + 1
    for i in news:
        if not is_article(i["url"]) or urls[i["url"]] > 1: print("skipped (not a single-product article):", i["title"]); continue
        if i.get("cat") not in CATS: i["cat"] = "hardware" if i.get("kind") == "hardware" else "instruments"; print("no cat, guessed", i["cat"], "for", i["title"])
        it = {k: i[k] for k in ("date", "kind", "cat", "title", "summary", "source", "url") if k in i}
        if i.get("pick"): it["pick"] = True
        it["slug"] = slug(i["title"])
        box = issues.setdefault(number(i["date"]), [])
        old = next((x for x in box if x["url"] == it["url"] or x["slug"] == it["slug"]), None)
        if old: it["slug"] = old["slug"]; old.clear(); old.update(it)
        else: box.append(it)
    index = []
    for n, items in sorted(issues.items(), reverse=True):
        items.sort(key=lambda x: x["date"], reverse=True)
        picks = [x for x in items if x.get("pick")]
        for x in picks[1:]: x.pop("pick")            # one cover story per issue
        lead = (picks or items)[0]
        a = START + dt.timedelta(7 * (n - 1)); b = a + dt.timedelta(6)
        head = {"n": n, "from": a.isoformat(), "to": b.isoformat(), "count": len(items)}
        json.dump({**head, "items": items}, open(os.path.join(OUT, f"{n}.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        rest = [x["title"] for x in items if x is not lead][:3]
        index.append({**head, "lead": lead["title"], "lines": rest})
    json.dump({"issues": index}, open(os.path.join(OUT, "index.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("issues:", ", ".join(f"{i['n']} ({i['count']})" for i in index))

if __name__ == "__main__": main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "news.json"))

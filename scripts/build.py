#!/usr/bin/env python3
"""Rebuild the archive home page (index.html) and /latest/ from issues.json and extras.json.

Run from the repo root after adding an issue:  python3 scripts/build.py
Each issue lives in its own folder named by its number, e.g. /0/, /1/, /2/.
"""
import html, json, datetime, pathlib

root = pathlib.Path(__file__).resolve().parent.parent
GC = 'data-goatcounter="https://debugflow.goatcounter.com/count"'
missing = [str(d) for d in sorted(root.iterdir()) if d.is_dir() and d.name.isdigit() and GC not in (d / "index.html").read_text()]
if missing:
    raise SystemExit("GoatCounter script missing from issue page(s): " + ", ".join(missing) + ". Copy it from the previous issue, just before </body>.")

issues = sorted(json.loads((root / "issues.json").read_text()), key=lambda i: i["number"], reverse=True)

def fmt(d):
    dt = datetime.date.fromisoformat(d)
    return dt.strftime("%B ") + str(dt.day) + dt.strftime(", %Y")

rows = []
for n, i in enumerate(issues):
    e = {k: html.escape(str(v)) for k, v in i.items()}
    tag = '<span class="new">Latest</span>' if n == 0 else ""
    rows.append(f'''<a class="row" href="{e["number"]}/">
  <div class="num">{e["number"]}</div>
  <div class="body"><div class="meta">{html.escape(fmt(i["date"]))} · Spotlight: {e.get("spotlight","")}{tag}</div>
  <h2>{e["title"]}</h2><p>{e["summary"]}</p></div>
</a>''')

# Sidebar: standing pages that aren't issues. No extras.json entries, no sidebar.
def icon(name):
    n = html.escape(name)
    return "".join(f'<img class="{c}" src="fortigifts/icons/{n}{s}.svg" alt="" width="38" height="38">' for c, s in (("lt", ""), ("dk", "-white")))

cards = []
for x in json.loads((root / "extras.json").read_text()):
    url, title, summary = (html.escape(x[k]) for k in ("url", "title", "summary"))
    icons = "".join(map(icon, x.get("icons", [])))
    links = "".join(f'<li><a href="{html.escape(l["url"])}">{html.escape(l["label"])}</a></li>' for l in x.get("links", []))
    cards.append('<article class="extra">'
        + (f'<div class="icons" aria-hidden="true">{icons}</div>' if icons else "")
        + f'<h3><a href="{url}">{title}</a></h3><p>{summary}</p>'
        + (f"<ul>{links}</ul>" if links else "") + "</article>")
extras = f'''  <aside class="extras" aria-labelledby="extras-h">
  <h2 id="extras-h">Extras</h2>
  <p>Fun stuff and side quests, good any week.</p>
  {"".join(cards)}
  </aside>''' if cards else ""

tpl = (root / "scripts" / "archive.template.html").read_text()
(root / "index.html").write_text(tpl.replace("<!--ROWS-->", "\n".join(rows)).replace("<!--EXTRAS-->", extras))

latest = issues[0]["number"]
(root / "latest").mkdir(exist_ok=True)
(root / "latest" / "index.html").write_text(f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>The Debug Flow, latest issue</title>
<meta http-equiv="refresh" content="0; url=../{latest}/"><link rel="canonical" href="../{latest}/"></head>
<body><p><a href="../{latest}/">Go to the latest issue</a></p></body></html>
''')
print(f"Built archive with {len(issues)} issue(s); latest is {latest}")

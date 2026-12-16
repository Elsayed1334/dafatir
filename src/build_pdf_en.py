#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build the English print pages for /en/pdf/.

Mirrors build_pdf_html() in build.py, in English and LTR, so the English
program pages can offer a PDF of their own.
Run: python3 src/build_pdf_en.py   (then render with headless Chrome)
"""
import os, sys, html

D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, D)
from data_eg import PROGRAMS_EG
from data_sa import PROGRAMS_SA
from data_shared import PROGRAMS_SHARED
from data_en import EN

ROOT = os.path.dirname(D)
BASE = "https://elsayed1334.github.io/dafatir/"
CHECKED = "14 December 2026"
ALL = PROGRAMS_EG + PROGRAMS_SA + PROGRAMS_SHARED

TYPES = {
    "سحابي": "Cloud",
    "سطح مكتب": "Desktop",
    "سطح مكتب/سحابي": "Desktop or cloud",
    "سحابي/تثبيت داخلي": "Cloud or on-premise",
    "سحابي/تثبيت": "Cloud or on-premise",
    "ERP": "ERP",
}
MARKET = {"eg": "Egypt", "sa": "Saudi Arabia", "both": "Egypt and Saudi Arabia"}

PDF_CSS = """
@page { size: A4; margin: 18mm 16mm 20mm 16mm; }
* { box-sizing: border-box; }
body { font-family: "Noto Sans", "DejaVu Sans", Arial, sans-serif; direction: ltr; color:#132420; font-size:12.2pt; line-height:1.7; margin:0; }
.brandbar { display:flex; justify-content:space-between; align-items:center; border-bottom:2px solid #6c3ce0; padding-bottom:8px; margin-bottom:14px; }
.brandbar img { height:32px; }
.brandbar .tag { font-size:10.5pt; color:#5e5a72; }
h1 { font-size:22pt; margin:6px 0 2px; }
.sub { color:#5d6b66; font-size:11.5pt; margin:0 0 12px; }
h2 { font-size:14pt; color:#5427c4; margin:18px 0 8px; padding-bottom:4px; border-bottom:1px solid #dfe4dd; }
h3 { font-size:12.4pt; margin:12px 0 2px; }
h3 .n { display:inline-block; min-width:22px; height:22px; line-height:22px; text-align:center; background:#5427c4; color:#fff; border-radius:11px; font-size:11pt; margin-right:8px; }
table { width:100%; border-collapse:collapse; margin:8px 0 4px; font-size:11.4pt; }
th, td { text-align:left; vertical-align:top; padding:6px 8px; border-bottom:1px solid #dfe4dd; }
th { width:32%; color:#4a5a55; font-weight:600; background:#f6f7f4; }
ul { margin:6px 0 10px; padding-left:20px; }
li { margin:4px 0; }
.note { margin-top:16px; background:#f4f1ff; border:1px solid #ddd4ff; border-radius:8px; padding:9px 12px; font-size:10.5pt; color:#3d3357; }
.foot { margin-top:18px; border-top:1px solid #dfe4dd; padding-top:8px; font-size:10pt; color:#5d6b66; }
a { color:#5427c4; text-decoration:none; }
"""

def e(s):
    return html.escape(str(s), quote=True)

def build(p):
    en = EN[p["slug"]]
    pricing = en.get("pricing") or {}
    price_line = pricing.get("text", "")
    if not p["pricing"].get("confirmed"):
        price_line += " (not officially published — ask for a written quote)"
    facts = en.get("facts") or {}
    rows = "".join(f"<tr><th>{e(k)}</th><td>{e(v)}</td></tr>" for k, v in facts)
    steps = "".join(
        f'<div class="step"><h3><span class="n">{i}</span>{e(s[0])}</h3><p>{e(s[1])}</p></div>'
        for i, s in enumerate(en["steps"], 1))
    reports = ", ".join(en.get("reports") or [])
    tips = "".join(f"<li>{e(t)}</li>" for t in en.get("tips") or [])
    watch = "".join(f"<li>{e(t)}</li>" for t in en.get("watchouts") or [])
    en_v = en.get("videos") or []
    parts = []
    for i, v in enumerate(p.get("videos") or []):
        t = en_v[i][0] if i < len(en_v) and en_v[i] else v.get("title", "")
        ch = en_v[i][1] if i < len(en_v) and len(en_v[i]) > 1 else v.get("channel", "")
        parts.append(f'<li>{e(t)} — {e(ch)}<br><span style="font-size:10pt;color:#5d6b66">https://www.youtube.com/watch?v={e(v["id"])}</span></li>')
    vids = "".join(parts)
    if not vids:
        vids = "<li>No walkthrough video checked for this program yet.</li>"
    return f"""<!doctype html><html lang="en" dir="ltr"><head><meta charset="utf-8"><title>{e(p['en'])} — Dafatir</title><style>{PDF_CSS}</style></head><body>
<div class="brandbar"><img src="../../../assets/logo-lockup.png" alt="Dafatir"><span class="tag">Accounting software guides — {CHECKED}</span></div>
<h1>{e(p['en'])}</h1>
<p class="sub">{e(TYPES.get(p['type'], p['type']))} — {e(MARKET[p['market']])}</p>
<p class="sub" style="margin-top:-10px">Arabic name: <span dir="rtl" lang="ar">{e(p['name'])}</span></p>
<h2>Quick look</h2>
<p>{e(en['overview'])}</p>
<table>{rows}</table>
<h2>Best for</h2>
<p>{e(en['best_for'])}</p>
<h2>Pricing (per the official site)</h2>
<p>{e(price_line)}</p>
<p style="font-size:10.5pt;color:#5d6b66">{e(pricing.get('note',''))}</p>
<h2>How it works: from company setup to reports</h2>
{steps}
<h2>Core reports</h2>
<p>{e(reports)}</p>
<h2>Strengths</h2>
<ul>{''.join(f'<li>{e(s)}</li>' for s in en.get('strengths') or [])}</ul>
<h2>Watch out for</h2>
<ul>{watch}</ul>
<h2>Practical tips</h2>
<ul>{tips}</ul>
<h2>Explainer videos</h2>
<ul>{vids}</ul>
<div class="note">Prices and details were checked against the companies' official pages on {CHECKED} and can change. Check the official page before you subscribe.</div>
<div class="foot">Dafatir — {BASE} — program page: {BASE}en/p/{p['slug']}.html</div>
</body></html>"""

def main():
    out = os.path.join(ROOT, "src", "pdfhtml", "en")
    os.makedirs(out, exist_ok=True)
    for p in ALL:
        open(os.path.join(out, p["slug"] + ".html"), "w", encoding="utf-8").write(build(p))
    print("built", len(ALL), "english print pages")

if __name__ == "__main__":
    main()

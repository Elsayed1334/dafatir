#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build the English pages of دفاتر under /en/.

Arabic content lives in data_eg.py / data_sa.py / data_shared.py, English
wording in data_en.py. Run: python3 src/build_en.py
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
SITE = "Dafatir"

SECTIONS = [
    ("eg", "The Egyptian market", "Programs actually used in Egypt, from cloud systems for shops to software installed on the company server.", PROGRAMS_EG),
    ("sa", "The Saudi market", "Programs tied to e-invoicing, the Fatoora platform and the Zakat, Tax and Customs Authority.", PROGRAMS_SA),
    ("both", "Shared programs", "International systems used in both Egypt and Saudi Arabia, and most of them are asked for in accounting job adverts.", PROGRAMS_SHARED),
]
ALL = PROGRAMS_EG + PROGRAMS_SA + PROGRAMS_SHARED
MARKET = {"eg": "Egypt", "sa": "Saudi Arabia", "both": "Egypt and Saudi Arabia"}
TYPES = {
    "سحابي": "Cloud",
    "سطح مكتب": "Desktop",
    "سطح مكتب/سحابي": "Desktop or cloud",
    "سحابي/تثبيت داخلي": "Cloud or on-premise",
    "سحابي/تثبيت": "Cloud or on-premise",
    "ERP": "ERP",
}
FACT_KEYS = {
    "السوق": "Market", "النوع": "Type", "تجربة مجانية": "Free trial", "اللغة": "Language",
    "التثبيت": "Installation", "العملة": "Currency", "الاعتماد": "Compliance", "التجربة": "Trial",
    "شرح فيديو": "Video walkthrough", "خطة مجانية": "Free plan", "التقارير": "Reports",
    "الترخيص": "Licence", "البداية": "Starting point", "الخطط": "Plans", "الانتشار": "Reach",
    "التسعير": "Pricing", "الأنسب لـ": "Best for", "الإصدار": "Release",
    "الفوترة الإلكترونية": "E-invoicing", "السعر": "Price",
}


VENDOR = {'daftra': 'Daftra — Arabic cloud accounting and management system', 'aseel': 'Al Qalaa Integrated Solutions — Al Aseel Al Dhahabi accounting and management', 'namra': 'Namra Tech — cloud ERP and POS (Egypt)', 'qoyod': 'Qoyod — Saudi cloud accounting program', 'wafeq': 'Wafeq — cloud accounting for Saudi Arabia and the UAE', 'ameen': 'Al Ameen Soft — Arabic accounting ERP', 'zoho-books': 'Zoho — global cloud accounting system', 'odoo': 'Odoo — open-source ERP', 'quickbooks': 'Intuit — QuickBooks Online', 'sap-b1': 'SAP — ERP for small and medium companies', 'netsuite': 'Oracle — NetSuite Cloud ERP', 'dynamics-bc': 'Microsoft — Dynamics 365 Business Central'}


def e(s):
    return html.escape(str(s), quote=True)


def typ(p):
    return TYPES.get(p["type"], p["type"])


TAP44 = """<style id="tap44">@media (max-width:640px){button,[role=button],.btn,.chip,.tab,.icon-btn,.iconbtn,.fav,.fav-btn,.qact,.cat-chip,.tag,.l,.q,.mini,.mini-wa,.tool,.tpl,.sw,.ico,.x,.copy,.lang,.lang-btn,.langsw,.cpb,.theme-btn,.prod-store,.link-more,.offer-meta,.btn-sm,.btn.sm,.btn.ghost,.btn.gold,.btn.primary,.btn.s,.on,.rm-b,.rm-x,.pb,.js-copyrss{min-height:44px;display:inline-flex;align-items:center;justify-content:center}button,.icon-btn,.iconbtn,.fav,.fav-btn,.x,.ico,.tool,.sw,.copy,.lang,.lang-btn,.theme-btn,.lang-toggle,.mini,.mini-wa,.qact,.rm-b,.rm-x{min-width:44px}}</style>"""

def head(title, desc, rel, ar_path):
    en_path = BASE + "en/" + ar_path
    return f"""<!doctype html>
<html lang="en" dir="ltr" data-lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:type" content="website">
<meta property="og:locale" content="en_US">
<meta property="og:url" content="{en_path}">
<link rel="canonical" href="{en_path}">
<link rel="alternate" hreflang="ar" href="{BASE + ar_path}">
<link rel="alternate" hreflang="en" href="{en_path}">
<link rel="alternate" hreflang="x-default" href="{BASE + ar_path}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Tajawal:wght@400;500;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{rel}assets/style.css">
<link rel="stylesheet" href="{rel}assets/style-en.css">
<link rel="icon" href="{rel}assets/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="{rel}assets/apple-touch-icon.png">
<meta name="theme-color" content="#6c3ce0">
<script src="https://elsayed1334.github.io/ads/ads.js" defer></script>
{TAP44}
</head>
<body>
<header class="site"><div class="wrap">
<a class="brand" href="{rel}index.html"><img class="logo" src="{rel}assets/logo-lockup.png" alt="Dafatir — learn accounting software"><span class="tag">Learn accounting software</span></a>
<nav class="main">
<a href="{rel}index.html#eg">Egypt</a>
<a href="{rel}index.html#sa">Saudi Arabia</a>
<a href="{rel}index.html#both">Shared</a>
<a href="{rel}compare.html">Compare</a>
<a href="{rel}index.html#support">Support</a>
<a class="langsw" href="{BASE + ar_path}" hreflang="ar" lang="ar">عربي</a>
</nav>
</div></header>
"""


def foot(rel, ar_path):
    return f"""
<footer class="site" id="support"><div class="wrap">
<div class="support">
<h3>Support the site</h3>
<p>The site is completely free, with no ads and no subscriptions. If you would like to support it and keep it growing:</p>
<div class="row"><span>Beneficiary</span><b>Elsayed Ibrahim Elsayed Ismail</b></div>
<div class="row"><span>Bank</span><b>Al Rajhi Bank</b></div>
<div class="row"><span>Account number</span><b class="ltr">077010010006080450838</b><button class="copy" data-copy="077010010006080450838">Copy</button></div>
<div class="row"><span>IBAN</span><b class="ltr">SA62 8000 0856 6080 1045 0838</b><button class="copy" data-copy="SA62 8000 0856 6080 1045 0838">Copy</button></div>
</div>
<p>Prices and details on this site were collected from the companies' official pages on {CHECKED} and can change at any time. This site is an independent educational guide and is not affiliated with any of the companies mentioned. Any price marked as needing confirmation must be checked by you before subscribing.</p>
<p>Walkthrough videos are embedded from YouTube and belong to their owners. If a link does not open, tell us and we will fix it.</p>
<p><a href="{BASE + ar_path}">عربي</a></p>
</div></footer>
<script src="{rel}assets/app.js"></script>
</body></html>
"""


def chips(p):
    out = [f'<span class="chip">{e(MARKET[p["market"]])}</span>']
    cls = "chip cloud" if p["type"].startswith("سحابي") else "chip desk"
    out.append(f'<span class="{cls}">{e(typ(p))}</span>')
    return "".join(out)


def price_badge(p):
    return "Published price" if p["pricing"]["confirmed"] else "Quote only"


def card(p):
    en = EN[p["slug"]]
    blob = " ".join([p["name"], p["en"], en["tagline"], typ(p), MARKET[p["market"]]])
    return f"""<a class="card" href="p/{p['slug']}.html" data-search="{e(blob)}">
  <div class="top"><h3>{e(p['en'])}</h3></div>
  <p>{e(en['tagline'])}</p>
  <div class="chips">{chips(p)}<span class="chip gold">{e(price_badge(p))}</span></div>
  <span class="go">Open the guide and videos →</span>
</a>"""


def build_index():
    nvid = sum(len(p.get("videos") or []) for p in ALL)
    parts = [head("Dafatir — learn the accounting software used in Egypt and Saudi Arabia",
                  "Step-by-step guides to the accounting programs used in Egypt and Saudi Arabia: setup, daily work, reports, a PDF for each program and verified video walkthroughs.",
                  "../", "index.html")]
    parts.append(f"""
<div class="wrap">
<section class="hero">
  <h1>Learn the <em>accounting software</em><br>that is actually used in Egypt and Saudi Arabia</h1>
  <p>For each program: the working steps from creating the company to the reports, a PDF you can download from the page, and real walkthrough videos that we checked belong to that program.</p>
  <div class="search"><input id="q" type="search" placeholder="Search a program… (Qoyod, Daftra, Odoo)" aria-label="Search"></div>
  <div class="stats">
    <div><b>{len(ALL)}</b>programs</div>
    <div><b>3</b>markets</div>
    <div><b>{len(ALL)}</b>PDF files</div>
    <div><b>{nvid}</b>verified videos</div>
  </div>
</section>
""")
    for sid, title, note, items in SECTIONS:
        parts.append(f"""<section class="block" id="{sid}" data-section>
  <div class="block-head"><h2>{e(title)}</h2><span class="count">{len(items)} programs</span></div>
  <p class="block-note">{e(note)}</p>
  <div class="grid">""")
        for p in items:
            parts.append(card(p))
        parts.append("</div>")
        if sid == "eg":
            parts.append('<p class="block-note" style="margin-top:14px">Some Egyptian programs still have no published video walkthrough on YouTube, so they have no page here: <b>Hunt ERP</b> (hunt-eg.com). To add one we need a real walkthrough video or a guide from the company.</p>')
        parts.append("</section>")
    parts.append("""<section class="block">
  <div class="block-head"><h2>Not sure where to start?</h2></div>
  <p class="block-note">Open the comparison page: market, type, published price and main strength in one table.</p>
  <a class="btn" href="compare.html">Open the quick comparison</a>
</section>
</div>
<div id="noresults" class="wrap" style="display:none"><p class="empty">No program with that name. Try another word such as "Qoyod" or "cloud".</p></div>
""")
    parts.append(foot("", "index.html"))
    os.makedirs(os.path.join(ROOT, "en"), exist_ok=True)
    open(os.path.join(ROOT, "en", "index.html"), "w", encoding="utf-8").write("".join(parts))


def video_block(p):
    en = EN[p["slug"]]
    vids = en.get("videos") or []
    if not vids:
        return f'<div class="panel"><h2>Walkthrough videos</h2><p class="warnbox">{e(en.get("videos_note", ""))}</p></div>'
    out = ['<div class="panel"><h2>Walkthrough videos</h2><div class="videos">']
    ar_vids = p.get("videos") or []
    for i, v in enumerate(vids):
        vid_id = ar_vids[i]["id"] if i < len(ar_vids) else ""
        out.append(f"""<div class="video">
  <div class="thumb" data-video="{e(vid_id)}" role="button" tabindex="0" aria-label="Play the video">
    <img src="../../assets/thumbs/{e(vid_id)}.jpg" alt="{e(v[0])}" loading="lazy">
    <div class="play"><span>▶</span></div>
  </div>
  <div class="meta"><b>{e(v[0])}</b><small>{e(v[1])}</small><div><small>{e(v[2])}</small></div>
  <a href="https://www.youtube.com/watch?v={e(vid_id)}" target="_blank" rel="noopener">Watch on YouTube</a></div>
</div>""")
    out.append(f'</div><p class="empty" style="margin-top:12px">Every link here was opened and confirmed to be about this program on {CHECKED}. The video plays inside the page when you click the picture.</p></div>')
    return "".join(out)


def build_program(p):
    en = EN[p["slug"]]
    rel = "../../"
    ar_path = f"p/{p['slug']}.html"
    parts = [head(f"{p['en']} — setup guide and videos | {SITE}", en["tagline"], rel, ar_path)]
    parts.append(f"""
<div class="wrap">
<div class="crumbs"><a href="../index.html">Home</a> &rsaquo; <a href="../index.html#{p['market']}">{e(MARKET[p['market']])}</a> &rsaquo; {e(p['en'])}</div>
<section class="prog-head">
  <h1>{e(p['en'])}</h1>
  <p class="lead">{e(en['tagline'])}</p>
  <div class="chips">{chips(p)}<span class="chip gold">{e("Published price on the official site" if p['pricing']['confirmed'] else "Priced by quotation — needs confirming")}</span></div>
  <div class="facts">
    <div class="fact"><div class="k">Vendor</div><div class="v">{e(VENDOR.get(p['slug'], p['en']))}</div></div>
    <div class="fact"><div class="k">Market</div><div class="v">{e(MARKET[p['market']])}</div></div>
    <div class="fact"><div class="k">Type</div><div class="v">{e(typ(p))}</div></div>
    <div class="fact"><div class="k">Official site</div><div class="v"><a href="{e(p['site'])}" target="_blank" rel="noopener">Visit the site</a></div></div>
  </div>
</section>

<div class="panel">
  <h2>Quick look</h2>
  <p>{e(en['overview'])}</p>
  <p><b>Best for:</b> {e(en['best_for'])}</p>
</div>

<div class="panel">
  <h2>Price</h2>
  <p>{e(en['pricing']['text'])}</p>
  <p class="empty">{e(en['pricing']['note'])} <a href="{e(p['pricing']['source'])}" target="_blank" rel="noopener">Official pricing page</a></p>
  {'' if p['pricing']['confirmed'] else '<p class="warnbox">The price is not published officially. Whatever sales tells you, ask for it in a written quotation before you pay.</p>'}
</div>

<div class="panel">
  <h2>Working steps: from creating the company to the reports</h2>
  <ol class="steps">
""")
    for t, d in en["steps"]:
        parts.append(f'<li><h3>{e(t)}</h3><p>{e(d)}</p></li>')
    parts.append("</ol></div>")

    parts.append('<div class="panel"><h2>Core reports</h2><div class="chips">')
    for r in en["reports"]:
        parts.append(f'<span class="chip">{e(r)}</span>')
    parts.append("</div></div>")

    parts.append('<div class="panel"><h2>Strengths</h2><ul class="plain">')
    for s in en["strengths"]:
        parts.append(f"<li>{e(s)}</li>")
    parts.append('</ul></div><div class="panel"><h2>Watch out for</h2><ul class="plain">')
    for s in en["watchouts"]:
        parts.append(f"<li>{e(s)}</li>")
    parts.append("</ul></div>")

    parts.append(video_block(p))

    parts.append(f"""
<div class="panel">
  <h2>PDF to download</h2>
  <div class="pdf-cta">
    <a class="btn" href="../pdf/{p['slug']}.pdf" download>Download the file (PDF)</a>
    <span class="note">The PDF has the same steps in detail, the reports and the common mistakes. It opens on phone and computer. This PDF is in English.</span>
  </div>
</div>

<div class="panel">
  <h2>Practical tips</h2>
  <ul class="plain">""")
    for t in en["tips"]:
        parts.append(f"<li>{e(t)}</li>")
    parts.append("</ul></div>")

    parts.append('<div class="panel"><h2>Sources</h2><ul class="plain">')
    for s in p["sources"]:
        parts.append(f'<li><a href="{e(s)}" target="_blank" rel="noopener">{e(s)}</a></li>')
    parts.append(f'</ul><p class="empty">Prices and links last reviewed: {CHECKED}.</p></div>')
    parts.append("</div>")
    parts.append(foot(rel, ar_path))
    os.makedirs(os.path.join(ROOT, "en", "p"), exist_ok=True)
    open(os.path.join(ROOT, "en", "p", p["slug"] + ".html"), "w", encoding="utf-8").write("".join(parts))


def build_compare():
    ar_path = "compare.html"
    parts = [head(f"Compare accounting software | {SITE}",
                  "A quick comparison of the accounting programs used in Egypt and Saudi Arabia: type, published price, strengths and who each one suits.",
                  "../", ar_path)]
    parts.append(f"""<div class="wrap">
<div class="crumbs"><a href="index.html">Home</a> &rsaquo; Compare</div>
<section class="prog-head"><h1>Quick comparison</h1>
<p class="lead">The table gathers every program on the site. The published price is the one on the official site on {CHECKED}; any cell that says "quote only" means the company does not publish a price.</p></section>
<div class="tablewrap"><table class="cmp">
<thead><tr><th>Program</th><th>Market</th><th>Type</th><th>Published price</th><th>Best for</th><th>Main strength</th></tr></thead><tbody>""")
    for p in ALL:
        en = EN[p["slug"]]
        price = en["pricing"]["text"] if p["pricing"]["confirmed"] else "Quote only (needs confirming)"
        parts.append(f"""<tr>
<td class="name"><a href="p/{p['slug']}.html">{e(p['en'])}</a></td>
<td>{e(MARKET[p['market']])}</td>
<td>{e(typ(p))}</td>
<td>{e(price)}</td>
<td>{e(en['best_for'])}</td>
<td>{e(en['strengths'][0])}</td>
</tr>""")
    parts.append("""</tbody></table></div>
<div class="panel" style="margin-top:22px">
<h2>How to choose</h2>
<ul class="plain">
<li><b>A shop or small company in Egypt:</b> Daftra or Namra — cloud, priced in pounds or dollars, and a quick start.</li>
<li><b>A Saudi company that needs compliant e-invoicing:</b> Qoyod or Wafeq, and check the Fatoora integration in the plan you pick.</li>
<li><b>An accountant looking for a Gulf job:</b> QuickBooks, SAP Business One and Dynamics 365 are the names that keep appearing in job adverts.</li>
<li><b>A growing company that needs every department in one system:</b> Odoo or Dynamics 365 Business Central; for a large multi-entity company, NetSuite.</li>
<li><b>Almost no budget:</b> Zoho Books (free plan) or Odoo (one free app).</li>
</ul>
<p class="warnbox">The most important rule: do not choose on price alone. Work out the full first-year cost (subscription, setup and training), and try it on dummy data before you move your work across.</p>
</div></div>""")
    parts.append(foot("", ar_path))
    open(os.path.join(ROOT, "en", "compare.html"), "w", encoding="utf-8").write("".join(parts))


def main():
    build_index()
    build_compare()
    for p in ALL:
        build_program(p)
    print("built English pages for", len(ALL), "programs")


if __name__ == "__main__":
    main()

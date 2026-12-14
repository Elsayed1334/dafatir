# -*- coding: utf-8 -*-
import os, sys, html, json
sys.path.insert(0, os.path.dirname(__file__))
from data_eg import PROGRAMS_EG
from data_sa import PROGRAMS_SA
from data_shared import PROGRAMS_SHARED

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "دفاتر"
TAGLINE = "تعلّم البرامج المحاسبية"
BASE = "https://elsayed1334.github.io/dafatir/"
CUR = "index.html"  # path of the page being built, for hreflang
CHECKED = "١٤ ديسمبر ٢٠٢٦"

SECTIONS = [
    ("eg", "السوق المصري", "برامج بتُستخدم فعليًا في مصر، من السحابي للمحلات لحد البرامج المثبّتة على سيرفر الشركة.", PROGRAMS_EG),
    ("sa", "السوق السعودي", "برامج مرتبطة بالفوترة الإلكترونية ومنظومة فاتورة وهيئة الزكاة والضريبة والجمارك.", PROGRAMS_SA),
    ("both", "برامج مشتركة", "أنظمة عالمية بتُستخدم في مصر والسعودية، وأغلبها مطلوب في إعلانات وظائف المحاسبين.", PROGRAMS_SHARED),
]
ALL = PROGRAMS_EG + PROGRAMS_SA + PROGRAMS_SHARED

MARKET_LABEL = {"eg":"مصر", "sa":"السعودية", "both":"مصر والسعودية"}

def e(s):
    return html.escape(str(s), quote=True)

def head(title, desc, rel="", extra=""):
    ar_url = BASE + CUR
    en_url = BASE + "en/" + CUR
    return f"""<!doctype html>
<html lang="ar" dir="rtl" data-lang="ar">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<link rel="canonical" href="{ar_url}">
<link rel="alternate" hreflang="ar" href="{ar_url}">
<link rel="alternate" hreflang="en" href="{en_url}">
<link rel="alternate" hreflang="x-default" href="{ar_url}">
<meta name="description" content="{e(desc)}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:type" content="website">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Tajawal:wght@400;500;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{rel}assets/style.css">
<link rel="icon" href="{rel}assets/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="{rel}assets/apple-touch-icon.png">
<meta name="theme-color" content="#6c3ce0">
{extra}
</head>
<body>
<header class="site"><div class="wrap">
<a class="brand" href="{rel}index.html"><img class="logo" src="{rel}assets/logo-lockup.png" alt="دفاتر — تعلم البرامج المحاسبية"><span class="tag">تعلّم البرامج المحاسبية</span></a>
<nav class="main">
<a href="{rel}index.html#eg">مصر</a>
<a href="{rel}index.html#sa">السعودية</a>
<a href="{rel}index.html#both">مشتركة</a>
<a href="{rel}compare.html">المقارنة</a>
<a href="{rel}index.html#support">دعم الموقع</a>
<a class="langsw" href="{BASE}en/{CUR}" hreflang="en" lang="en">English</a>
</nav>
</div></header>
"""

FOOT = """
<footer class="site" id="support"><div class="wrap">
<div class="support">
<h3>دعم الموقع</h3>
<p>الموقع مجاني بالكامل، بلا إعلانات ولا اشتراكات. لو حابب تدعم استمراره وتطويره:</p>
<div class="row"><span>اسم المستفيد</span><b>السيد ابراهيم السيد اسماعيل</b></div>
<div class="row"><span>البنك</span><b>مصرف الراجحي</b></div>
<div class="row"><span>رقم الحساب</span><b class="ltr">077010010006080450838</b><button class="copy" data-copy="077010010006080450838">نسخ</button></div>
<div class="row"><span>الآيبان (IBAN)</span><b class="ltr">SA62 8000 0856 6080 1045 0838</b><button class="copy" data-copy="SA62 8000 0856 6080 1045 0838">نسخ</button></div>
</div>
<p>الأسعار والبيانات المعلَنة في الموقع متجمّعة من الصفحات الرسمية للشركات بتاريخ CHECKED، وقابلة للتغيير في أي وقت. الموقع دليل تعليمي مستقل وليس تابعًا لأي من الشركات المذكورة، وأي رقم سعر مكتوب جنبه «يحتاج تأكيد» لازم تراجعه بنفسك قبل الاشتراك.</p>
<p>فيديوهات الشرح مضمّنة من يوتيوب وتابعة لأصحابها. لو لينك مش بيفتح، ابعتلنا ونصلحه.</p>
</div></footer>
<script src="RELassets/app.js"></script>
</body></html>
"""

def foot(rel):
    return FOOT.replace("CHECKED", CHECKED).replace("REL", rel)

def chips(p):
    out = [f'<span class="chip">{e(MARKET_LABEL[p["market"]])}</span>']
    cls = "chip cloud" if "سحابي" in p["type"] else "chip desk"
    out.append(f'<span class="{cls}">{e(p["type"])}</span>')
    return "".join(out)

def card(p):
    blob = " ".join([p["name"], p["en"], p["tagline"], p["type"], MARKET_LABEL[p["market"]]])
    return f"""<a class="card" href="p/{p['slug']}.html" data-search="{e(blob)}">
  <div class="top"><h3>{e(p['name'])}</h3><span class="en">{e(p['en'])}</span></div>
  <p>{e(p['tagline'])}</p>
  <div class="chips">{chips(p)}<span class="chip gold">{e('سعر معلن' if p['pricing']['confirmed'] else 'سعر بعرض')}</span></div>
  <span class="go">افتح الدليل والفيديوهات ←</span>
</a>"""

def build_index():
    global CUR
    CUR = "index.html"
    nvid = sum(len(p.get("videos") or []) for p in ALL)
    parts = [head(f"{SITE} — {TAGLINE}", "دليل عربي لبرامج المحاسبة في مصر والسعودية: خطوات العمل، ملف PDF لكل برنامج، وفيديوهات شرح موثقة.", "")]
    hero = """
<div class="wrap">
<section class="hero">
  <h1>تعلّم <em>برامج المحاسبة</em><br>اللي بتُستخدم فعلًا في مصر والسعودية</h1>
  <p>لكل برنامج: خطوات العمل من إنشاء الشركة لحد التقارير، ملف PDF ينزّل من الصفحة، وفيديوهات شرح حقيقية متأكدين إنها للبرنامج نفسه.</p>
  <div class="search"><input id="q" type="search" placeholder="دوّر على برنامج… (قيود، دفترة، أودو)" aria-label="بحث"></div>
  <div class="stats">
    <div><b>NPROG</b>برنامج</div>
    <div><b>3</b>أسواق</div>
    <div><b>NPROG</b>ملف PDF</div>
    <div><b>NVID</b>فيديو موثّق</div>
  </div>
</section>
"""
    hero = hero.replace("NVID", str(nvid)).replace("NPROG", str(len(ALL)))
    parts.append(hero)
    for sid, title, note, items in SECTIONS:
        parts.append(f"""<section class="block" id="{sid}" data-section>
  <div class="block-head"><h2>{e(title)}</h2><span class="count">{len(items)} برامج</span></div>
  <p class="block-note">{e(note)}</p>
  <div class="grid">""")
        for p in items:
            parts.append(card(p))
        parts.append("</div>")
        if sid == "eg":
            parts.append("""<p class="block-note" style="margin-top:14px">في برامج مصرية تانية في السوق لسه مفيش لها شرح فيديو منشور على يوتيوب، فمش عملنا لها صفحات هنا: <b>Hunt ERP</b> (hunt-eg.com). لو عايز نضيفها، محتاجين فيديو شرح حقيقي أو دليل من الشركة.</p>""")
        parts.append("</section>")
    parts.append("""<section class="block">
  <div class="block-head"><h2>مش عارف تبدأ بأنهي؟</h2></div>
  <p class="block-note">افتح صفحة المقارنة: بتلاقي فيها السوق، نوع النظام، السعر المعلن، ونقاط القوة في جدول واحد.</p>
  <a class="btn" href="compare.html">افتح المقارنة السريعة</a>
</section>
</div>
<div id="noresults" class="wrap" style="display:none"><p class="empty">مفيش برنامج بالاسم ده. جرّب كلمة تانية زي «قيود» أو «سحابي».</p></div>
""")
    parts.append(foot(""))
    open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8").write("".join(parts))

def video_block(p):
    vids = p.get("videos") or []
    if not vids:
        return f'<div class="panel"><h2>فيديوهات الشرح</h2><p class="warnbox">{e(p.get("videos_note",""))}</p></div>'
    out = ['<div class="panel"><h2>فيديوهات الشرح</h2><div class="videos">']
    for v in vids:
        out.append(f"""<div class="video">
  <div class="thumb" data-video="{e(v['id'])}" role="button" tabindex="0" aria-label="تشغيل الفيديو">
    <img src="../assets/thumbs/{e(v['id'])}.jpg" alt="{e(v['title'])}" loading="lazy">
    <div class="play"><span>▶</span></div>
  </div>
  <div class="meta"><b>{e(v['title'])}</b><small>{e(v['channel'])}</small><div><small>{e(v['note'])}</small></div>
  <a href="https://www.youtube.com/watch?v={e(v['id'])}" target="_blank" rel="noopener">شاهد على يوتيوب</a></div>
</div>""")
    out.append("</div><p class=\"empty\" style=\"margin-top:12px\">كل اللينكات دي اتفتحت واتأكدنا إنها للبرنامج نفسه بتاريخ " + CHECKED + ". الفيديو بيفتح جوه الصفحة لما تدوس على الصورة.</p></div>")
    return "".join(out)

def build_program(p):
    global CUR
    CUR = "p/" + p["slug"] + ".html"
    rel = "../"
    parts = [head(f"{p['name']} — دليل التشغيل والفيديوهات | {SITE}", p["tagline"], rel)]
    price_badge = 'سعر معلن على الموقع الرسمي' if p["pricing"]["confirmed"] else 'السعر بعرض سعر — يحتاج تأكيد'
    parts.append(f"""
<div class="wrap">
<div class="crumbs"><a href="../index.html">الرئيسية</a> ← <a href="../index.html#{p['market']}">{e(MARKET_LABEL[p['market']])}</a> ← {e(p['name'])}</div>
<section class="prog-head">
  <h1>{e(p['name'])} <span style="color:#5d6b66;font-size:.55em;font-weight:500">{e(p['en'])}</span></h1>
  <p class="lead">{e(p['tagline'])}</p>
  <div class="chips">{chips(p)}<span class="chip gold">{e(price_badge)}</span></div>
  <div class="facts">
    <div class="fact"><div class="k">المورّد</div><div class="v">{e(p['vendor'])}</div></div>
    <div class="fact"><div class="k">السوق</div><div class="v">{e(p['facts'].get('السوق',''))}</div></div>
    <div class="fact"><div class="k">نوع النظام</div><div class="v">{e(p['type'])}</div></div>
    <div class="fact"><div class="k">الموقع الرسمي</div><div class="v"><a href="{e(p['site'])}" target="_blank" rel="noopener">زيارة الموقع</a></div></div>
  </div>
</section>

<div class="panel">
  <h2>نظرة سريعة</h2>
  <p>{e(p['overview'])}</p>
  <p><b>الأنسب لـ:</b> {e(p['best_for'])}</p>
</div>

<div class="panel">
  <h2>السعر</h2>
  <p>{e(p['pricing']['text'])}</p>
  <p class="empty">{e(p['pricing']['note'])} <a href="{e(p['pricing']['source'])}" target="_blank" rel="noopener">صفحة الأسعار الرسمية</a></p>
  {'' if p['pricing']['confirmed'] else '<p class="warnbox">السعر مش منشور رسميًا. أي رقم تسمعه من المبيعات اطلبه مكتوب في عرض سعر قبل ما تدفع.</p>'}
</div>

<div class="panel">
  <h2>خطوات العمل: من إنشاء الشركة لحد التقارير</h2>
  <ol class="steps">
""")
    for i, s in enumerate(p["steps"], 1):
        parts.append(f'<li><h3>{e(s["t"])}</h3><p>{e(s["d"])}</p></li>')
    parts.append("</ol></div>")

    parts.append('<div class="panel"><h2>التقارير الأساسية</h2><div class="chips">')
    for r in p["reports"]:
        parts.append(f'<span class="chip">{e(r)}</span>')
    parts.append("</div></div>")

    parts.append('<div class="panel"><h2>نقاط القوة</h2><ul class="plain">')
    for s in p["strengths"]:
        parts.append(f"<li>{e(s)}</li>")
    parts.append('</ul></div><div class="panel"><h2>خد بالك من</h2><ul class="plain">')
    for s in p["watchouts"]:
        parts.append(f"<li>{e(s)}</li>")
    parts.append("</ul></div>")

    parts.append(video_block(p))

    parts.append(f"""
<div class="panel">
  <h2>ملف PDF للتحميل</h2>
  <div class="pdf-cta">
    <a class="btn" href="../pdf/{p['slug']}.pdf" download>نزّل الملف (PDF)</a>
    <span class="note">الملف فيه نفس الخطوات بالتفصيل، والتقارير، والأخطاء الشائعة — يفتح على الموبايل والكمبيوتر.</span>
  </div>
</div>

<div class="panel">
  <h2>نصائح عملية</h2>
  <ul class="plain">""")
    for t in p["tips"]:
        parts.append(f"<li>{e(t)}</li>")
    parts.append("</ul></div>")

    parts.append('<div class="panel"><h2>المصادر</h2><ul class="plain">')
    for s in p["sources"]:
        parts.append(f'<li><a href="{e(s)}" target="_blank" rel="noopener">{e(s)}</a></li>')
    parts.append(f'</ul><p class="empty">آخر مراجعة للأسعار والروابط: {CHECKED}.</p></div>')
    parts.append("</div>")
    parts.append(foot(rel))
    open(os.path.join(ROOT, "p", p["slug"] + ".html"), "w", encoding="utf-8").write("".join(parts))

def build_compare():
    global CUR
    CUR = "compare.html"
    parts = [head(f"مقارنة برامج المحاسبة | {SITE}", "مقارنة سريعة بين برامج المحاسبة في مصر والسعودية: النوع، السعر المعلن، نقاط القوة، والأنسب لمين.", "")]
    parts.append("""<div class="wrap">
<div class="crumbs"><a href="index.html">الرئيسية</a> ← المقارنة</div>
<section class="prog-head"><h1>مقارنة سريعة</h1>
<p class="lead">الجدول بيجمع كل البرامج اللي في الموقع. السعر المعلن هو اللي على الموقع الرسمي بتاريخ """ + CHECKED + """، وأي خانة مكتوب فيها «بعرض سعر» معناها إن الشركة مش ناشرة سعر.</p></section>
<div class="tablewrap"><table class="cmp">
<thead><tr><th>البرنامج</th><th>السوق</th><th>النوع</th><th>السعر المعلن</th><th>الأنسب لـ</th><th>أقوى نقطة</th></tr></thead><tbody>""")
    for p in ALL:
        price = p["pricing"]["text"] if p["pricing"]["confirmed"] else "بعرض سعر (يحتاج تأكيد)"
        parts.append(f"""<tr>
<td class="name"><a href="p/{p['slug']}.html">{e(p['name'])}</a><div style="font-weight:400;font-size:13px;color:#5d6b66">{e(p['en'])}</div></td>
<td>{e(MARKET_LABEL[p['market']])}</td>
<td>{e(p['type'])}</td>
<td>{e(price)}</td>
<td>{e(p['best_for'])}</td>
<td>{e(p['strengths'][0])}</td>
</tr>""")
    parts.append("""</tbody></table></div>
<div class="panel" style="margin-top:22px">
<h2>إزاي تختار؟</h2>
<ul class="plain">
<li><b>محل أو شركة صغيرة في مصر:</b> دفترة أو نمرة — سحابي، سعر بالجنيه أو بالدولار، وبداية سريعة.</li>
<li><b>شركة في السعودية محتاجة فاتورة إلكترونية نظامية:</b> قيود أو وافِق، واتأكد من باقة الربط مع منظومة فاتورة.</li>
<li><b>محاسب بيدور على وظيفة في الخليج:</b> كويك بوكس وSAP Business One وDynamics 365 — الأسماء اللي بتتكرر في إعلانات الوظائف.</li>
<li><b>شركة بتكبر ومحتاجة كل الأقسام في نظام واحد:</b> أودو أو Dynamics 365 Business Central، ولو شركة كبيرة متعددة الكيانات: NetSuite.</li>
<li><b>ميزانية شبه معدومة:</b> زوهو بوكس (خطة مجانية) أو أودو (تطبيق واحد مجاني).</li>
</ul>
<p class="warnbox">القاعدة الأهم: متختارش على السعر بس. احسب تكلفة السنة الأولى كاملة (اشتراك + إعداد + تدريب)، وجرّب على بيانات تجريبية قبل ما تنقل شغلك.</p>
</div></div>""")
    parts.append(foot(""))
    open(os.path.join(ROOT, "compare.html"), "w", encoding="utf-8").write("".join(parts))

# ---------- PDF ----------
PDF_CSS = """
@page { size: A4; margin: 18mm 16mm 20mm 16mm; }
* { box-sizing: border-box; }
body { font-family: "Noto Naskh Arabic", "Noto Sans Arabic", serif; direction: rtl; color:#132420; font-size:12.4pt; line-height:1.85; margin:0; }
.brandbar { display:flex; justify-content:space-between; align-items:center; border-bottom:2px solid #6c3ce0; padding-bottom:8px; margin-bottom:14px; }
.brandbar img { height:32px; }
.brandbar .tag { font-size:10.5pt; color:#5e5a72; }
.brandbar span { font-size:10pt; color:#5d6b66; }
h1 { font-size:22pt; margin:6px 0 2px; }
.sub { color:#5d6b66; font-size:11.5pt; margin:0 0 12px; }
h2 { font-size:14pt; color:#5427c4; margin:18px 0 8px; padding-bottom:4px; border-bottom:1px solid #dfe4dd; }
h3 { font-size:12.5pt; margin:12px 0 2px; }
p { margin:0 0 8px; }
table { width:100%; border-collapse:collapse; margin:8px 0 4px; font-size:11pt; }
td, th { border:1px solid #dfe4dd; padding:6px 8px; text-align:right; vertical-align:top; }
th { background:#f1eefc; }
ol, ul { margin:6px 18px 10px 0; padding:0; }
li { margin-bottom:6px; }
.step { break-inside: avoid; margin-bottom:10px; }
.step .n { display:inline-block; width:20px; height:20px; border-radius:50%; background:#6c3ce0; color:#fff; text-align:center; font-size:10pt; line-height:20px; margin-left:6px; }
.note { background:#f4fce2; border:1px solid #d8f0a6; padding:8px 10px; font-size:10.8pt; color:#3f6b00; }
.foot { margin-top:18px; border-top:1px solid #dfe4dd; padding-top:8px; font-size:10pt; color:#5d6b66; }
a { color:#5427c4; text-decoration:none; }
"""

def build_pdf_html(p):
    price_line = p["pricing"]["text"] + ("" if p["pricing"]["confirmed"] else " (غير معلن رسميًا — اطلب عرض سعر مكتوب)")
    rows = "".join(f"<tr><th>{e(k)}</th><td>{e(v)}</td></tr>" for k, v in p["facts"].items())
    steps = "".join(f'<div class="step"><h3><span class="n">{i}</span>{e(s["t"])}</h3><p>{e(s["d"])}</p></div>' for i, s in enumerate(p["steps"], 1))
    reports = "، ".join(p["reports"])
    tips = "".join(f"<li>{e(t)}</li>" for t in p["tips"])
    watch = "".join(f"<li>{e(t)}</li>" for t in p["watchouts"])
    vids = "".join(f'<li>{e(v["title"])} — {e(v["channel"])}<br><span style="font-size:10pt;color:#5d6b66">https://www.youtube.com/watch?v={e(v["id"])}</span></li>' for v in (p.get("videos") or []))
    if not vids:
        vids = f'<li>{e(p.get("videos_note",""))}</li>'
    return f"""<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><style>{PDF_CSS}</style></head><body>
<div class="brandbar"><img src="../../assets/logo-lockup.png" alt="دفاتر"><span class="tag">تعلّم البرامج المحاسبية — {CHECKED}</span></div>
<h1>{e(p['name'])}</h1>
<p class="sub">{e(p['en'])} — {e(p['type'])} — {e(MARKET_LABEL[p['market']])}</p>
<h2>نظرة سريعة</h2>
<p>{e(p['overview'])}</p>
<table>{rows}</table>
<h2>الأنسب لـ</h2>
<p>{e(p['best_for'])}</p>
<h2>السعر (بحسب الموقع الرسمي)</h2>
<p>{e(price_line)}</p>
<p style="font-size:10.5pt;color:#5d6b66">{e(p['pricing']['note'])}</p>
<h2>خطوات العمل: من إنشاء الشركة لحد التقارير</h2>
{steps}
<h2>التقارير الأساسية</h2>
<p>{e(reports)}</p>
<h2>نقاط القوة</h2>
<ul>{''.join(f'<li>{e(s)}</li>' for s in p['strengths'])}</ul>
<h2>خد بالك من</h2>
<ul>{watch}</ul>
<h2>نصائح عملية</h2>
<ul>{tips}</ul>
<h2>فيديوهات الشرح</h2>
<ul>{vids}</ul>
<div class="note">الأسعار والروابط اتراجعت بتاريخ {CHECKED} من صفحات الشركات الرسمية، وقابلة للتغيير. راجع الصفحة الرسمية قبل أي اشتراك.</div>
<div class="foot">دفاتر — {BASE} — صفحة البرنامج: {BASE}p/{p['slug']}.html</div>
</body></html>"""

def main():
    build_index()
    build_compare()
    os.makedirs(os.path.join(ROOT, "p"), exist_ok=True)
    os.makedirs(os.path.join(ROOT, "src/pdfhtml"), exist_ok=True)
    for p in ALL:
        build_program(p)
        open(os.path.join(ROOT, "src/pdfhtml", p["slug"] + ".html"), "w", encoding="utf-8").write(build_pdf_html(p))
    print("built", len(ALL), "programs")

if __name__ == "__main__":
    main()

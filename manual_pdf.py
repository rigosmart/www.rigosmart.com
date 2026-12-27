# Builds the Rigo Smart Console user manual (HTML -> PDF with headless Chromium) for one language module.
# usage: python3 manual_pdf.py manual_en /abs/path/Rigo-Smart-Console-Manual-English.pdf
import sys, os, importlib, html, asyncio
from playwright.async_api import async_playwright

VERSION = "0.9.9"
SITE = "/home/user/site"
IMG = os.environ.get("MANUAL_IMG", "/home/user/man/img")   # print-size JPEG copies of the ui-*.png screenshots
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); mod = importlib.import_module(sys.argv[1]); L = mod.L; out = sys.argv[2]
zh = L["lang"] == "zh"

LOGO = ('<svg viewBox="0 0 100 100" class="mk"><circle cx="50" cy="50" r="47" fill="#121519"/>'
        '<circle cx="50" cy="50" r="38" fill="none" stroke="#ff6b3d" stroke-width="8"/>'
        '<path fill="none" stroke="#fff" stroke-width="4.2" stroke-linecap="round" stroke-linejoin="round" d="M22 52 C27 52 28 47 31 49 C33 51 34 58 36 55 C38 51 38 40 41 44 '
        'C43 48 43 66 46 60 C48 54 47 18 50 30 C53 44 52 78 55 66 C57 58 57 42 60 46 C62 50 62 60 64 56 C66 52 67 47 70 50 C72 52 74 52 78 52"/></svg>')
WORD = '<span class="word">r<span class="i">ı</span>go</span>'

def img(name):
    p = os.path.join(IMG, name + ".jpg")
    return "file://" + p

def block(b, lbl):
    t = b[0]
    if t == "p": return f"<p>{b[1]}</p>"
    if t == "h": return f"<h3>{b[1]}</h3>"
    if t == "list": return "<ul>" + "".join(f"<li>{x}</li>" for x in b[1]) + "</ul>"
    if t == "steps": return '<ol class="steps">' + "".join(f"<li><span>{i + 1}</span><div>{x}</div></li>" for i, x in enumerate(b[1])) + "</ol>"
    if t in ("note", "tip", "caution"): return f'<div class="box {t}"><b>{lbl[t]}</b><p>{b[1]}</p></div>'
    if t == "img":
        return f'<figure><img src="{img(b[1])}"><figcaption><b>{lbl["screen"]}</b> {b[2]}</figcaption></figure>'
    if t == "imgs":
        cells = "".join(f'<div class="dv"><img src="{img(n)}"><span>{c}</span></div>' for n, c in b[1])
        return f'<div class="devs">{cells}</div>'
    if t == "table":
        head = "".join(f"<th>{h}</th>" for h in b[1])
        rows = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in b[2])
        return f"<table><tr>{head}</tr>{rows}</table>"
    raise ValueError(t)

def build():
    v = VERSION; lbl = L["lbl"]
    toc = "".join(f'<li><span>{i + 1:02d}</span>{t}</li>' for i, (t, _, _) in enumerate(L["ch"]))
    chs = []
    for i, (t, intro, blocks) in enumerate(L["ch"]):
        body = "".join(block(b, lbl) for b in blocks).replace("{v}", v)
        chs.append(f'<section class="ch"><h2><span>{i + 1:02d}</span>{t}</h2><p class="intro">{intro.replace("{v}", v)}</p>{body}</section>')
    cjk = "'WenQuanYi Zen Hei'," if zh else ""
    css = f"""
@font-face{{font-family:Inter;src:url(file:///usr/share/fonts/opentype/inter/Inter-Regular.otf);font-weight:400}}
@font-face{{font-family:Inter;src:url(file:///usr/share/fonts/opentype/inter/Inter-Medium.otf);font-weight:500}}
@font-face{{font-family:Inter;src:url(file:///usr/share/fonts/opentype/inter/Inter-SemiBold.otf);font-weight:600}}
@font-face{{font-family:Inter;src:url(file:///usr/share/fonts/opentype/inter/Inter-Bold.otf);font-weight:700}}
@font-face{{font-family:InterD;src:url(file:///usr/share/fonts/opentype/inter/InterDisplay-Bold.otf);font-weight:700}}

@page{{size:A4;margin:16mm 16mm 18mm}}
@page:first{{margin:0}}
*{{box-sizing:border-box}}
body{{margin:0;font:400 10.4pt/1.55 Inter,{cjk}sans-serif;color:#1b2230}}
.cover{{width:210mm;height:297mm;background:#06080b;color:#fff;position:relative;overflow:hidden;page-break-after:always;padding:30mm 22mm}}
.cover:before{{content:"";position:absolute;left:0;right:0;top:0;height:9mm;background:#ff6b3d}}
.cover .brand{{display:flex;align-items:center;gap:7mm;margin-top:8mm}}
.cover .mk{{width:34mm;height:34mm}}
.word{{font:700 30mm/0.9 InterD,Inter,sans-serif;letter-spacing:-1mm;position:relative}}
.word .i{{position:relative}}
.word .i:after{{content:"";position:absolute;left:50%;top:.02em;width:.2em;height:.2em;margin-left:-.1em;border-radius:50%;background:#ff6b3d}}
.cover .sc{{display:block;font:600 4.2mm Inter,sans-serif;letter-spacing:1.6mm;color:#9aa4b2;margin-top:3mm}}
.cover .k{{margin-top:48mm;font:700 3.6mm Inter,{cjk}sans-serif;letter-spacing:1.4mm;color:#ff6b3d}}
.cover h1{{font:700 15mm/1.05 InterD,Inter,{cjk}sans-serif;margin:6mm 0 5mm;letter-spacing:-.4mm}}
.cover .sub{{font-size:5.4mm;line-height:1.4;color:#c7ced8;max-width:150mm}}
.cover .wave{{position:absolute;left:0;right:0;bottom:62mm;height:50mm}}
.cover .ft{{position:absolute;left:22mm;right:22mm;bottom:22mm;border-top:.3mm solid #2a313b;padding-top:5mm;display:flex;justify-content:space-between;color:#9aa4b2;font-size:3.4mm}}
.toc{{page-break-after:always}}
h1.t{{font:700 22pt InterD,Inter,{cjk}sans-serif;margin:0 0 8mm}}
.toc ol{{list-style:none;padding:0;margin:0}}
.toc li{{display:flex;gap:9mm;padding:3mm 0;border-bottom:.25mm solid #e3e7ec;font-size:11.5pt}}
.toc li span{{color:#e0552b;font-weight:700;width:9mm}}
.ch{{page-break-before:always}}
.ch:first-of-type{{page-break-before:auto}}
h2{{font:700 20pt/1.2 InterD,Inter,{cjk}sans-serif;margin:0 0 4mm;padding-bottom:3mm;border-bottom:.8mm solid #ff6b3d}}
h2 span{{color:#e0552b;margin-right:4mm}}
.intro{{font-size:11.5pt;color:#2b3442;margin:0 0 5mm}}
h3{{font:700 13pt InterD,Inter,{cjk}sans-serif;margin:7mm 0 2mm;page-break-after:avoid}}
p{{margin:0 0 3mm}}
ul{{margin:0 0 4mm;padding-left:5mm}} li{{margin:0 0 1.6mm}}
ol.steps{{list-style:none;padding:0;margin:0 0 4mm}}
ol.steps li{{display:flex;gap:4mm;padding:2.4mm 0;border-bottom:.25mm solid #e3e7ec;page-break-inside:avoid}}
ol.steps li span{{flex:none;width:6.5mm;height:6.5mm;border-radius:50%;background:#121a26;color:#fff;font-weight:700;font-size:9pt;display:flex;align-items:center;justify-content:center}}
.box{{border-left:1.2mm solid #ff6b3d;background:#fff1eb;padding:3mm 4mm;margin:4mm 0;page-break-inside:avoid}}
.box.tip{{border-color:#3b6ea5;background:#edf2f8}}
.box.caution{{border-color:#c0392b;background:#fbecea}}
.box b{{display:block;font-size:8pt;letter-spacing:.6mm;text-transform:uppercase;margin-bottom:1mm}}
.box p{{margin:0}}
figure{{margin:4mm 0 5mm;page-break-inside:avoid}}
figure img{{width:100%;border-radius:2mm;display:block;box-shadow:0 0 0 .3mm #d5dae1}}
figcaption{{font-size:8.6pt;color:#566170;margin-top:2mm}}
figcaption b{{color:#e0552b;font-size:7.6pt;letter-spacing:.5mm;text-transform:uppercase;margin-right:2mm}}
table{{width:100%;border-collapse:collapse;margin:4mm 0;font-size:9.6pt;page-break-inside:avoid}}
th{{background:#121a26;color:#fff;text-align:left;padding:2.6mm 3mm;font-weight:600}}
td{{padding:2.6mm 3mm;border-bottom:.25mm solid #e3e7ec;vertical-align:top}}
tr:nth-child(odd) td{{background:#f7f9fb}}
.devs{{display:flex;gap:4mm;align-items:flex-end;justify-content:center;margin:4mm 0;page-break-inside:avoid}}
.devs .dv{{flex:1 1 0;text-align:center;font-size:8.6pt;color:#566170;font-weight:600}}
.devs img{{width:100%;border-radius:2mm;box-shadow:0 0 0 .3mm #d5dae1;margin-bottom:2mm;max-height:80mm;object-fit:contain}}
"""
    wave = ('<svg class="wave" viewBox="0 0 800 160" preserveAspectRatio="none"><path fill="none" stroke="#ff6b3d" stroke-width="2.4" '
            'd="M0 80 C60 80 90 60 130 62 C170 64 180 100 220 104 C260 108 260 40 300 36 C330 33 320 130 360 140 C400 150 400 30 440 18 '
            'C470 10 470 120 510 120 C550 120 560 60 600 58 C640 56 660 96 700 96 C740 96 760 78 800 78"/></svg>')
    cover = (f'<div class="cover"><div class="brand">{LOGO}<div>{WORD}<span class="sc">SMART CONSOLE</span></div></div>'
             f'<div class="k">{L["cover_kicker"]}</div><h1>Rigo Smart Console</h1><div class="sub">{L["cover_sub"]}</div>{wave}'
             f'<div class="ft"><span>{L["cover_for"]}</span><span>{L["cover_ver"].replace("{v}", v)}</span></div></div>')
    return (f'<!DOCTYPE html><html lang="{L["lang"]}"><head><meta charset="utf-8"><style>{css}</style></head><body>{cover}'
            f'<div class="toc"><h1 class="t">{L["contents"]}</h1><ol>{toc}</ol></div>{"".join(chs)}</body></html>')

async def main():
    h = build()
    hp = out.replace(".pdf", ".html"); open(hp, "w").write(h)
    foot = (f'<div style="width:100%;font:7.5pt Inter,WenQuanYi Zen Hei,sans-serif;color:#7a8492;padding:0 16mm;display:flex;justify-content:space-between">'
            f'<span>{html.escape(L["foot"].replace("{v}", VERSION))}</span><span class="pageNumber"></span></div>')
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/tmp/chromium", args=["--no-sandbox", "--no-zygote", "--allow-file-access-from-files"])
        pg = await b.new_page()
        await pg.goto("file://" + hp, wait_until="load"); await pg.wait_for_timeout(1500)
        await pg.pdf(path=out, format="A4", print_background=True, display_header_footer=True,
                     header_template="<div></div>", footer_template=foot, prefer_css_page_size=True)
        await b.close()
    print("ok", out)
asyncio.run(main())

# -*- coding: utf-8 -*-
"""Build index.html for After Vespers from data.py + art.py + the reference app logic."""
import base64
import html
import json
import re
import sys

sys.path.insert(0, "/home/user/vespers")
import art  # noqa: E402
import data  # noqa: E402

REF = "/home/user/uploads/d0f76c8d/a2f249406acfc7300385fa4a874aca74_02.txt"
OUT = "/home/user/vespers/index.html"

HEADER_ART = open("/home/user/vespers/header.svg", encoding="utf-8").read().strip()


def esc(s):
    return html.escape(s, quote=True)


def data_uri(svg):
    return "data:image/svg+xml;base64," + base64.b64encode(svg.encode("utf-8")).decode("ascii")


CSS = r"""
:root{--ink:#33251a;--red:#8a1f24;--pale:#f3e4c6;--muted:#7c6650;--line:#e3d3b5;--paper:#f8f0dc;
--Crimson:#8d1f26;--Burgundy:#5e1422;--Red:#b33a2e;--Rose:#c98588;--Pink:#dba7a0;--Gold:#c39a3f;
--Yellow:#d8b65a;--Ochre:#b07a2a;--Orange:#c96a32;--Rust:#a3512c;--Brown:#6f4528;--Forest:#33523a;
--Green:#4d6b45;--Moss:#77804a;--Azure:#46688a;--Blue:#5a7fa3;--Indigo:#3c3d6b;--Purple:#6a4a7c;
--Silver:#a9adb3;--Gray:#8a8479;--Sable:#2a221d;--Black:#1c1815;--Ivory:#efe2c4;--Cream:#e8d5ac;--White:#f7f0e1}
*{box-sizing:border-box}html{scroll-padding-top:83px}
body{margin:0;background:var(--paper);color:var(--ink);font:15px/1.55 Palatino,"Palatino Linotype","Book Antiqua",Georgia,serif}
button,input,select,textarea{color:inherit;font:inherit}button,select{cursor:pointer;border:0;background:transparent;padding:0}
button,a,input,select{-webkit-tap-highlight-color:transparent}
button{display:inline-flex;align-items:center;justify-content:center;gap:8px}
button:focus-visible,input:focus-visible,select:focus-visible,a:focus-visible{outline:2px solid #b0713a;outline-offset:3px}
[hidden]{display:none!important}
svg:not(.art){width:19px;height:19px;stroke:currentColor;stroke-width:1.65;stroke-linecap:round;stroke-linejoin:round;fill:none;flex-shrink:0}
.shell{width:min(91%,1290px);margin:auto}
header{color:#fff1df;background:radial-gradient(ellipse at 71% 110%,#8a2a24,transparent 56%),linear-gradient(114deg,#22080c,#5a1218 67%,#300b10);overflow:hidden;position:relative}
.cover{height:clamp(235px,21vw,288px);display:flex;align-items:center;position:relative}
.art{position:absolute;right:0;height:105%;top:-2%;width:48%;mask-image:linear-gradient(90deg,transparent,#000 14% 86%,transparent);pointer-events:none}
.brand{position:relative;z-index:1}
.eyebrow,.meta,.idx,.over{font-weight:700;letter-spacing:.14em;font-size:11px;text-transform:uppercase}
.eyebrow{color:#f0cf9e;display:flex;align-items:center;gap:13px;letter-spacing:.25em}
.eyebrow:after{content:"";height:1px;width:56px;background:#c98b5a}
h1,h2,h3,p{margin:0}h1,h2,h3,.large{font-weight:400;line-height:1.2;letter-spacing:-.01em}
h1{font-size:clamp(52px,6.5vw,94px);line-height:1.08;margin:0 0 13px -3px;text-wrap:balance}
h1 em{color:#f4c98f;font-weight:400;font-style:italic}
.sub{font-size:15px;display:flex;gap:15px;align-items:center;color:#f0dcc0}.sub b{color:#f0c98f}
.toolbar{position:sticky;z-index:5;top:0;background:var(--paper);border-bottom:1px solid var(--line)}
.bar,.tabs,.row,.brow,.footer,.tools,.actions,.meta,.dialogbar{display:flex;align-items:center;justify-content:space-between}
.bar{gap:20px;min-height:73px}.tabs{gap:clamp(16px,2.6vw,43px);align-self:stretch}
.tabs button{white-space:nowrap;position:relative;font-size:15px;gap:5px;color:#6b5540}
.tabs button.active,.tabs button:hover{color:var(--red)}
.tabs button.active{font-weight:700}
.tabs button.active:after{content:"";position:absolute;bottom:-1px;height:3px;left:0;right:0;background:var(--red)}
.tabs button svg{width:13px;height:13px}
.tools{gap:16px}
.search{display:flex;align-items:center;gap:10px;background:#fffdf6;border:1px solid var(--line);border-radius:30px;padding:0 15px;height:41px;min-width:0;color:var(--muted)}
.search input{width:clamp(130px,14vw,225px);min-width:0;border:0;background:none;padding:0;font-size:14px;color:var(--ink);outline:0}
.search:focus-within{border-color:var(--red)}
#saved{color:var(--red);font-weight:700;font-size:14px;min-height:42px}
#saved[aria-pressed=true] svg,.love[aria-pressed=true] svg{fill:var(--red);stroke:var(--red)}
#count{font-size:12px;background:#f0dfc4;border-radius:20px;padding:2px 7px}
#panel,#chosen{display:flex;flex-wrap:wrap;gap:8px;padding-top:18px}
#panel button,#chosen button,.tags span,.clear{display:inline-flex;align-items:center;gap:8px;background:#fffdf6;border:1px solid var(--line);border-radius:30px;font-size:14px;min-height:39px;padding:6px 15px}
#panel button[aria-pressed=true],#panel button:hover,.clear:hover{background:var(--red);color:white;border-color:var(--red)}
#panel small{opacity:.74}
#chosen button{color:var(--red);background:var(--pale);font-size:13px;min-height:32px;padding:5px 13px}
#chosen button svg{width:13px;height:13px}
#chosen .reset{background:none;border:0;text-decoration:underline}
.row{padding:25px 0 21px;gap:10px}
.large{font-size:clamp(27px,2.8vw,42px)}
.brow{gap:14px;align-items:baseline}.brow span{color:var(--muted);font-size:14px;white-space:nowrap}
.order{display:flex;align-items:center;position:relative;gap:6px;color:#6b5540;font-size:14px}.order svg{pointer-events:none;position:absolute;right:0;width:16px}
select{appearance:none;padding:8px 23px 8px 6px;font-weight:700;max-width:142px}
.grid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:40px 24px}
article{min-width:0;display:flex;flex-direction:column}
.visual{background:#fffdf7;position:relative;border:1px solid #e7d7b9;border-radius:12px;overflow:hidden}
.open{display:block;width:100%;aspect-ratio:4/5;position:relative}
.open img{width:100%;height:100%;object-fit:contain;display:block;position:absolute;inset:0;padding:10px;transition:transform .35s}
.idx,.love{position:absolute;top:11px;background:#fffaf0f5;color:var(--red);border:1px solid #e6d3b3}
.idx{left:11px;line-height:1;border-radius:18px;padding:7px 10px;letter-spacing:.1em}
.love{top:9px;right:9px;border-radius:50%;width:39px;height:39px}
.meta{margin:14px 0 4px;color:var(--red);letter-spacing:.18em;font-size:10px}
.swatches{display:flex;gap:4px}.swatches i,#panel i{border:1px solid #4a2c1a22;display:block;width:13px;height:13px;border-radius:50%}
h2{font-size:clamp(23px,2.05vw,31px);line-height:1.24}h2 button{text-align:left;letter-spacing:inherit;display:block}
.summary{margin:8px 0 15px;font-size:14px;color:var(--muted);line-height:1.45}
.actions{gap:8px;margin-top:auto}
.actions button,.primary,.other{border:1px solid #d9c2a3;color:var(--red);min-height:43px;border-radius:7px;font-size:14px;font-weight:700}
.copy{flex:1}.actions svg{width:17px;height:17px}.show{width:43px}
.actions button:hover,.primary{background:var(--red);color:#fff;border-color:var(--red)}
.actions .copy{background:var(--red);color:white;border-color:var(--red)}
.actions .copy:hover,.primary:hover{background:#5f1216}
@media(hover:hover){.open:hover img{transform:scale(1.04)}.love:hover,.other:hover,.round:hover{background:var(--pale)}}
.footer{border-top:1px solid var(--line);margin-top:48px;padding:26px 0 46px;color:var(--red);font-size:14px}.footer a{color:inherit}
.footer i{font:italic 23px Palatino,"Book Antiqua",Georgia,serif}
#empty{text-align:center;padding:65px 0}#empty p{color:var(--muted);margin:12px 0 20px}
details{margin-top:12px}summary{cursor:pointer}.live details{display:none}
dialog{color:var(--ink);background:var(--paper);border:0;max-width:none;max-height:92vh;max-height:92dvh;border-radius:17px;padding:0;width:min(950px,94vw);overscroll-behavior:contain}
dialog::backdrop{background:rgba(28,14,4,.7);backdrop-filter:blur(5px)}
.dialogbar{position:sticky;top:0;background:var(--paper);padding:12px 20px;border-bottom:1px solid var(--line);z-index:2}
.round{height:39px;width:39px;border-radius:50%;color:var(--red);border:1px solid var(--line)}
.round:disabled{opacity:.3;cursor:default}
.pager{display:flex;gap:13px;align-items:center;font-size:14px}
.dialogbar .love{position:static;background:transparent}.dialogbar .tools{gap:9px}
.spread{display:grid;grid-template-columns:44% 56%;align-items:center}
#big{display:block;position:relative;margin:20px;width:calc(100% - 40px);background:#fffdf7;border-radius:9px;overflow:hidden;cursor:zoom-in}
#big img{width:100%;height:min(65vh,600px);object-fit:contain;display:block}
#big span{position:absolute;bottom:10px;right:10px;background:#fffdf7;display:flex;align-items:center;justify-content:center;width:35px;height:35px;border-radius:50%;border:1px solid var(--line)}
.words{padding:28px 32px 30px 10px}
.over{color:var(--red);letter-spacing:.16em}.words h3{font-size:clamp(34px,3.6vw,48px);margin:6px 0 12px}
.words p{color:var(--muted);font-size:15px}
.tags{display:flex;flex-wrap:wrap;gap:5px;margin:14px 0 22px}
.tags span{font-size:12px;padding:4px 9px;background:#f2e3c6;min-height:26px;border:0}
#prompt{margin:8px 0 18px;line-height:1.59;font-size:16px;user-select:all;-webkit-user-select:all}
.duo{display:flex;gap:9px}.primary,.other{flex:1;padding:10px 12px;min-height:46px}
#zoom{width:max-content;max-width:98vw;background:#fffdf7}#zoom img{display:block;max-width:96vw;max-height:91vh;max-height:91dvh;object-fit:contain}#zoom .round{position:absolute;right:6px;top:6px;background:#fffdf7;z-index:4}
#manual{width:min(480px,90vw);padding:20px}
textarea{width:100%;height:40vh;resize:vertical;margin:10px 0}
#toast{position:fixed;bottom:20px;left:50%;transform:translateX(-50%);background:#3a1c0e;color:#fff;padding:13px 23px;border-radius:30px;z-index:40;margin:auto;box-shadow:0 4px 20px #2a140630;width:max-content;max-width:94vw;text-align:center;font-size:14px;pointer-events:none}
#toast:empty{display:none}
@media(max-width:1050px){.grid{grid-template-columns:repeat(3,minmax(0,1fr));gap:32px 19px}.tabs{gap:18px}.bar{gap:12px}.tools{gap:11px}.search{padding:0 10px;gap:6px}}
@media(max-width:900px){.bar{display:flex;flex-direction:column-reverse;gap:0;padding-top:12px}.tabs{height:51px;justify-content:space-between;gap:4px}.bar>.tools{width:100%;gap:20px}.search{flex:1;padding:0 14px}.search input{flex:1;width:100%;font-size:16px}.cover{height:210px}.art{right:-4%;width:51%}html{scroll-padding-top:118px}}
@media(max-width:730px){.grid{grid-template-columns:repeat(2,minmax(0,1fr));gap:28px 14px}.cover{height:178px}h1{font-size:8vw;margin-left:-2px}.eyebrow{font-size:10px}.sub{gap:8px;font-size:13px}.spread{display:block}.words{padding:16px 20px 22px}.dialogbar{padding:8px 13px}#big{margin:12px 12px 0;width:calc(100% - 24px)}#big img{height:38vh}.words h3{font-size:32px}.tags{margin:12px 0 16px}.duo{position:sticky;bottom:0;background:var(--paper);padding:10px 0}.primary,.other{font-size:13px;padding:9px}.words{padding-bottom:8px}.large{font-size:29px}.brow{gap:8px}.order label{display:none}}
@media(max-width:530px){
 .shell{width:92%}.grid{gap:24px 12px}.cover{height:154px}.art{width:55%;right:-7%;height:100%;top:0}.eyebrow{font-size:9px;letter-spacing:.19em;gap:8px}.eyebrow:after{width:26px}
 h1{font-size:8.2vw;margin:7px 0 10px -1px}.sub{font-size:12px;gap:6px}.sub b,.sub .amount{display:none}
 .bar>.tools{gap:12px}.tabs button{font-size:13px;gap:1px}.tabs button svg{width:11px}.tabs{height:46px}.search{height:39px}#saved{font-size:13px;gap:5px}
 .row{padding:16px 0 14px}.brow span{font-size:12px}.large{font-size:25px}.order{font-size:13px}.order select{max-width:112px}
 #panel,#chosen{gap:6px;padding-top:12px}#panel button,#chosen button{padding:6px 11px;font-size:13px;gap:5px;min-height:36px}
 .visual{border-radius:9px}.open{aspect-ratio:.71}.open img{padding:4px}.idx{font-size:10px;padding:5px 7px;top:6px;left:6px}.love{top:5px;right:5px;height:34px;width:34px}.love svg{width:17px}
 h2{font-size:clamp(18px,5vw,24px);line-height:1.26;margin-bottom:10px}.summary{display:none}.meta{margin:10px 0 5px;font-size:9px;letter-spacing:.1em}.swatches{gap:2px}.swatches i{width:11px;height:11px}
 .actions{gap:5px}.actions button{min-height:40px;font-size:12px;gap:5px}.actions svg{width:15px}.show{width:34px}.footer{font-size:12px}.footer i{font-size:21px}
}
@media(max-width:370px){.tabs button{font-size:12px}.tabs button svg,.actions .copy svg{display:none}.large{font-size:22px}.brow{gap:4px}.brow span{font-size:11px}.duo{flex-direction:column;position:static}.actions button{font-size:11px}}
@media(prefers-reduced-motion:reduce){*{transition:none!important}}
"""

SYMBOLS = """<svg aria-hidden="true" style="position:absolute;width:0;height:0">
<symbol id="heart" viewBox="0 0 24 24"><path d="M20.6 5.5c-2.3-2.4-6.1-2.4-8.6.4C9.5 3.1 5.7 3.1 3.4 5.5c-2.6 2.8-1.8 6.5.6 8.8L12 22l8-7.7c2.4-2.3 3.2-6 .6-8.8Z"/></symbol>
<symbol id="copy" viewBox="0 0 24 24"><rect x="8" y="8" width="13" height="14" rx="2.5"/><path d="M15 5V4a2 2 0 0 0-2-2H5a2 2 0 0 0-2 2v11a2 2 0 0 0 2 2h.3"/></symbol>
<symbol id="arrow" viewBox="0 0 24 24"><path d="M5 19 19 5M6 5h13v13"/></symbol>
<symbol id="down" viewBox="0 0 24 24"><path d="m5 9 7 7 7-7"/></symbol>
<symbol id="cross" viewBox="0 0 24 24"><path d="m5 5 14 14M19 5 5 19"/></symbol>
<symbol id="lens" viewBox="0 0 24 24"><circle cx="10" cy="10" r="7.5"/><path d="m16 16 6 6"/></symbol>
</svg>"""

FAVICON = ('data:image/svg+xml,' + '%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 64 64%22%3E'
           '%3Crect width=%2264%22 height=%2264%22 rx=%2214%22 fill=%22%235a1218%22/%3E'
           '%3Cpath d=%22M32 10l6 10 9-3-3 9 8 6-9 4 1 10-9-5-6 9-6-9-9 5 1-10-9-4 8-6-3-9 9 3z%22 fill=%22%23f0c98f%22/%3E%3C/svg%3E')


def article_html(look):
    svg = art.build_svg(look["art"])
    uri = data_uri(svg)
    sw = "".join(f'<i title="{esc(c)}" style="background:var(--{c})"></i>' for c in look["Color"])
    t = esc(look["title"])
    return (
        f'<article id="look{int(look["id"])}" data-id="{look["id"]}">\n'
        f' <div class="visual"><button class="open" aria-label="View {t}"><img src="{uri}" alt="{esc(look["desc"])}" '
        f'loading="lazy" decoding="async"><span class="idx">{look["id"]}</span></button>'
        f'<button class="love" aria-label="Save {t}"><svg><use href="#heart"/></svg></button></div>\n'
        f' <div class="meta"><span>{esc(look["Style"][0])}</span><div class="swatches">{sw}</div></div>\n'
        f' <h2><button class="read">{t}</button></h2>\n'
        f' <div class="summary">{esc(look["desc"])}</div><div class="actions"><button class="copy"><svg><use href="#copy"/></svg>Copy prompt</button>'
        f'<button class="show" aria-label="Open {t}"><svg><use href="#arrow"/></svg></button></div>\n'
        f' <details><summary>Outfit prompt</summary>{esc(look["prompt"])}</details></article>'
    )


def json_data():
    rows = []
    for L in data.LOOKS:
        rows.append({k: L[k] for k in ("id", "title", "desc", "prompt", "Style", "Season", "Color", "Collection")})
    return json.dumps(rows, ensure_ascii=False, separators=(",", ":"))


def app_script():
    src = open(REF, encoding="utf-8").read()
    m = re.search(r"<script>const \$=.*?</script>", src, re.S)
    js = m.group(0)[len("<script>"):-len("</script>")]
    js = js.replace("key='afterHours-nyan-v1'", "key='afterVespers-v1'")
    js = js.replace("'The edit'", "'The roll'")
    return js


def build():
    looks = data.LOOKS
    n = len(looks)
    cards = "\n".join(article_html(L) for L in looks)
    page = f"""<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>After Vespers \u2022 Minstrel &amp; Maid</title>
<meta name="description" content="A medieval outfit prompt library: {n} looks from court gowns to garrison plate.">
<meta name="theme-color" content="#3a0d12">
<link rel="icon" href="{FAVICON}">
<style>{CSS}</style>
</head><body id="top">
{SYMBOLS}
<header><div class="shell cover">
<div class="brand"><div class="eyebrow">Minstrel &amp; Maid</div><h1>After <em>Vespers</em></h1>
<div class="sub">Medieval outfit prompt library <b>\u2726</b> <span class="amount">{n} looks</span></div></div>
{HEADER_ART}
</div></header>
<div class="toolbar"><div class="shell bar">
<nav class="tabs" aria-label="Browse outfits"><button class="active" id="all">All looks</button></nav>
<div class="tools"><label class="search"><svg><use href="#lens"/></svg><input id="search" type="search" aria-label="Search outfits" placeholder="Search outfits\u2026" autocomplete="off"></label>
<button id="saved" aria-pressed="false"><svg><use href="#heart"/></svg>Saved <span id="count">0</span></button></div>
</div></div>
<main class="shell" id="library">
<div id="panel" hidden></div><div id="chosen" hidden></div>
<div class="row"><div class="brow"><div class="large" id="heading">The roll</div><span id="total" aria-live="polite">{n} looks</span></div>
<div class="order"><label for="sort">Sort by</label><select id="sort" aria-label="Sort by"><option>Featured</option><option>Look number</option><option>Newest first</option><option>Name A\u2013Z</option></select><svg><use href="#down"/></svg></div></div>
<div id="empty" hidden><h3></h3><p></p><button class="clear">Show all looks</button></div>
<section class="grid" aria-label="Outfits">
{cards}
</section>
</main>
<footer class="footer shell"><i>After Vespers</i><span>Minstrel &amp; Maid</span><a href="#top">Back to top \u2191</a></footer>
<dialog id="detail" aria-labelledby="title"><div class="dialogbar"><div class="pager"><button class="round" id="prev" aria-label="Previous look">\u2190</button><span id="where"></span><button class="round" id="next" aria-label="Next look">\u2192</button></div>
<div class="tools"><button class="love"><svg><use href="#heart"/></svg></button><button class="round" id="close" aria-label="Close"><svg><use href="#cross"/></svg></button></div></div>
<div class="spread"><button id="big" aria-label="Enlarge image"><img alt=""><span><svg><use href="#lens"/></svg></span></button>
<div class="words"><div class="over" id="edition"></div><h3 id="title"></h3><p id="desc"></p><div class="tags"></div><div class="over">Outfit prompt</div><div id="prompt" tabindex="0"></div>
<div class="duo"><button class="primary" id="only"><svg><use href="#copy"/></svg>Copy prompt</button><button class="other" id="both">Copy with caption</button></div></div></div></dialog>
<dialog id="zoom" aria-label="Full outfit image"><button class="round" aria-label="Close image"><svg><use href="#cross"/></svg></button><img alt=""></dialog>
<dialog id="manual"><p>Select the text below and choose Copy.</p><textarea readonly aria-label="Text to copy"></textarea><button class="clear">Done</button></dialog>
<div role="status" id="toast"></div>
<script id="outfits" type="application/json">{json_data()}</script>
<script>{app_script()}</script></body></html>
"""
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(page)
    return len(page)


if __name__ == "__main__":
    size = build()
    print("wrote", OUT, size, "bytes")

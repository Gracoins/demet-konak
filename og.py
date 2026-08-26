# -*- coding: utf-8 -*-
"""1200x630 link onizleme karti uretir -> og.png"""
import os
from playwright.sync_api import sync_playwright

D = os.path.dirname(os.path.abspath(__file__))
HTML = f"""<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Marcellus&family=Manrope:wght@300;400;500&display=swap" rel="stylesheet">
<style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1200px;height:630px;overflow:hidden;font-family:'Manrope',sans-serif;
 background:linear-gradient(115deg,#0b2e33 0%,#12414a 52%,#1a5560 100%);color:#f6faf9;
 display:flex;align-items:center}}
.l{{flex:1;padding:0 0 0 74px}}
.eyebrow{{font-size:15px;letter-spacing:.34em;text-transform:uppercase;color:#8ad3dc;margin-bottom:22px}}
h1{{font-family:'Marcellus',serif;font-weight:400;font-size:70px;line-height:1.06;letter-spacing:-.01em}}
h1 em{{font-style:italic;color:#8ad3dc}}
p{{margin-top:22px;font-size:22px;font-weight:300;color:rgba(246,250,249,.8);line-height:1.5;max-width:520px}}
.rule{{width:64px;height:2px;background:linear-gradient(90deg,#8ad3dc,#c8a97e);margin:30px 0 26px}}
.tags{{display:flex;gap:12px;flex-wrap:wrap;margin-top:4px}}
.tags span{{border:1px solid rgba(138,211,220,.4);border-radius:100px;padding:8px 18px;
 font-size:14px;letter-spacing:.14em;text-transform:uppercase;color:#8ad3dc}}
.r{{width:430px;height:630px;position:relative;flex:none}}
.r img{{width:100%;height:100%;object-fit:cover}}
.r::after{{content:"";position:absolute;inset:0;
 background:linear-gradient(90deg,#0b2e33 0%,rgba(11,46,51,.62) 18%,rgba(11,46,51,.18) 48%,rgba(11,46,51,0) 78%)}}
</style></head><body>
<div class="l">
  <div class="eyebrow">Altıeylül · Balıkesir</div>
  <h1>Demet <em>Konak</em></h1>
  <div class="rule"></div>
  <p>Fonksiyonel tıp yaklaşımıyla kişiye özel beslenme danışmanlığı.</p>
  <div class="tags"><span>Fonksiyonel Tıp</span><span>Kilo Yönetimi</span><span>Online Danışmanlık</span></div>
</div>
<div class="r"><img src="foto/ofis.jpg"></div>
</body></html>"""

p = os.path.join(D, "_og.html")
open(p, "w", encoding="utf-8").write(HTML)
with sync_playwright() as pw:
    b = pw.chromium.launch()
    pg = b.new_page(viewport={"width": 1200, "height": 630}, device_scale_factor=1)
    pg.goto("file:///" + p.replace("\\", "/"))
    pg.wait_for_timeout(2200)
    pg.screenshot(path=os.path.join(D, "og.png"))
    b.close()
os.remove(p)
print("og.png hazir:", os.path.getsize(os.path.join(D, "og.png")) // 1024, "KB")

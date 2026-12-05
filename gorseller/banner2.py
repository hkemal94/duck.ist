"""Site banner'ı, 2. sürüm: Ayşenur'un örneğine göre (koyu yeşil eğik panel, serif başlık, yıldızlar, sarı düğme).
Fotoğraf sitedeki ürün fotoğrafı (Pixie Army); sıcak renk, ışık ve gölge eklenir.
Çalıştır: python3 banner2.py && node cikar.js html/liste2.json
Not: jpg/ içindeki yeni banner’lar artık panodaki banner yapıcıyla (pano/banner.js) üretiliyor; bu dosya ilk taslak."""
import os, json

HERE = os.path.dirname(os.path.abspath(__file__))
os.makedirs(os.path.join(HERE, 'html'), exist_ok=True)
CR, GD, AM = '#F6EFE3', '#E9B949', '#F7AB25'

BASE = """<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Tinos:ital@0;1&family=Poppins:wght@600&display=swap" rel="stylesheet">
<style>
*{box-sizing:border-box;margin:0}
html,body{width:{W}px;height:{H}px;overflow:hidden;background:#1d2a1f}
body{position:relative;font-family:Tinos,serif;color:{CR}}
.bg,.ph{position:absolute;background:url(../src/{IMG}.jpg) no-repeat;background-size:cover}
.bg{inset:-60px;filter:blur(40px) sepia(.32) saturate(1.15) brightness(.86) contrast(1.06)}
.ph{filter:sepia(.32) saturate(1.15) brightness(.86) contrast(1.06)}
.warm{position:absolute;inset:0;background:linear-gradient(200deg,rgba(255,170,80,.28),rgba(60,30,10,0) 45%),radial-gradient(ellipse at 60% 55%,rgba(0,0,0,0) 35%,rgba(10,6,2,.55) 100%);mix-blend-mode:multiply}
.glow{position:absolute;inset:0;background:linear-gradient(200deg,rgba(255,190,110,.22),transparent 40%)}
.bk{position:absolute;border-radius:50%;background:radial-gradient(circle,rgba(255,214,140,.95),rgba(255,180,90,.35) 45%,transparent 70%);filter:blur(1.5px);mix-blend-mode:screen}
.pn{position:absolute;background:rgba(22,52,33,.9);backdrop-filter:blur(6px)}
h1{font-weight:400;line-height:.96;letter-spacing:-.01em}
.sub{font-style:italic;line-height:1.12}
.cta{display:inline-flex;align-items:center;justify-content:center;background:{AM};color:#2a1d05;font:600 1em Poppins,sans-serif;letter-spacing:.04em;border-radius:22px}
.st{position:absolute;fill:none;stroke:{GD};stroke-linecap:round;stroke-linejoin:round}
</style></head><body>{BODY}</body></html>""" .replace('{CR}', CR).replace('{AM}', AM).replace('{GD}', GD)

SPARK = '<svg class="st" style="{s}" viewBox="0 0 100 100" stroke-width="{w}"><path d="M50 4C53 38 62 47 96 50C62 53 53 62 50 96C47 62 38 53 4 50C38 47 47 38 50 4Z"/></svg>'
STAR = '<svg class="st" style="{s}" viewBox="0 0 100 100" stroke-width="{w}"><path d="M50 6L62 40L97 39L68 60L80 94L51 72L20 93L33 59L4 38L39 40Z" transform="rotate({r} 50 50)"/></svg>'


def bokeh(spots):
    return ''.join(f'<i class="bk" style="left:{x}px;top:{y}px;width:{d}px;height:{d}px;opacity:{o}"></i>' for x, y, d, o in spots)


def page(fn, w, h, img, body):
    html = BASE.replace('{W}', str(w)).replace('{H}', str(h)).replace('{IMG}', img).replace('{BODY}', body)
    open(os.path.join(HERE, 'html', fn + '.html'), 'w', encoding='utf8').write(html)
    return {'f': fn, 'w': w, 'h': h}


F = []
# Bilgisayar 2500×1000: fotoğraf sağda, ok biçimli yeşil panel solda
F.append(page('01-banner-bilgisayar-v2', 2500, 1000, 'pixie_army', f"""
<div class="bg"></div>
<div class="ph" style="left:1150px;top:0;width:1300px;height:1000px;background-position:50% 66%;-webkit-mask-image:linear-gradient(90deg,transparent,#000 22%,#000 90%,transparent)"></div>
<div class="warm"></div><div class="glow"></div>
{bokeh([(1180,40,70,.7),(1290,150,34,.8),(2240,60,90,.55),(2380,210,44,.8),(2150,300,26,.9),(1420,70,22,.9),(2420,520,60,.5),(1100,330,40,.6),(2000,30,30,.8)])}
<div class="pn" style="inset:0 auto 0 0;width:1180px;clip-path:polygon(0 0,880px 0,1180px 50%,880px 100%,0 100%)"></div>
{SPARK.format(s='left:96px;top:96px;width:120px;height:120px', w=3.2)}
{SPARK.format(s='left:200px;top:70px;width:50px;height:50px', w=4)}
{STAR.format(s='left:860px;top:250px;width:84px;height:84px', w=3.6, r=-12)}
{STAR.format(s='left:820px;top:700px;width:90px;height:96px', w=3.4, r=14)}
<div style="position:absolute;left:150px;top:190px;width:760px">
 <h1 style="font-size:184px">Aralık’ı<br>yanına al</h1>
 <p class="sub" style="font-size:62px;margin-top:50px">Canvie çantalarda<br>%18–27 indirim</p>
 <div style="display:flex;align-items:center;gap:34px;margin-top:56px"><span class="cta" style="font-size:34px;width:290px;height:96px">KEŞFET</span><span style="font:400 34px Poppins,sans-serif;opacity:.85">31 Aralık’a kadar</span></div>
</div>"""))

# Telefon 1080×1512: fotoğraf üstte, yeşil panel altta, üst kenarı ok biçimli
F.append(page('02-banner-telefon-v2', 1080, 1512, 'pixie_army', f"""
<div class="bg"></div>
<div class="ph" style="left:0;top:0;width:1080px;height:1000px;background-position:50% 58%"></div>
<div class="warm"></div><div class="glow"></div>
{bokeh([(60,40,60,.7),(170,140,28,.85),(880,50,80,.55),(990,230,34,.8),(780,170,22,.9),(30,380,36,.6)])}
<div class="pn" style="inset:auto 0 0 0;height:640px;clip-path:polygon(0 100px,540px 0,1080px 100px,1080px 100%,0 100%)"></div>
{SPARK.format(s='left:80px;top:900px;width:96px;height:96px', w=3.4)}
{SPARK.format(s='left:166px;top:880px;width:40px;height:40px', w=4.4)}
{STAR.format(s='left:900px;top:1010px;width:76px;height:76px', w=3.8, r=-12)}
{STAR.format(s='left:930px;top:1420px;width:56px;height:70px', w=3.8, r=14)}
<div style="position:absolute;left:96px;right:96px;top:960px">
 <h1 style="font-size:140px">Aralık’ı<br>yanına al</h1>
 <p class="sub" style="font-size:50px;margin-top:30px">Canvie çantalarda %18–27 indirim</p>
 <div style="display:flex;align-items:center;gap:28px;margin-top:40px"><span class="cta" style="font-size:30px;width:250px;height:84px">KEŞFET</span><span style="font:400 30px Poppins,sans-serif;opacity:.85">31 Aralık’a kadar</span></div>
</div>"""))

json.dump(F, open(os.path.join(HERE, 'html', 'liste2.json'), 'w'), indent=1)
print(len(F), 'çerçeve')

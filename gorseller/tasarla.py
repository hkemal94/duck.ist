"""duck.ist Aralık–Ocak görsel seti: her çerçeve için bir HTML üretir.
Çalıştır: python3 tasarla.py && node cikar.js  (PNG'ler png/ klasörüne)
Fotoğraflar src/ içinde, duck.ist sitesindeki ürün fotoğraflarından."""
import os, json

G, N, A, C, L = '#1C7E3C', '#031C37', '#F7AB25', '#FBF6EA', '#F5F5F5'
HERE = os.path.dirname(os.path.abspath(__file__))
os.makedirs(os.path.join(HERE, 'html'), exist_ok=True)

BASE = f"""<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Poppins:ital,wght@0,400;0,500;0,600;0,700;0,800;1,600&display=swap" rel="stylesheet">
<style>
*{{box-sizing:border-box;margin:0}}
html,body{{width:{{W}}px;height:{{H}}px;overflow:hidden}}
body{{font-family:Poppins,sans-serif;color:{N};background:{C};position:relative}}
.ph{{background:#ececec center/cover no-repeat;border-radius:28px;overflow:hidden}}
.logo{{width:84px;height:84px;background:#fff url(../src/logo.png) center/cover;border-radius:10px}}
.brand{{display:flex;align-items:center;gap:18px;font-weight:700;font-size:34px;letter-spacing:-.01em}}
.pill{{display:inline-block;background:{A};color:{N};font-weight:700;border-radius:999px;padding:.35em 1em}}
.k{{font-weight:800;letter-spacing:-.035em;line-height:.95}}
.old{{text-decoration:line-through;opacity:.55;font-weight:500}}
.tag{{position:absolute;background:#fff;color:{N};font-weight:700;border-radius:999px;padding:10px 26px;font-size:30px}}
.dots{{position:absolute;display:flex;gap:12px}}.dots i{{width:16px;height:16px;border-radius:50%;background:currentColor;opacity:.3}}.dots i.on{{opacity:1}}
</style></head><body>{{BODY}}</body></html>"""


def ph(name, pos='center'):
    return f"background-image:url(../src/{name}.jpg);background-position:{pos}"


def page(fn, w, h, body):
    html = BASE.replace('{W}', str(w)).replace('{H}', str(h)).replace('{BODY}', body)
    open(os.path.join(HERE, 'html', fn + '.html'), 'w', encoding='utf8').write(html)
    return {'f': fn, 'w': w, 'h': h}


def brand(color=N, size=34):
    return f'<div class="brand" style="color:{color};font-size:{size}px"><div class="logo"></div>duck.ist</div>'


F = []

# 1 · Site banner, bilgisayar 2500×1000
F.append(page('01-banner-bilgisayar', 2500, 1000, f"""
<div style="position:absolute;inset:0 1450px 0 0;background:{G};color:{C};padding:110px 120px;display:flex;flex-direction:column;justify-content:space-between">
 {brand(C,40)}
 <div><div class="k" style="font-size:150px">Merhaba<br>Aralık</div>
 <div style="font-size:54px;font-weight:600;margin-top:44px;line-height:1.25">Canvie çantalarda<br><span style="color:{A}">%18–27 indirim</span></div></div>
 <div style="display:flex;align-items:center;gap:34px"><span class="pill" style="font-size:40px">Keşfet</span><span style="font-size:34px;opacity:.85">31 Aralık’a kadar</span></div>
</div>
<div style="position:absolute;inset:60px 60px 60px 1110px;display:grid;grid-template-columns:1.25fr 1fr;grid-template-rows:1fr 1fr;gap:40px">
 <div class="ph" style="grid-row:1/3;{ph('huge_midnight','50% 40%')}"></div>
 <div class="ph" style="{ph('pixie_rust','50% 60%')}"></div>
 <div class="ph" style="{ph('huge_sand','50% 45%')}"></div>
</div>"""))

# 2 · Site banner, telefon 1080×1512
F.append(page('02-banner-telefon', 1080, 1512, f"""
<div style="position:absolute;inset:0 0 auto 0;height:640px;background:{G};color:{C};padding:70px 72px">
 {brand(C,34)}
 <div class="k" style="font-size:118px;margin-top:54px">Merhaba Aralık</div>
 <div style="font-size:42px;font-weight:600;margin-top:26px">Canvie’de <span style="color:{A}">%18–27 indirim</span> · 31 Aralık’a kadar</div>
</div>
<div style="position:absolute;inset:690px 48px 48px 48px;display:grid;grid-template-columns:1fr 1fr;gap:28px">
 <div class="ph" style="{ph('huge_midnight','50% 45%')}"></div>
 <div class="ph" style="{ph('pixie_rust','50% 60%')}"></div>
</div>"""))

# 3 · g1 Reels kapağı: Canvie Huge 4 renk
tiles = ''.join(f'<div class="ph" style="position:relative;{ph("huge_"+c.lower(),"50% 45%")}"><span class="tag" style="left:24px;bottom:24px">{c}</span></div>' for c in ['Shadow', 'Midnight', 'Rust', 'Sand'])
F.append(page('03-g1-reels-kapak', 1080, 1920, f"""
<div style="padding:110px 72px 0">{brand()}
 <div class="k" style="font-size:112px;margin-top:60px">Hangisi senin<br><span style="color:{G}">İstanbul’un?</span></div>
 <div style="font-size:40px;margin-top:30px;font-weight:500">Canvie Huge · 4 renk</div></div>
<div style="position:absolute;inset:760px 60px 150px 60px;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;gap:28px">{tiles}</div>"""))

# 4 · g2 TikTok kapağı: Freebag
ft = ''.join(f'<div class="ph" style="{ph("free_"+k,"50% 50%")}"></div>' for k in ['kahve', 'yesil', 'lacivert', 'ekru'])
F.append(page('04-g2-tiktok-kapak', 1080, 1920, f"""
<div style="position:absolute;inset:0;background:{G}"></div>
<div style="position:absolute;inset:150px 60px 640px 60px;display:grid;grid-template-columns:1fr 1fr;gap:24px">{ft}</div>
<div style="position:absolute;left:72px;right:72px;bottom:190px;color:{C}">
 <div class="k" style="font-size:120px">Freebag’i<br>nasıl takıyorsun?</div>
 <div style="font-size:40px;margin-top:28px;font-weight:500;opacity:.9">Su itici bel çantası · duck.ist</div></div>"""))

# 5–8 · g3 Karusel: Merhaba Aralık fiyatları
F.append(page('05-g3-karusel-1', 1080, 1350, f"""
<div style="position:absolute;inset:0;background:{G};color:{C};padding:80px 80px">
 {brand(C)}
 <div class="k" style="font-size:150px;margin-top:150px">Merhaba<br>Aralık</div>
 <div style="font-size:56px;font-weight:600;margin-top:50px">Canvie çantalarda<br><span style="color:{A}">%18–27 indirim</span></div>
 <div style="position:absolute;left:80px;bottom:80px;font-size:36px;opacity:.9">31 Aralık’a kadar · kaydır →</div>
</div>"""))
for i, (n, im, pos, o, p) in enumerate([('Canvie Huge', 'huge_shadow', '50% 45%', '2.200', '1.799'),
                                         ('Canvie duck.ist', 'duckist_1', '50% 50%', '2.299', '1.799'),
                                         ('Canvie Pixie', 'pixie_rust', '50% 62%', '1.499', '1.099')]):
    dots = ''.join(f'<i class="{"on" if j == i + 1 else ""}"></i>' for j in range(4))
    F.append(page(f'0{6+i}-g3-karusel-{i+2}', 1080, 1350, f"""
<div class="ph" style="position:absolute;inset:48px 48px 330px 48px;{ph(im,pos)}"></div>
<div style="position:absolute;left:80px;right:80px;bottom:80px;display:flex;justify-content:space-between;align-items:flex-end">
 <div><div style="font-size:70px;font-weight:800;letter-spacing:-.03em">{n}</div><div style="font-size:34px;font-weight:500;opacity:.75">Mumlu kanvas</div></div>
 <div style="text-align:right"><div class="old" style="font-size:40px">₺{o}</div><div style="font-size:78px;font-weight:800;color:{G};line-height:1">₺{p}</div></div>
</div>
<div class="dots" style="color:{N};left:50%;transform:translateX(-50%);bottom:30px">{dots}</div>"""))

# 9–10 · g4 Hediye rehberi
F.append(page('09-g4-hediye-1', 1080, 1350, f"""
<div style="position:absolute;inset:0;background:{N};color:{C};padding:80px">
 {brand(C)}
 <div class="k" style="font-size:128px;margin-top:150px">Yılbaşı<br>hediye<br>rehberi</div>
 <div style="font-size:52px;font-weight:600;margin-top:46px;color:{A}">Bütçene göre seçtik 🎁</div>
 <div style="position:absolute;left:80px;bottom:80px;font-size:36px;opacity:.9">kaydet, sonra lazım olur · kaydır →</div>
</div>"""))
cells = ''.join(f"""<div style="display:flex;flex-direction:column;gap:14px"><div class="ph" style="flex:1;border-radius:22px;{ph(im,pos)}"></div>
 <div style="display:flex;justify-content:space-between;align-items:baseline"><b style="font-size:34px">{n}</b><b style="font-size:40px;color:{G}">₺{p}</b></div></div>"""
                for n, p, im, pos in [('Çanta askısı', '399', 'aski', '50% 60%'), ('Shopper Bag', '699', 'shopper', '50% 45%'),
                                      ('Canvie Pixie', '1.099', 'pixie_midnight', '50% 62%'), ('Canvie Huge', '1.799', 'huge_rust', '50% 45%')])
F.append(page('10-g4-hediye-2', 1080, 1350, f"""
<div style="position:absolute;inset:56px 56px 56px 56px;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;gap:36px 32px">{cells}</div>"""))

# 11 · g5 TikTok kapağı: Çantamda ne var
F.append(page('11-g5-tiktok-kapak', 1080, 1920, f"""
<div class="ph" style="position:absolute;inset:0;border-radius:0;{ph('pixie_ic','50% 50%')}"></div>
<div style="position:absolute;inset:auto 0 0 0;height:760px;background:linear-gradient(transparent,rgba(3,28,55,.88) 45%)"></div>
<div style="position:absolute;left:72px;right:72px;bottom:190px;color:#fff">
 <span class="pill" style="font-size:38px">Canvie Pixie</span>
 <div class="k" style="font-size:136px;margin-top:34px">Çantamda<br>ne var?</div></div>"""))

# 12 · g6 Hikâye: son sipariş günü (tarih boş, Ayşenur yazar)
F.append(page('12-g6-hikaye-son-siparis', 1080, 1920, f"""
<div style="position:absolute;inset:0;background:{G};color:{C};padding:130px 80px">
 {brand(C)}
 <div class="k" style="font-size:120px;margin-top:220px">Yılbaşına<br>yetişsin mi?</div>
 <div style="font-size:48px;font-weight:600;margin-top:60px">Son sipariş günü</div>
 <div style="margin-top:24px;display:inline-block;background:{C};color:{N};font-size:104px;font-weight:800;border-radius:28px;padding:20px 50px;letter-spacing:-.03em">__ Aralık</div>
 <div style="position:absolute;left:80px;right:80px;bottom:250px;font-size:42px;font-weight:500">Sonrası yeni yıla kalır · duck.ist</div>
</div>"""))

# 13 · g7 Gönderi: Merhaba Aralık bitiyor
F.append(page('13-g7-son-gunler', 1080, 1350, f"""
<div class="ph" style="position:absolute;inset:48px 48px 520px 48px;{ph('huge_shadow','50% 40%')}"></div>
<div style="position:absolute;left:80px;right:80px;bottom:90px">
 <span class="pill" style="font-size:34px">Son günler ⏳</span>
 <div class="k" style="font-size:104px;margin-top:26px">Merhaba Aralık<br><span style="color:{G}">bitiyor</span></div>
 <div style="font-size:38px;font-weight:500;margin-top:22px">Canvie’de %18–27 indirim 31 Aralık’ta bitiyor</div></div>"""))

# 14 · g8 Gönderi: yeni üyelere %10
F.append(page('14-g8-yeni-yil', 1080, 1350, f"""
<div style="position:absolute;inset:0;background:{N}"></div>
<div style="position:absolute;inset:48px 48px 560px 48px;display:grid;grid-template-columns:1fr 1fr 1fr;gap:20px">
 <div class="ph" style="{ph('pixie_army','50% 62%')}"></div><div class="ph" style="{ph('pixie_rust','50% 62%')}"></div><div class="ph" style="{ph('pixie_midnight','50% 62%')}"></div></div>
<div style="position:absolute;left:80px;right:80px;bottom:90px;color:{C}">
 <div class="k" style="font-size:108px">Yeni yıl,<br>yeni çanta ✨</div>
 <div style="font-size:44px;font-weight:600;margin-top:34px">duck.ist’e üye ol, <span style="color:{A}">ilk siparişinde %10</span></div></div>"""))

json.dump(F, open(os.path.join(HERE, 'html', 'liste.json'), 'w'), indent=1)
print(len(F), 'çerçeve')

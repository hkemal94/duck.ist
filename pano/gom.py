"""Site düzeltme rehberini, görselleri ve kılavuzu panoya sekme olarak gömer.
Kaynaklar: rehber/site-duzeltme.html, gorseller/index.html, kilavuz/index.html
Görseller panoya asset olarak yüklendi; eşleme pano/varliklar.json'da.
Çalıştır: python3 pano/gom.py  (pano/index.html içindeki <template id="docs"> yenilenir)"""
import json, os, re

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = json.load(open(os.path.join(R, 'pano', 'varliklar.json'), encoding='utf8'))


def rd(p):
    return open(os.path.join(R, p), encoding='utf8').read()


def scope_css(css, sc):
    css = re.sub(r'/\*.*?\*/', '', css, flags=re.S)
    out, i = [], 0
    while i < len(css):
        j = css.find('{', i)
        if j < 0:
            break
        sel = css[i:j].strip()
        if sel.startswith('@media'):
            depth, k = 1, j + 1
            while depth:
                depth += {'{': 1, '}': -1}.get(css[k], 0); k += 1
            out.append(sel + '{' + scope_css(css[j + 1:k - 1], sc) + '}')
            i = k; continue
        k = css.find('}', j)
        body = css[j + 1:k]
        i = k + 1
        if '[data-theme' in sel:
            continue
        parts = []
        for s in sel.split(','):
            s = s.strip()
            parts.append(sc if s in (':root', 'html', 'body') else sc + ' ' + s)
        out.append(','.join(parts) + '{' + body + '}')
    return ''.join(out)


def body_of(html):
    b = html.split('<body>', 1)[1].rsplit('</body>', 1)[0]
    return re.sub(r'<script.*?</script>', '', b, flags=re.S)


def ids(html, p):
    html = re.sub(r'\bid="([^"]+)"', lambda m: f'id="{p}{m.group(1)}"', html)
    html = re.sub(r'data-c="([^"]+)"', lambda m: f'data-c="{p}{m.group(1)}"', html)
    html = re.sub(r'href="#([^"]+)"', lambda m: f'href="#{p}{m.group(1)}" data-jump="{p}{m.group(1)}"', html)
    return html


EXTRA = """
.doc .pad{padding-inline:0}.doc .wrap{max-width:none}
.doc .top{border-radius:14px;padding:22px 20px 20px;margin:-2px 0 8px}
.doc nav.scroll{position:static!important}
.doc section{scroll-margin-top:90px}
"""


def build(src, sc, prefix, imgmap):
    h = rd(src)
    css = re.search(r'<style>(.*?)</style>', h, re.S).group(1)
    b = body_of(h)
    for k, v in imgmap.items():
        b = b.replace(k, v)
    b = ids(b, prefix)
    return f'<style>{scope_css(css, "." + sc)}{EXTRA.replace(".doc", "." + sc)}</style>{b}'


# Kılavuz: "Panoyu aç" düğmesi panonun içinde gereksiz
k_map = {f'img/{n[2:]}': u for n, u in A.items() if n.startswith('k-')}
kil = build('kilavuz/index.html', 'doc-k', 'k-', {k.replace('.jpg', '') + '.jpg': v for k, v in k_map.items()})
kil = re.sub(r'<a class="go"[^>]*>Panoyu aç</a>', '', kil)

reh = build('rehber/site-duzeltme.html', 'doc-r', 'r-', {})
reh = re.sub(r'Pano: <a [^>]*>duck\.ist panosu</a>', '', reh)

g_map = {}
for n, u in A.items():
    if n.startswith('g-'):
        g_map[f'jpg/{n[2:]}'] = u
        g_map[f'data-f="{n[2:]}"'] = f'data-f="{n[2:]}" data-u="{u}"'
gor = build('gorseller/index.html', 'doc-g', 'g-', g_map)
gor = gor.replace('Değişiklik istersen panodaki Notlar’a yaz.', 'Değişiklik istersen Genel sekmesindeki Notlar’a yaz.')

# Banner yapıcı kodu (pano/banner.js) #app içine
BJS = rd('pano/banner.js').strip()
assert BJS.startswith('/*BANNER*/') and BJS.endswith('/*BANNER-SON*/')

tpl = f'<template id="docs"><div id="d-r">{reh}</div><div id="d-g">{gor}</div><div id="d-k">{kil}</div></template>'
assert '</script' not in tpl.lower()

p = os.path.join(R, 'pano', 'index.html')
s = open(p, encoding='utf8').read()
if '<template id="docs">' in s:
    s = re.sub(r'<template id="docs">.*?</template>', lambda m: tpl, s, count=1, flags=re.S)
else:
    s = s.replace('<script id="app">', tpl + '\n<script id="app">', 1)
if '/*BANNER*/' in s:
    s = re.sub(r'/\*BANNER\*/.*?/\*BANNER-SON\*/', lambda m: BJS, s, count=1, flags=re.S)
else:
    i = s.index('\n', s.index('const DOC=id=>'))
    s = s[:i + 1] + BJS + '\n' + s[i + 1:]
assert s.count('/*BANNER*/') == 1
open(p, 'w', encoding='utf8').write(s)
print('gömüldü', len(tpl) // 1024, 'KB')

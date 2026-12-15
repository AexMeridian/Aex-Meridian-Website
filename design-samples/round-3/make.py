# Builds ten quiet colour variants of the real homepage from round-2/1.html.
import re, pathlib
here = pathlib.Path(__file__).parent
base = (here.parent / 'round-2/1.html').read_text(encoding='utf-8')
base = re.sub(r'<link rel="stylesheet" href="theme-1.css">', '', base)

def rgb(h): return ', '.join(str(int(h[i:i+2], 16)) for i in (1, 3, 5))

# name, page, surface, panel, accent, secondary, text, hero video filter (hue, saturation)
MOVING = [
  ('Midnight Navy', '#070b14', '#0d1423', '#17213a', '#c9a876', '#8b98b0', '#f1f3f8', ('0deg', '1')),
  ('Slate and Ice', '#0b1016', '#121a23', '#1c2733', '#a3c4ea', '#8c9cb0', '#eef3f9', ('0deg', '.8')),
  ('Charcoal Sage', '#0c0f0d', '#141916', '#1e2621', '#adc4a8', '#8f9a91', '#f0f3ee', ('-55deg', '.45')),
  ('Espresso Sand', '#110e0b', '#1a1612', '#28211a', '#d9bc8e', '#9c9185', '#f5f0e9', ('175deg', '.5')),
  ('Soft Graphite', '#16181d', '#1e2128', '#2a2e37', '#c9d6e8', '#959cab', '#f3f5f8', ('0deg', '.55')),
]
STILL = [
  ('Ink Navy', '#081021', '#0e1830', '#182546', '#cdae7c', '#8b99b6', '#f1f3f9', 'image'),
  ('Plum Dusk', '#100d16', '#191422', '#261f33', '#c5b4de', '#988fa8', '#f3f0f8', 'glow'),
  ('Deep Forest', '#08120f', '#0e1c17', '#172a22', '#d3b782', '#8a9c93', '#eef4f0', 'solid'),
  ('Oxford Gold', '#0d1a2a', '#132337', '#1d3049', '#e1c78f', '#93a2b8', '#f2f4f8', 'line'),
  ('Silver', '#080808', '#111112', '#1d1e20', '#d5dbe4', '#94979d', '#f4f4f5', 'mono'),
]

def css(bg, surface, panel, accent, second, text):
    return f'''
html:root {{
  --color-navy: {bg}; --color-navy-rgb: {rgb(bg)}; --color-navy-surface: {surface};
  --color-amber: {accent}; --color-amber-rgb: {rgb(accent)};
  --color-steel: {second}; --color-steel-rgb: {rgb(second)}; --color-teal: {panel}; --color-teal-rgb: {rgb(panel)};
  --color-ivory: {text}; --color-ivory-rgb: {rgb(text)};
  --color-muted: rgba({rgb(text)}, .72); --color-caption: {second};
  --sky-top: {bg} !important; --sky-horizon: {bg} !important;
}}
canvas {{ opacity: 0 !important; }}
html body .eyebrow {{ color: {accent} !important; }}
html body .btn-primary {{ background: {accent}; border-color: {accent}; color: {bg}; }}
html body .brushed-panel {{ background: linear-gradient(165deg, {panel}, {surface}); }}
html body .final-cta {{ background: radial-gradient(ellipse 60% 80% at 85% 0%, rgba({rgb(accent)}, .10), transparent 60%), linear-gradient(135deg, {panel}, {bg}); }}
html body .site-header.is-scrolled, html body header.scrolled {{ background: rgba({rgb(bg)}, .82); }}
html body .hero-scrim {{ background: linear-gradient(rgba({rgb(bg)},.55), rgba({rgb(bg)},.18) 22%, rgba({rgb(bg)},.3) 55%, rgba({rgb(bg)},.82) 88%, {bg}); }}
html body .content-cta a {{ background: {accent} !important; border-color: {accent} !important; color: {bg} !important; }}
html body footer {{ background-color: {surface}; }}
'''

def write(n, style, page):
    page = page.replace('</head>', f'<style>{style}</style></head>')
    (here / f'{n}.html').write_text(page, encoding='utf-8')

for n, (name, *c, (hue, sat)) in enumerate(MOVING, 1):
    write(n, css(*c) + f'html body .hero {{ --wave-hue: {hue}; --wave-saturate: {sat}; }}', base)

for n, (name, *c, kind) in enumerate(STILL, 6):
    bg, surface, panel, accent = c[:4]
    # no video elements and no click hint: nothing in the hero moves
    page = re.sub(r'<video[^>]*id="hero-loop-[ab]"[^>]*>\s*</video>', '', base)
    page = re.sub(r'(<div class="hero-video-container"[^>]*>)', r'\1<div class="still"></div>', page)
    style = css(*c) + '''
html body .hero-hint { display: none !important; }
html body .hero { cursor: auto; }
html body .hero-video-container { background: var(--color-navy); }
.still { position: absolute; inset: 0; }
'''
    if kind in ('image', 'mono'):
        style += '.still { background: url(horizon.jpg) center / cover; %s }' % ('filter: grayscale(1) brightness(.9);' if kind == 'mono' else '')
    else:
        style += 'html body .hero { align-items: center !important; min-height: 86vh !important; } html body .hero-content { padding: 140px 24px 80px; }'
        style += 'html body .hero-scrim { display: none !important; }'
    if kind == 'glow':
        style += f'.still {{ background: radial-gradient(ellipse 70% 55% at 50% 108%, rgba({rgb(accent)},.28), transparent 70%); }}'
    if kind == 'solid':
        style += f'.still {{ background: linear-gradient({c[0]}, {surface}); }}'
    if kind == 'line':
        style += f'.still::after {{ content: ""; position: absolute; left: 0; right: 0; bottom: 0; height: 1px; background: linear-gradient(90deg, transparent, {accent}, transparent); box-shadow: 0 0 40px 6px rgba({rgb(accent)},.22); }}'
    write(n, style, page)

names = ['Current site'] + [x[0] for x in MOVING + STILL]
def button(i): 
    src = '0.html' if i == 0 else f'{i}.html'
    label = names[i] if i == 0 else f'{i}. {names[i]}'
    return f'<button data-src="{src}" aria-pressed="{str(i == 0).lower()}">{label}</button>'
(here / '0.html').write_text(base, encoding='utf-8')
(here / 'index.html').write_text(f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Colour options</title><style>
*{{box-sizing:border-box;margin:0}} body{{font:14px system-ui,sans-serif;background:#222429;color:#fff;height:100vh;display:flex;flex-direction:column}}
nav{{display:flex;flex-wrap:wrap;gap:6px;align-items:center;padding:6px 10px}} b{{width:140px;font-weight:500;opacity:.7}}
button{{font:inherit;background:none;color:#fff;border:1px solid #555;border-radius:6px;padding:6px 12px;cursor:pointer}}
button[aria-pressed=true]{{background:#fff;color:#000}} iframe{{flex:1;border:0;width:100%}}</style></head><body>
<nav><b>Compare with</b>{button(0)}</nav>
<nav><b>Hero animation</b>{''.join(map(button, range(1, 6)))}</nav>
<nav><b>Still hero</b>{''.join(map(button, range(6, 11)))}</nav>
<iframe id="v" src="0.html" title="Selected option"></iframe>
<script>const all=document.querySelectorAll('button');all.forEach(b=>b.onclick=()=>{{all.forEach(o=>o.setAttribute('aria-pressed',o===b));document.getElementById('v').src=b.dataset.src}})</script>
</body></html>''', encoding='utf-8')

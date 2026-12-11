"""Builds PEGAR-the-faces-ubud-venta.html (paste-ready Ubud 49% page) from the built the-faces-ubud-sale.html
and adds the WhatsApp/Telegram runtime with the Ubud 49% messages. Run after build_pages.py."""
import os, sys
d = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, d)
import wa_fix
root = os.path.dirname(d)
h = open(os.path.join(root, 'the-faces-ubud-sale.html'), encoding='utf-8').read()
h, rep = wa_fix.fix_html(h, 'ubud49', add_runtime=False)
r = wa_fix.runtime_b64('ubud49')
assert '&' not in r and 'id="tf-wa-fix"' not in h
h = h.rstrip('\n') + '\n' + r + '\n'
import base64
g = open(os.path.join(d, 'wa_gate.js'), encoding='utf-8').read()   # qualification window before WhatsApp / Telegram
g64 = base64.b64encode(g.encode('utf-8')).decode()
h = h + ('<script data-cfasync="false" id="tf-wa-gate">(function(){var s=document.createElement(\'script\');'
         's.text=decodeURIComponent(escape(atob(\'' + g64 + '\')));(document.body||document.documentElement).appendChild(s)})();</script>\n')
for bad in ['6282323223433', '6285190228802', '823 2322 3433', '851 9022 8802', 'Spa%20partnership', '&&']:
    assert bad not in h, bad
open(os.path.join(root, 'PEGAR-the-faces-ubud-venta.html'), 'w', encoding='utf-8').write(h)
print('PEGAR-the-faces-ubud-venta.html', len(h.encode()), rep)

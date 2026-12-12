# -*- coding: utf-8 -*-
"""Turn i18n/src/<lang>.txt (lines "N|translation", N = index in strings.json) into i18n/<lang>.json keyed by the English text.
   python3 i18n/apply.py ru   (or: all)"""
import json, os, sys
D = os.path.dirname(os.path.abspath(__file__))
src = json.load(open(os.path.join(D, 'strings.json'), encoding='utf-8'))
langs = [l[:-4] for l in os.listdir(os.path.join(D, 'src')) if l.endswith('.txt')] if sys.argv[1:] == ['all'] else sys.argv[1:]
for lang in langs:
    out_p = os.path.join(D, '%s.json' % lang)
    tr = json.load(open(out_p, encoding='utf-8')) if os.path.exists(out_p) else {}
    n = 0
    for line in open(os.path.join(D, 'src', '%s.txt' % lang), encoding='utf-8'):
        line = line.rstrip('\n')
        if not line.strip() or '|' not in line:
            continue
        i, t = line.split('|', 1)
        tr[src[int(i)]] = t.strip()
        n += 1
    json.dump(tr, open(out_p, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    miss = [s for s in src if s not in tr]
    print(lang, n, 'lines,', len(miss), 'missing', miss[:5])

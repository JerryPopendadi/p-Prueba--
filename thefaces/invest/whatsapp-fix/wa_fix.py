"""THE FACES · WhatsApp fix for investor / partnership pages.

fix_html(html, project, strip_static_text=False) -> (new_html, report)
  1. Replaces the old investor number (+62 823 2322 3433) and the interim one (+62 851 9022 8802)
     with +62 821 4708 7927, in visible text, hrefs, JS configs, JSON-LD and base64-encoded scripts.
  2. Appends (once) a small runtime script that gives every WhatsApp link to +62 821 4708 7927 a
     prefilled message for the page's project, in the language the visitor has selected.
     It never touches the spa-booking numbers, never fires analytics events and leaves links that a
     form builds (they carry the form details) with their own text.
"""
import base64, json, os, re

NEW = '6282147087927'
NEW_TXT = '+62 821 4708 7927'
OLD_DIGITS = ['6282323223433', '6285190228802']
OLD_TXT = re.compile(r'\+?\s?62[\s\-.]?823[\s\-.]?2322[\s\-.]?3433|\+?\s?62[\s\-.]?851[\s\-.]?9022[\s\-.]?8802|\b0823[\s\-.]?2322[\s\-.]?3433\b')
BOOKING = ['6282266999965', '6281337709190']
MSG = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'messages.json'), encoding='utf-8'))

PROJECT_BY_SLUG = {
    'own-49-of-operating-spa-in-ubud-bali': 'ubud49',
    'invest-in-an-operating-spa-in-ubud-bali': 'ubud',
    'the-faces-invest-waterfall-bali': 'waterfall',
    'partnership-offer-sanur-bali-2026': 'sanur',
    'invest-in-a-spa-in-sanur-bali-the-faces-450k-50-50': 'sanur',
    'invest-in-a-spa-in-bali-3-projects-the-faces-invest': 'invest',
    'global-wellness-investment': 'invest',
    'premium-wellness-investment-opportunities': 'invest',
    'wellness-investment-opportunities-the-faces': 'invest',
    'own-a-premium-spa': 'invest',
    'from-bali-to-the-world': 'invest',
    'book-an-investor-meeting': 'meeting',
    'hotel-spa-management-wellness-development-the-faces': 'hotels',
    'spa-partnership-bali': 'partners',
    'partner-trip-bali-3-days': 'visit',
    'anna-and-evgenii-dubinini-founders': 'founders',
}

RUNTIME = r'''<script data-cfasync="false" id="tf-wa-fix">(function(){if(window.__tfWaFix)return;window.__tfWaFix=1;
var N="__NEW__",P="__PROJECT__",M=__MSG__,BOOK=__BOOK__,OLD=/(?:62|0)?8(?:2323223433|5190228802)/g;
var KEYS=["tfh_lang","tff_lang","tfi-lang","wt_lang","tfl_lang","tfw-lang","tf_lang","tf_hotels_lang","tf1_lang"],H0=document.documentElement.lang||"";
function cd(v){v=String(v||"").toLowerCase().split(/[-_]/)[0];if(v==="in")v="id";if(v==="be")v="ru";return M[v]?v:""}
function lg(){var i,v,e,best=null,bl=0,h=document.documentElement.lang||"";if(h!==H0&&(v=cd(h)))return v;
var s=document.querySelectorAll("select");for(i=0;i<s.length;i++){e=s[i];if(e.id==="tff-lang")continue;if(/lang|lng/i.test((e.id||"")+" "+(e.className||"")+" "+(e.name||"")+" "+(e.getAttribute("aria-label")||""))&&(v=cd(e.value)))return v}
e=document.querySelector(".tf-active[data-l],.tf-active[data-lang],[data-lang][aria-pressed=true],[data-l][aria-pressed=true],[data-lang][aria-selected=true],[data-lang].active,[data-l].active,[data-lang].on,[data-l].on,[data-lang].is-active,[data-lang][aria-current]");
if(e&&(v=cd(e.getAttribute("data-lang")||e.getAttribute("data-l"))))return v;
var r=document.querySelectorAll("body [lang],body [data-lang]");for(i=0;i<r.length;i++){e=r[i];if(/^(A|BUTTON|OPTION|LI|SPAN|INPUT|LABEL|IMG|P|H\d)$/.test(e.tagName)||e.closest("[role=dialog],[aria-modal]")||/^(tff|tfc)/.test(e.id||"")||e.querySelector("#tff-lang"))continue;v=cd(e.getAttribute("data-lang")||e.getAttribute("lang"));if(v&&e.getElementsByTagName("*").length>bl){bl=e.getElementsByTagName("*").length;best=v}}if(best)return best;
for(i=0;i<KEYS.length;i++){try{if(v=cd(localStorage.getItem(KEYS[i])))return v}catch(x){}}return "en"}
function num(h){var m=String(h).match(/(?:wa\.me\/|phone=)(\d+)/);return m?m[1]:""}
function isWa(h){return /(^|\/\/)(wa\.me|api\.whatsapp\.com|web\.whatsapp\.com)\//.test(h)||/^whatsapp:/.test(h)}
function url(t){return "https://wa.me/"+N+"?text="+encodeURIComponent(t)}
function fixNum(h){return String(h).replace(OLD,N)}
function own(a){return !(a.closest&&a.closest("form"))&&!/send|submit/i.test(a.id||"")}
function apply(){var t=M[lg()]||M.en,a=document.querySelectorAll("a[href]"),i,h,n;for(i=0;i<a.length;i++){h=a[i].getAttribute("href")||"";if(!isWa(h))continue;n=num(h);
if(BOOK.indexOf(n)>-1)continue;if(n&&n!==N)h=fixNum(h);if(own(a[i])&&(!n||n===N||num(h)===N)){a[i].setAttribute("href",url(t));a[i].setAttribute("data-tf-wa",P)}else if(h!==a[i].getAttribute("href"))a[i].setAttribute("href",h)}}
function txt(){var w=document.createTreeWalker(document.body,4,null,false),n,r=/\+?\s?62[\s\-.]?8(?:23[\s\-.]?2322[\s\-.]?3433|51[\s\-.]?9022[\s\-.]?8802)/g;while(n=w.nextNode()){if(r.test(n.nodeValue)){n.nodeValue=n.nodeValue.replace(r,"+62 821 4708 7927")}r.lastIndex=0}}
var wo=window.open;window.open=function(u){try{if(u&&isWa(String(u))){var s=fixNum(u);if(!/[?&]text=/.test(s))s=url(M[lg()]||M.en);arguments[0]=s}}catch(x){}return wo.apply(window,arguments)};
document.addEventListener("click",function(e){var a=e.target&&e.target.closest?e.target.closest("a[href]"):null;if(!a)return;var h=a.getAttribute("href")||"";if(!isWa(h))return;var n=num(h);if(BOOK.indexOf(n)>-1)return;
if(a.getAttribute("data-tf-wa")&&own(a))a.setAttribute("href",url(M[lg()]||M.en));else if(n&&n!==N)a.setAttribute("href",fixNum(h))},true);
var q=0;function later(){clearTimeout(q);q=setTimeout(function(){apply();txt()},60)}
function go(){apply();txt();try{new MutationObserver(later).observe(document.documentElement,{subtree:true,attributes:true,attributeFilter:["lang","data-lang"]})}catch(x){}
document.addEventListener("change",later,true);document.addEventListener("click",function(e){if(e.target&&e.target.closest&&e.target.closest("[data-lang],[data-l],.lang,[class*=lang]"))later()},true);setTimeout(apply,1500)}
if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",go);else go()})();</script>'''


def runtime(project):
    return (RUNTIME.replace('__NEW__', NEW).replace('__PROJECT__', project)
            .replace('__MSG__', json.dumps(MSG[project], ensure_ascii=False)).replace('__BOOK__', json.dumps(BOOKING)))


def _replace_numbers(s, rep):
    for d in OLD_DIGITS:
        n = s.count(d)
        if n:
            rep[d] = rep.get(d, 0) + n; s = s.replace(d, NEW)
    s, n = OLD_TXT.subn(NEW_TXT, s)
    if n: rep['visible'] = rep.get('visible', 0) + n
    # the other written form used on some pages: +62 821 47087927 -> keep consistent
    s = s.replace('+62 821 47087927', NEW_TXT)
    return s


def fix_html(h, project=None, add_runtime=True):
    rep = {}
    # base64-encoded scripts (atob("...") / var s="..." / data: URIs of text)
    def b64(m):
        raw = m.group(2)
        try:
            txt = base64.b64decode(raw).decode('utf-8')
        except Exception:
            return m.group(0)
        new = _replace_numbers(txt, rep)
        if new == txt: return m.group(0)
        rep['b64'] = rep.get('b64', 0) + 1
        return m.group(1) + base64.b64encode(new.encode('utf-8')).decode('ascii')
    h = re.sub(r'(atob\(\s*["\']|var s\s*=\s*["\']|base64,)([A-Za-z0-9+/=]{120,})', b64, h)
    h = _replace_numbers(h, rep)
    if add_runtime and project and 'id="tf-wa-fix"' not in h:
        h = h + '\n' + runtime(project); rep['runtime'] = project
    return h, rep


if __name__ == '__main__':
    import sys
    src, project = sys.argv[1], sys.argv[2]
    out = sys.argv[3] if len(sys.argv) > 3 else src
    h, rep = fix_html(open(src, encoding='utf-8').read(), project)
    open(out, 'w', encoding='utf-8').write(h)
    print(out, rep)

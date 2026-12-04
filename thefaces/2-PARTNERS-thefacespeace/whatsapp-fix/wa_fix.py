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
var TG="thefaces2025";function from(){var q={},x=location.search.slice(1).split("&"),i,k;for(i=0;i<x.length;i++){k=x[i].split("=");if(k[0])q[k[0]]=decodeURIComponent((k[1]||"").replace(/\+/g," "))}var w=location.host+location.pathname,c=[q.utm_source,q.utm_medium,q.utm_campaign].filter(Boolean).join(" / ");if(c)w+=" · "+c;else if(q.gclid)w+=" · google ads";else if(q.fbclid)w+=" · meta";else{try{var r=document.referrer&&new URL(document.referrer).host;if(r&&r!==location.host)w+=" · "+r}catch(e){}}return w}function msg(){return (M[lg()]||M.en)+"\n— "+from()}function url(t){return "https://wa.me/"+N+"?text="+encodeURIComponent(t)}function tgu(t){return "https://t.me/"+TG+"?text="+encodeURIComponent(t)}function fixed(e){for(;e&&e!==document.body;e=e.parentElement){var p=getComputedStyle(e).position;if(p==="fixed"||p==="sticky")return true}return false}function tg(){var a,i,o,c,t,old=document.querySelectorAll("a[data-tf-tg]");for(i=0;i<old.length;i++)old[i].parentNode.removeChild(old[i]);a=document.querySelectorAll("a[data-tf-tgd]");for(i=0;i<a.length;i++)a[i].removeAttribute("data-tf-tgd");a=document.querySelectorAll("a[data-tf-wa]");for(i=0;i<a.length;i++){o=a[i];if(o.getAttribute("data-tf-tgd")||!own(o)||!/whatsapp/i.test(o.textContent||"")||fixed(o)||(o.parentNode&&o.parentNode.querySelector("a[href*='t.me/']:not([data-tf-tg])")))continue;o.setAttribute("data-tf-tgd","1");c=o.cloneNode(true);[].slice.call(c.attributes).forEach(function(at){if(/^(id|data-|onclick|aria-describedby)/.test(at.name))c.removeAttribute(at.name)});[].slice.call(c.querySelectorAll("svg,img,i,[data-t],[data-i],[data-k]")).forEach(function(n){if(/^(svg|img|i)$/i.test(n.tagName))n.remove();else{[].slice.call(n.attributes).forEach(function(at){if(/^data-/.test(at.name))n.removeAttribute(at.name)})}});t=c.textContent||"";var w=document.createTreeWalker(c,4,null,false),n,first=1;while(n=w.nextNode()){if(/\+?\s?62[\s\d\-.]{8,}/.test(n.nodeValue))n.nodeValue=n.nodeValue.replace(/\+?\s?62[\s\d\-.]{8,}\d/,"@"+TG);n.nodeValue=n.nodeValue.replace(/whatsapp/ig,"Telegram")}c.setAttribute("data-tf-tg","1");c.setAttribute("target","_blank");c.setAttribute("rel","noopener");c.setAttribute("href",tgu(msg()));if(!/telegram/i.test(c.textContent))c.textContent="Telegram";o.parentNode.insertBefore(c,o.nextSibling)}var g=document.querySelectorAll("a[data-tf-tg],a[href*='t.me/"+TG+"']");for(i=0;i<g.length;i++)g[i].setAttribute("href",tgu(msg()))}
function fixNum(h){return String(h).replace(OLD,N)}
function fixTel(h){var d=String(h).replace(/^tel:/i,"").replace(/\D/g,"");if(d.indexOf("00")===0)d=d.slice(2);return d&&d.replace(OLD,N)!==d?"tel:+"+N:h}
function own(a){return !(a.closest&&a.closest("form"))&&!/send|submit/i.test(a.id||"")}
function apply(){var t=msg(),a=document.querySelectorAll("a[href]"),i,h,n;for(i=0;i<a.length;i++){h=a[i].getAttribute("href")||"";if(/^tel:/i.test(h)){n=fixTel(h);if(n!==h)a[i].setAttribute("href",n);continue}if(!isWa(h))continue;n=num(h);
if(BOOK.indexOf(n)>-1)continue;if(n&&n!==N)h=fixNum(h);if(own(a[i])&&(!n||n===N||num(h)===N)){a[i].setAttribute("href",url(t));a[i].setAttribute("data-tf-wa",P||"x")}else if(h!==a[i].getAttribute("href"))a[i].setAttribute("href",h)}}
function txt(){var w=document.createTreeWalker(document.body,4,null,false),n,r=/\+?\s?62[\s\-.]?8(?:23[\s\-.]?2322[\s\-.]?3433|51[\s\-.]?9022[\s\-.]?8802)/g;while(n=w.nextNode()){if(r.test(n.nodeValue)){n.nodeValue=n.nodeValue.replace(r,"+62 821 4708 7927")}r.lastIndex=0}}
var wo=window.open;window.open=function(u){try{if(u&&isWa(String(u))){var s=fixNum(u);if(!/[?&]text=/.test(s))s=url(msg());arguments[0]=s}}catch(x){}return wo.apply(window,arguments)};
document.addEventListener("click",function(e){var a=e.target&&e.target.closest?e.target.closest("a[href]"):null;if(!a)return;if(a.getAttribute("data-tf-tg")||(P&&(a.getAttribute("href")||"").indexOf("t.me/"+TG)>-1)){a.setAttribute("href",tgu(msg()));return}var h=a.getAttribute("href")||"";if(/^tel:/i.test(h)){var f=fixTel(h);if(f!==h)a.setAttribute("href",f);return}if(!isWa(h))return;var n=num(h);if(BOOK.indexOf(n)>-1)return;
if(a.getAttribute("data-tf-tg")){a.setAttribute("href",tgu(msg()));return}if(a.getAttribute("data-tf-wa")&&own(a))a.setAttribute("href",url(msg()));else if(n&&n!==N)a.setAttribute("href",fixNum(h))},true);
var q=0;function later(){clearTimeout(q);q=setTimeout(function(){apply();tg();txt()},60)}
function go(){apply();tg();txt();try{new MutationObserver(later).observe(document.documentElement,{subtree:true,attributes:true,attributeFilter:["lang","data-lang"]})}catch(x){}
document.addEventListener("change",later,true);document.addEventListener("click",function(e){if(e.target&&e.target.closest&&e.target.closest("[data-lang],[data-l],.lang,[class*=lang]"))later()},true);setTimeout(function(){apply();tg()},1500)}
if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",go);else go()})();</script>'''


def runtime(project):
    return (RUNTIME.replace('__NEW__', NEW).replace('__PROJECT__', project)
            .replace('__MSG__', json.dumps(MSG[project], ensure_ascii=False)).replace('__BOOK__', json.dumps(BOOKING)))


def runtime_b64(project):
    """Same runtime, shipped base64-encoded (like build_pages.py) so a WordPress/Elementor HTML widget
    cannot turn '&&' into '&#038;&#038;'."""
    r = runtime(project)
    body = r[r.index('>') + 1:r.rindex('</script>')]
    enc = base64.b64encode(body.encode('utf-8')).decode()
    return ('<script data-cfasync="false" id="tf-wa-fix">(function(){var s=document.createElement(\'script\');'
            's.text=decodeURIComponent(escape(atob(\'' + enc + '\')));var c=document.currentScript;'
            'if(c){if(c.parentNode){c.parentNode.insertBefore(s,c);return}}(document.body||document.documentElement).appendChild(s)})();</script>')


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


def _rep1(s, a, b):
    assert s.count(a) >= 1, a[:70]
    return s.replace(a, b)


def sitewide_snippet():
    """One footer snippet for WPCode (HTML snippet, site-wide footer): runtime version of the fix,
    picks the project from the URL slug. Use it when the page sources cannot be edited one by one."""
    msgs = {k: v for k, v in MSG.items()}
    js = (RUNTIME.replace('var N="__NEW__",P="__PROJECT__",M=__MSG__,',
                          'var N="__NEW__",ALL=__ALL__,MAP=__MAP__,SL=(location.pathname.replace(/\\/+$/,"").split("/").pop()||""),P=MAP[SL]||"",M=ALL[P]||ALL.invest,')
          .replace('__NEW__', NEW).replace('__ALL__', json.dumps(msgs, ensure_ascii=False))
          .replace('__MAP__', json.dumps(PROJECT_BY_SLUG)).replace('__BOOK__', json.dumps(BOOKING)))
    # outside the investor pages only the number is fixed: the links keep their own text
    js = _rep1(js, 'if(own(a[i])&&(!n||n===N||num(h)===N)){', 'if(P&&own(a[i])&&(!n||n===N||num(h)===N)){')
    js = _rep1(js, 'if(a.getAttribute("data-tf-wa")&&own(a))', 'if(P&&a.getAttribute("data-tf-wa")&&own(a))')
    js = _rep1(js, 'if(!/[?&]text=/.test(s))s=url(', 'if(P&&!/[?&]text=/.test(s))s=url(')
    js = _rep1(js, 'function tg(){var a,', 'function tg(){if(!P)return;var a,')
    js = _rep1(js, 'id="tf-wa-fix"', 'id="tf-wa-fix-sitewide"')
    # site-wide: only the old investor number is replaced (+62 851 9022 8802 stays on the privacy policy)
    js = _rep1(js, 'OLD=/(?:62|0)?8(?:2323223433|5190228802)/g', 'OLD=/(?:62|0)?82323223433/g')
    js = _rep1(js, 'r=/\\+?\\s?62[\\s\\-.]?8(?:23[\\s\\-.]?2322[\\s\\-.]?3433|51[\\s\\-.]?9022[\\s\\-.]?8802)/g', 'r=/\\+?\\s?62[\\s\\-.]?823[\\s\\-.]?2322[\\s\\-.]?3433/g')
    return js

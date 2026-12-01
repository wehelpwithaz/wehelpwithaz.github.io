#!/usr/bin/env python3
"""Génère le site Kiboo en 6 langues.
FR = racine /walletz/ (URLs déjà déclarées dans Play et Google Cloud : à ne pas changer).
Autres langues = /walletz/<lang>/.   Usage : python tools/site/build.py   (depuis la racine du dépôt)"""
import importlib, os, sys, html
sys.path.insert(0, os.path.dirname(__file__))
BASE = "https://wehelpwithaz.github.io/walletz/"
LANGS = ["fr", "en", "de", "es", "pt", "ar"]
NAMES = {"fr": "Français", "en": "English", "de": "Deutsch", "es": "Español", "pt": "Português", "ar": "العربية"}
PAGES = ["index", "support", "privacy", "terms"]
EMAIL = "learntique@gmail.com"
PLAY = "https://play.google.com/store/apps/details?id=com.wehelpwithaz.walletz&hl={}"
OUT = os.path.join(os.path.dirname(__file__), "..", "..", "walletz")

ICONS = {
 "cycle": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12a9 9 0 1 1-3-6.7"/><path d="M21 4v5h-5"/></svg>',
 "mic": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3"/></svg>',
 "bank": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 10l9-6 9 6M5 10v8M9 10v8M15 10v8M19 10v8M3 21h18"/></svg>',
 "cal": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="5" width="18" height="16" rx="3"/><path d="M8 3v4M16 3v4M3 11h18"/></svg>',
 "target": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="4"/></svg>',
 "cloud": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M7 18a4.5 4.5 0 0 1-.5-9A6 6 0 0 1 18 9.5 4 4 0 0 1 17.5 18z"/><path d="M12 11v5M9.5 13.5 12 11l2.5 2.5"/></svg>',
 "chart": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/></svg>',
 "lock": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="4" y="10" width="16" height="11" rx="3"/><path d="M8 10V7a4 4 0 0 1 8 0v3"/></svg>',
 "globe": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/></svg>',
}
FEATURE_ICONS = [("cycle", ""), ("mic", "c"), ("bank", ""), ("cal", "c"), ("target", "g"), ("cloud", "")]

def e(s): return html.escape(s, quote=True)

def prefix(lang): return "../" if lang == "fr" else "../../"
def page_url(lang, page):
    d = "" if lang == "fr" else lang + "/"
    return BASE + d + ("" if page == "index" else page + ".html")

def link(lang, page): return "./" if page == "index" else page + ".html"

def tokens(s, lang):
    for p in PAGES: s = s.replace("{" + p + "}", link(lang, p))
    return s.replace("{email}", '<a href="mailto:%s">%s</a>' % (EMAIL, EMAIL)).replace("{play}", PLAY.format(lang))

def head(T, lang, page, title, desc):
    alts = "".join('<link rel="alternate" hreflang="%s" href="%s">' % (l, page_url(l, page)) for l in LANGS)
    alts += '<link rel="alternate" hreflang="x-default" href="%s">' % page_url("fr", page)
    css = ("../" if lang == "fr" else "../") + "walletz.css"
    css = "walletz.css" if lang == "fr" else "../walletz.css"
    dirn = "rtl" if lang == "ar" else "ltr"
    redirect = ""
    if lang == "fr":
        redirect = ("<script>(function(){try{var s=localStorage.getItem('wz-lang');var m={en:1,de:1,es:1,pt:1,ar:1};"
                    "if(s){if(s!=='fr'&&m[s])location.replace('%s'+s+'/%s');return}"
                    "var l=(navigator.language||'fr').slice(0,2).toLowerCase();"
                    "if(m[l])location.replace('%s'+l+'/%s')}catch(e){}})();</script>"
                    % (BASE, "" if page == "index" else page + ".html", BASE, "" if page == "index" else page + ".html"))
    return ('<!doctype html><html lang="%s" dir="%s"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width,initial-scale=1">'
            '<meta name="color-scheme" content="light dark"><meta name="theme-color" content="#4F46E5">'
            '<title>%s</title><meta name="description" content="%s">'
            '<link rel="canonical" href="%s">%s%s<link rel="stylesheet" href="%s"></head>'
            % (lang, dirn, e(title), e(desc), page_url(lang, page), alts, redirect, css))

def bar(T, lang, page):
    cur = lambda p: ' aria-current="page"' if p == page else ""
    langs = "".join('<li><a href="%s" hreflang="%s" lang="%s" data-l="%s"%s>%s</a></li>' % (
        rel(lang, l, page), l, l, l,
        ' aria-current="true"' if l == lang else "", NAMES[l]) for l in LANGS)
    return ('<a class="skip" href="#main">%s</a><header class="bar"><div class="wrap">'
            '<a class="brand" href="%s"><span class="mark" aria-hidden="true">K</span>Kiboo</a>'
            '<nav class="links" aria-label="Kiboo"><a href="%s"%s>%s</a><a href="%s"%s>%s</a><a href="%s"%s>%s</a><a href="%s"%s>%s</a></nav>'
            '<details class="lang"><summary aria-label="%s">%s %s</summary><ul>%s</ul></details></div></header>'
            % (e(T["skip"]), link(lang, "index"),
               link(lang, "index"), cur("index"), e(T["nav_home"]), link(lang, "support"), cur("support"), e(T["nav_help"]),
               link(lang, "privacy"), cur("privacy"), e(T["nav_privacy"]), link(lang, "terms"), cur("terms"), e(T["nav_terms"]),
               e(T["lang_label"]), ICONS["globe"].replace("<svg ", '<svg width="16" height="16" '), NAMES[lang], langs))

def rel(frm, to, page):
    name = "" if page == "index" else page + ".html"
    up = "" if frm == "fr" else "../"
    tgt = "" if to == "fr" else to + "/"
    if frm == to: return name or "./"
    return (up + tgt + name) or "./"

def foot(T, lang):
    return ('<footer><div class="wrap"><a href="%s">%s</a><a href="%s">%s</a><a href="%s">%s</a><a href="mailto:%s">%s</a>'
            '<a href="%s">WeHelpWithAZ</a><div class="copy">© 2026 WeHelpWithAZ · Kiboo</div></div></footer>'
            '<script>try{document.querySelectorAll(".lang a").forEach(function(a){a.addEventListener("click",function(){localStorage.setItem("wz-lang",a.dataset.l)})})}catch(e){}</script></body></html>'
            % (link(lang, "support"), e(T["nav_help"]), link(lang, "privacy"), e(T["nav_privacy"]), link(lang, "terms"), e(T["nav_terms"]),
               EMAIL, EMAIL, prefix(lang)))

def shot(lang, key): return "img/%s-%s.jpg" % (lang, key) if lang == "fr" else "../img/%s-%s.jpg" % (lang, key)

def build_index(T, lang):
    s = head(T, lang, "index", T["title_home"], T["desc_home"]) + "<body>" + bar(T, lang, "index") + '<main id="main">'
    s += ('<div class="hero"><div class="wrap"><div><span class="eyebrow">%s</span><h1>%s</h1><p class="lead">%s</p>'
          '<a class="cta" href="%s" target="_blank" rel="noopener">%s</a><a class="cta2" href="#features">%s</a>'
          '<ul class="chips">%s</ul></div>'
          '<div class="stage" aria-hidden="false"><div class="phone back"><img src="%s" alt="%s" width="420" height="840" loading="eager"></div>'
          '<div class="phone front"><img src="%s" alt="%s" width="420" height="840" fetchpriority="high"></div></div></div></div>'
          % (e(T["eyebrow"]), e(T["h1"]), e(T["lead"]), PLAY.format(lang), e(T["cta"]), e(T["see_more"]),
             "".join("<li>%s</li>" % e(c) for c in T["chips"]),
             shot(lang, "05-budgets"), e(T["shots"][3]), shot(lang, "01-accueil"), e(T["shots"][0])))
    s += '<section id="features"><div class="wrap"><span class="kicker">%s</span><h2>%s</h2><p class="sub">%s</p><div class="grid">' % (e(T["f_kicker"]), e(T["f_title"]), e(T["f_sub"]))
    for (ic, cls), (h, p) in zip(FEATURE_ICONS, T["features"]):
        s += '<div class="card"><div class="ico %s">%s</div><h3>%s</h3><p>%s</p></div>' % (cls, ICONS[ic], e(h), e(p))
    s += "</div></div></section>"
    s += '<section class="band"><div class="wrap"><span class="kicker">%s</span><h2>%s</h2><div class="shots">' % (e(T["s_kicker"]), e(T["s_title"]))
    for key, cap in zip(["01-accueil", "02-saisie", "04-analyser", "05-budgets"], T["shots"]):
        s += '<figure class="shot" style="margin:0"><div class="phone"><img src="%s" alt="%s" width="420" height="840" loading="lazy"></div><figcaption>%s</figcaption></figure>' % (shot(lang, key), e(cap), e(cap))
    s += "</div></div></section>"
    s += '<section><div class="wrap narrow"><span class="kicker">%s</span><h2>%s</h2><ol class="steps">%s</ol></div></section>' % (
        e(T["how_kicker"]), e(T["how_title"]), "".join("<li><div><h3>%s</h3><p class='muted' style='margin:0;color:var(--muted)'>%s</p></div></li>" % (e(a), e(b)) for a, b in T["how"]))
    s += ('<section><div class="wrap"><div class="privacy-card"><div class="ico c" style="flex:0 0 46px">%s</div><div><h2 style="margin:0">%s</h2><p>%s</p><p><a href="%s">%s →</a></p></div></div></div></section>'
          % (ICONS["lock"], e(T["priv_title"]), e(T["priv_text"]), link(lang, "privacy"), e(T["priv_link"])))
    s += '<section><div class="wrap"><span class="kicker">%s</span><h2>%s</h2><p class="sub">%s</p><ul class="langs">%s</ul></div></section>' % (
        e(T["l_kicker"]), e(T["l_title"]), e(T["l_sub"]), "".join('<li><a href="%s" hreflang="%s" lang="%s" data-l="%s">%s</a></li>' % (rel(lang, l, "index") or "./", l, l, l, NAMES[l]) for l in LANGS))
    s += ('<section><div class="wrap"><div class="card contact"><div><h2 style="margin:0 0 4px">%s</h2><p>%s</p></div><a class="btn" href="%s">%s</a></div></div></section>'
          % (e(T["q_title"]), tokens(T["q_text"], lang), link(lang, "support"), e(T["nav_help"])))
    return s + "</main>" + foot(T, lang)

def build_support(T, lang):
    s = head(T, lang, "support", T["title_help"], T["desc_help"]) + "<body>" + bar(T, lang, "support") + '<main id="main" class="doc"><div class="wrap narrow">'
    s += '<span class="kicker">Kiboo</span><h1>%s</h1><p class="meta">%s</p>' % (e(T["help_h1"]), tokens(T["help_intro"], lang))
    s += '<div itemscope itemtype="https://schema.org/FAQPage">'
    for q, a in T["faq"]:
        s += ('<details class="q" itemscope itemprop="mainEntity" itemtype="https://schema.org/Question"><summary itemprop="name">%s</summary>'
              '<div class="a" itemscope itemprop="acceptedAnswer" itemtype="https://schema.org/Answer"><div itemprop="text">%s</div></div></details>' % (e(q), tokens(a, lang)))
    s += '</div><div class="card contact" style="margin-top:26px"><div><h2 style="margin:0 0 4px">%s</h2><p>%s</p></div><a class="btn" href="mailto:%s">%s</a></div>' % (
        e(T["contact_h"]), tokens(T["contact_p"], lang), EMAIL, e(T["contact_btn"]))
    return s + "</div></main>" + foot(T, lang)

def build_legal(T, lang, page):
    d = T[page]
    s = head(T, lang, page, d["title"], d["desc"]) + "<body>" + bar(T, lang, page) + '<main id="main" class="doc"><div class="wrap narrow">'
    s += '<span class="kicker">Kiboo</span><h1>%s</h1><p class="meta">%s</p>' % (e(d["h1"]), e(d["version"]))
    if d.get("summary"): s += '<div class="callout"><p>%s</p></div>' % tokens(d["summary"], lang)
    s += '<ul class="toc">%s</ul>' % "".join('<li><a href="#s%d">%s</a></li>' % (i + 1, e(h)) for i, (h, _) in enumerate(d["sections"]))
    for i, (h, body) in enumerate(d["sections"]):
        s += '<h2 id="s%d">%s</h2>%s' % (i + 1, e(h), tokens(body, lang))
    return s + "</div></main>" + foot(T, lang)

def main():
    for lang in LANGS:
        T = importlib.import_module("lang_" + lang).T
        d = OUT if lang == "fr" else os.path.join(OUT, lang)
        os.makedirs(d, exist_ok=True)
        for page, fn in [("index", build_index), ("support", build_support)]:
            open(os.path.join(d, page + ".html"), "w", encoding="utf-8").write(fn(T, lang))
        for page in ["privacy", "terms"]:
            open(os.path.join(d, page + ".html"), "w", encoding="utf-8").write(build_legal(T, lang, page))
        print("ok", lang)

if __name__ == "__main__": main()

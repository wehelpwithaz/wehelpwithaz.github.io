#!/usr/bin/env python3
"""Génère l'accueil WeHelpWithAZ en 6 langues (FR = racine, autres = /<lang>/index.html).
Usage : python tools/site/build_home.py (depuis la racine du dépôt). Réutilise walletz/walletz.css."""
import os, sys, html
sys.path.insert(0, os.path.dirname(__file__))
from build import ICONS, NAMES, LANGS, EMAIL
ROOT = os.path.join(os.path.dirname(__file__), "..", "..")
SITE = "https://wehelpwithaz.github.io/"
PLAY = "https://play.google.com/store/apps/details?id=com.wehelpwithaz.walletz&hl={}"
e = lambda s: html.escape(s, quote=True)

H = {
"fr": dict(t="WeHelpWithAZ - Applications Android utiles, simples et honnêtes", d="Applications Android du développeur indépendant WeHelpWithAZ (Maroc) : Kiboo, FocusHalo, Kitchen Squad. Sans compte obligatoire, données sur ton téléphone.",
 nav=("Applications", "Engagements", "Contact"), eb="Développeur indépendant · Maroc", h1="Des applications utiles, simples et honnêtes.", lead="Nous concevons des applications Android qui règlent un vrai problème du quotidien, sans collecter tes données personnelles.", cta="Découvrir Kiboo",
 ap_k="Applications", ap_t="Nos applications", st=("Disponible sur Google Play", "Bientôt sur Google Play", "Jeu"),
 apps=("Un budget qui suit ton salaire : reste à vivre, charges fixes, dettes, tontines, objectifs, saisie vocale et lecture des tickets.", "Un minuteur de concentration avec tâches par groupes, rapports détaillés, sons d'ambiance et sauvegarde facultative.", "Un jeu de cuisine avec des chefs à débloquer, des niveaux et des compétences, sans compte à créer."),
 lb=("Télécharger", "Présentation", "Aide", "Confidentialité", "Conditions", "Le jeu"),
 en_k="Engagements", en_t="Nos engagements, pour chaque application",
 vals=(("Pas de compte obligatoire", "Tes données restent sur ton téléphone, sauf mention contraire dans la politique de l'application."), ("Permissions minimales", "Uniquement ce qui est nécessaire à la fonction utilisée."), ("Publicité discrète", "Google AdMob, jamais placée pour provoquer des clics, avec consentement là où la loi l'exige."), ("Un contact qui répond", "Réponse sous 48 heures ouvrées.")),
 ct="Une question, une idée ?", ctp="Écris-nous, nous répondons.", priv="Confidentialité", cont="Contact"),
"en": dict(t="WeHelpWithAZ - Useful, simple and honest Android apps", d="Android apps by independent developer WeHelpWithAZ (Morocco): Kiboo, FocusHalo, Kitchen Squad. No mandatory account, your data stays on your phone.",
 nav=("Apps", "Commitments", "Contact"), eb="Independent developer · Morocco", h1="Useful, simple and honest apps.", lead="We build Android apps that solve a real everyday problem, without collecting your personal data.", cta="Discover Kiboo",
 ap_k="Apps", ap_t="Our apps", st=("Available on Google Play", "Coming soon on Google Play", "Game"),
 apps=("A budget that follows your salary: money left to live on, fixed bills, debts, savings circles, goals, voice entry and receipt reading.", "A focus timer with grouped tasks, detailed reports, ambient sounds and optional backup.", "A cooking game with chefs to unlock, levels and skills, no account to create."),
 lb=("Download", "Overview", "Help", "Privacy", "Terms", "Play"),
 en_k="Commitments", en_t="Our commitments, for every app",
 vals=(("No mandatory account", "Your data stays on your phone, unless an app's policy says otherwise."), ("Minimal permissions", "Only what the feature you use needs."), ("Discreet ads", "Google AdMob, never placed to provoke clicks, with consent where the law requires it."), ("A contact who answers", "We reply within 48 working hours.")),
 ct="A question, an idea?", ctp="Write to us, we reply.", priv="Privacy", cont="Contact"),
"de": dict(t="WeHelpWithAZ - Nützliche, einfache und ehrliche Android-Apps", d="Android-Apps des unabhängigen Entwicklers WeHelpWithAZ (Marokko): Kiboo, FocusHalo, Kitchen Squad. Kein Pflichtkonto, deine Daten bleiben auf dem Handy.",
 nav=("Apps", "Versprechen", "Kontakt"), eb="Unabhängiger Entwickler · Marokko", h1="Nützliche, einfache und ehrliche Apps.", lead="Wir entwickeln Android-Apps, die ein echtes Alltagsproblem lösen, ohne deine persönlichen Daten zu sammeln.", cta="Kiboo entdecken",
 ap_k="Apps", ap_t="Unsere Apps", st=("Bei Google Play erhältlich", "Bald bei Google Play", "Spiel"),
 apps=("Ein Budget, das deinem Gehalt folgt: Spielraum, Fixkosten, Schulden, Sparrunden, Ziele, Spracheingabe und Belegerkennung.", "Ein Fokus-Timer mit Aufgabengruppen, detaillierten Berichten, Umgebungsklängen und optionaler Sicherung.", "Ein Kochspiel mit freischaltbaren Köchen, Levels und Fähigkeiten, ohne Konto."),
 lb=("Laden", "Vorstellung", "Hilfe", "Datenschutz", "Bedingungen", "Spielen"),
 en_k="Versprechen", en_t="Unsere Versprechen, für jede App",
 vals=(("Kein Pflichtkonto", "Deine Daten bleiben auf deinem Handy, sofern die Richtlinie der App nichts anderes sagt."), ("Minimale Berechtigungen", "Nur das, was die genutzte Funktion braucht."), ("Dezente Werbung", "Google AdMob, nie so platziert, dass sie Klicks provoziert, mit Einwilligung, wo das Gesetz sie verlangt."), ("Ein Kontakt, der antwortet", "Antwort innerhalb von 48 Arbeitsstunden.")),
 ct="Eine Frage, eine Idee?", ctp="Schreib uns, wir antworten.", priv="Datenschutz", cont="Kontakt"),
"es": dict(t="WeHelpWithAZ - Apps Android útiles, sencillas y honestas", d="Apps Android del desarrollador independiente WeHelpWithAZ (Marruecos): Kiboo, FocusHalo, Kitchen Squad. Sin cuenta obligatoria, tus datos se quedan en tu teléfono.",
 nav=("Apps", "Compromisos", "Contacto"), eb="Desarrollador independiente · Marruecos", h1="Apps útiles, sencillas y honestas.", lead="Creamos apps Android que resuelven un problema real del día a día, sin recoger tus datos personales.", cta="Descubrir Kiboo",
 ap_k="Apps", ap_t="Nuestras apps", st=("Disponible en Google Play", "Próximamente en Google Play", "Juego"),
 apps=("Un presupuesto que sigue tu sueldo: saldo disponible, gastos fijos, deudas, tandas, metas, entrada por voz y lectura de tickets.", "Un temporizador de concentración con tareas por grupos, informes detallados, sonidos ambientales y copia opcional.", "Un juego de cocina con chefs por desbloquear, niveles y habilidades, sin crear cuenta."),
 lb=("Descargar", "Presentación", "Ayuda", "Privacidad", "Condiciones", "Jugar"),
 en_k="Compromisos", en_t="Nuestros compromisos, en cada app",
 vals=(("Sin cuenta obligatoria", "Tus datos se quedan en tu teléfono, salvo que la política de la app diga otra cosa."), ("Permisos mínimos", "Solo lo necesario para la función que usas."), ("Publicidad discreta", "Google AdMob, nunca colocada para provocar clics, con consentimiento donde la ley lo exige."), ("Un contacto que responde", "Respondemos en 48 horas laborables.")),
 ct="¿Una pregunta, una idea?", ctp="Escríbenos, respondemos.", priv="Privacidad", cont="Contacto"),
"pt": dict(t="WeHelpWithAZ - Apps Android úteis, simples e honestos", d="Apps Android do desenvolvedor independente WeHelpWithAZ (Marrocos): Kiboo, FocusHalo, Kitchen Squad. Sem conta obrigatória, seus dados ficam no celular.",
 nav=("Apps", "Compromissos", "Contato"), eb="Desenvolvedor independente · Marrocos", h1="Apps úteis, simples e honestos.", lead="Criamos apps Android que resolvem um problema real do dia a dia, sem coletar seus dados pessoais.", cta="Conhecer o Kiboo",
 ap_k="Apps", ap_t="Nossos apps", st=("Disponível no Google Play", "Em breve no Google Play", "Jogo"),
 apps=("Um orçamento que acompanha seu salário: saldo livre, despesas fixas, dívidas, tontinas, metas, entrada por voz e leitura de recibos.", "Um temporizador de foco com tarefas por grupos, relatórios detalhados, sons ambiente e backup opcional.", "Um jogo de culinária com chefs para desbloquear, níveis e habilidades, sem criar conta."),
 lb=("Baixar", "Apresentação", "Ajuda", "Privacidade", "Termos", "Jogar"),
 en_k="Compromissos", en_t="Nossos compromissos, em cada app",
 vals=(("Sem conta obrigatória", "Seus dados ficam no celular, salvo se a política do app disser o contrário."), ("Permissões mínimas", "Apenas o necessário para o recurso usado."), ("Publicidade discreta", "Google AdMob, nunca posicionada para provocar cliques, com consentimento onde a lei exige."), ("Um contato que responde", "Respondemos em até 48 horas úteis.")),
 ct="Uma dúvida, uma ideia?", ctp="Escreva para nós, respondemos.", priv="Privacidade", cont="Contato"),
"ar": dict(t="WeHelpWithAZ - تطبيقات أندرويد مفيدة وبسيطة وصادقة", d="تطبيقات أندرويد من المطوّر المستقل WeHelpWithAZ (المغرب): Kiboo وFocusHalo وKitchen Squad. بدون حساب إجباري وبياناتك تبقى على هاتفك.",
 nav=("التطبيقات", "التزاماتنا", "اتصل بنا"), eb="مطوّر مستقل · المغرب", h1="تطبيقات مفيدة وبسيطة وصادقة.", lead="نصمّم تطبيقات أندرويد تحلّ مشكلة حقيقية من الحياة اليومية، دون جمع بياناتك الشخصية.", cta="اكتشف Kiboo",
 ap_k="التطبيقات", ap_t="تطبيقاتنا", st=("متوفر على Google Play", "قريباً على Google Play", "لعبة"),
 apps=("ميزانية تتبع راتبك: المتبقي للعيش، المصاريف الثابتة، الديون، جمعيات الادخار، الأهداف، الإدخال الصوتي وقراءة الوصولات.", "مؤقّت تركيز مع مهام في مجموعات وتقارير مفصّلة وأصوات محيطة ونسخ احتياطي اختياري.", "لعبة طبخ فيها طهاة لفتحهم ومستويات ومهارات، دون إنشاء حساب."),
 lb=("تحميل", "التعريف", "المساعدة", "الخصوصية", "الشروط", "العب"),
 en_k="التزاماتنا", en_t="التزاماتنا في كل تطبيق",
 vals=(("لا حساب إجباري", "تبقى بياناتك على هاتفك ما لم تنص سياسة التطبيق على غير ذلك."), ("أذونات دنيا", "فقط ما تحتاجه الميزة المستخدمة."), ("إعلانات غير مزعجة", "Google AdMob، لا توضع أبداً لاستدراج النقرات، مع الموافقة حيث يشترط القانون."), ("تواصل يردّ عليك", "نردّ خلال 48 ساعة عمل.")),
 ct="سؤال أو فكرة؟", ctp="راسلنا ونردّ عليك.", priv="الخصوصية", cont="اتصل بنا"),
}

def url(lang): return SITE + ("" if lang == "fr" else lang + "/")
def rel(frm, to):
    if frm == to: return "./"
    return ("" if frm == "fr" else "../") + ("" if to == "fr" else to + "/") or "./"

def build(lang):
    T = H[lang]; up = "" if lang == "fr" else "../"; wz = up + "walletz/" + ("" if lang == "fr" else lang + "/")
    alts = "".join('<link rel="alternate" hreflang="%s" href="%s">' % (l, url(l)) for l in LANGS) + '<link rel="alternate" hreflang="x-default" href="%s">' % url("fr")
    redirect = ""
    if lang == "fr":
        redirect = ("<script>(function(){try{var s=localStorage.getItem('wz-lang');var m={en:1,de:1,es:1,pt:1,ar:1};"
                    "if(s){if(s!=='fr'&&m[s])location.replace('%s'+s+'/');return}var l=(navigator.language||'fr').slice(0,2).toLowerCase();if(m[l])location.replace('%s'+l+'/')}catch(e){}})();</script>" % (SITE, SITE))
    s = ('<!doctype html><html lang="%s" dir="%s"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
         '<meta name="color-scheme" content="light dark"><meta name="theme-color" content="#4F46E5"><title>%s</title><meta name="description" content="%s">'
         '<link rel="canonical" href="%s">%s%s<link rel="stylesheet" href="%swalletz/walletz.css"><link rel="stylesheet" href="%sassets/home.css"></head><body>'
         % (lang, "rtl" if lang == "ar" else "ltr", e(T["t"]), e(T["d"]), url(lang), alts, redirect, up, up))
    langs = "".join('<li><a href="%s" hreflang="%s" lang="%s" data-l="%s"%s>%s</a></li>' % (rel(lang, l), l, l, l, ' aria-current="true"' if l == lang else "", NAMES[l]) for l in LANGS)
    s += ('<a class="skip" href="#main">·</a><header class="bar"><div class="wrap"><a class="brand" href="./"><span class="mark" aria-hidden="true">AZ</span>WeHelpWithAZ</a>'
          '<nav class="links"><a href="#apps">%s</a><a href="#engagements">%s</a><a href="mailto:%s">%s</a></nav>'
          '<details class="lang"><summary>%s %s</summary><ul>%s</ul></details></div></header><main id="main">'
          % (e(T["nav"][0]), e(T["nav"][1]), EMAIL, e(T["nav"][2]), ICONS["globe"].replace("<svg ", '<svg width="16" height="16" '), NAMES[lang], langs))
    s += ('<div class="hero"><div class="wrap"><div><span class="eyebrow">%s</span><h1>%s</h1><p class="lead">%s</p><a class="cta" href="%s">%s</a></div>'
          '<div class="stage"><div class="phone front"><img src="%swalletz/img/%s-01-accueil.jpg" alt="Kiboo" width="420" height="840" fetchpriority="high"></div></div></div></div>'
          % (e(T["eb"]), e(T["h1"]), e(T["lead"]), wz, e(T["cta"]), up, lang))
    ws = wz
    cards = [
      ("kiboo.png", "Kiboo - Budget", "ok", T["st"][0], T["apps"][0], [(PLAY.format(lang), T["lb"][0], "p"), (ws, T["lb"][1], ""), (ws + "support.html", T["lb"][2], ""), (ws + "privacy.html", T["lb"][3], ""), (ws + "terms.html", T["lb"][4], "")]),
      ("focushalo.svg", "FocusHalo - Pomodoro Timer", "soon", T["st"][1], T["apps"][1], [(up + "focushalo/index.html", T["lb"][1], ""), (up + "focushalo/support.html", T["lb"][2], ""), (up + "focushalo/privacy.html", T["lb"][3], ""), (up + "focushalo/terms.html", T["lb"][4], "")]),
      ("kitchen-squad.png", "Kitchen Squad", "game", T["st"][2], T["apps"][2], [(up + "kitchen-squad/", T["lb"][5], "p"), (up + "kitchen-squad/support.html", T["lb"][2], ""), (up + "kitchen-squad/privacy.html", T["lb"][3], ""), (up + "kitchen-squad/terms.html", T["lb"][4], "")]),
    ]
    s += '<section id="apps"><div class="wrap"><span class="kicker">%s</span><h2>%s</h2><div class="apps">' % (e(T["ap_k"]), e(T["ap_t"]))
    for img, name, cls, st, desc, links in cards:
        nm = "Kiboo - " + {"fr": "Budget et Dépenses", "en": "Budget and Expenses", "de": "Budget und Ausgaben", "es": "Presupuesto y Gastos", "pt": "Orçamento e Despesas", "ar": "الميزانية والمصاريف"}[lang] if img == "kiboo.png" else name
        s += ('<article class="card app"><div class="top"><div class="ic2"><img src="%shome-assets/%s" alt="" width="64" height="64" loading="lazy"></div><div><h3>%s</h3><span class="badge %s">%s</span></div></div><p>%s</p><div class="row">%s</div></article>'
              % (up, img, e(nm), "" if cls == "ok" else cls, e(st), e(desc), "".join('<a class="%s" href="%s"%s>%s</a>' % (c, h, ' target="_blank" rel="noopener"' if h.startswith("http") else "", e(l)) for h, l, c in links)))
    s += "</div></div></section>"
    icons = ["lock", "target", "chart", "cloud"]
    cls = ["", "c", "g", ""]
    s += '<section id="engagements" class="band"><div class="wrap"><span class="kicker">%s</span><h2>%s</h2><div class="vals">' % (e(T["en_k"]), e(T["en_t"]))
    for ic, c, (h, p) in zip(["lock", "target", "chart", "mic"], cls, T["vals"]):
        s += '<div class="card"><div class="ico %s">%s</div><h3>%s</h3><p>%s</p></div>' % (c, ICONS[ic] if ic != "mic" else ICONS["mic"], e(h), e(p))
    s += "</div></div></section>"
    s += ('<section><div class="wrap"><div class="card contact"><div><h2 style="margin:0 0 4px">%s</h2><p>%s</p></div><a class="btn" href="mailto:%s">%s</a></div></div></section></main>'
          % (e(T["ct"]), e(T["ctp"]), EMAIL, EMAIL))
    s += ('<footer><div class="wrap"><a href="%sprivacy.html">%s</a><a href="%scontact.html">%s</a><a href="mailto:%s">%s</a><div class="copy">© 2026 WeHelpWithAZ</div></div></footer>'
          '<script>try{document.querySelectorAll(".lang a").forEach(function(a){a.addEventListener("click",function(){localStorage.setItem("wz-lang",a.dataset.l)})})}catch(e){}</script></body></html>'
          % (up, e(T["priv"]), up, e(T["cont"]), EMAIL, EMAIL))
    return s

for lang in LANGS:
    d = ROOT if lang == "fr" else os.path.join(ROOT, lang)
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(build(lang)); print("ok", lang)

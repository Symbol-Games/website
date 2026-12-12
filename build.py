"""Builds the Symbol Interactive site (symbolinteractive.com.tr): python3 build.py

Turkish pages at the root, English under en/; every page links its twin (language switch + hreflang). The guides (sky, jars, news) read data/game.json, made by tools/export_game.py.
The look is "Oyuncak Kutusu": Zar the die is a toy and the site is his packaging. One stylesheet (site.css), one script (site.js),
self-hosted OFL fonts. No cookies, no analytics, no third-party requests. Design: game-studio docs/superpowers/specs/2026-11-05-symbol-interactive-site-design.md

The legal texts follow the decisions memo:
~/game-studio/docs/superpowers/research/2026-11-04-symbol-interactive-legal-decisions.md
Never written here: CNAME and app-ads.txt (they are maintained by hand). After a build: python3 tools/check_site.py
"""
import json
import math
import pathlib
from html import escape as esc

ROOT = pathlib.Path(__file__).parent
SITE = "https://symbolinteractive.com.tr"
# The studio's mailboxes at Yöncü (the user, 2026-11-05). Personal mailboxes on the same domain never go on the site.
MAIL = "support@symbolinteractive.com.tr"
PRESS_MAIL = "press@symbolinteractive.com.tr"
PRIVACY_MAIL = "privacy@symbolinteractive.com.tr"  # privacy policy and account deletion
CONTROLLER = "Cem Tezgelen"  # The law needs it in the privacy policy (KVKK Art. 10, GDPR Art. 13) and nowhere else: the user is not to be named on the site (2026-11-05). That page stays out of search.
NOINDEX = {"privacy", "mr-privacy", "mr-terms", "sh-privacy", "sh-support"}  # Monarch Rush's pair and Snake Hunters' policy too: the privacy pages name the controller, and the games are not announced yet
UPDATED = {"tr": "12 Aralık 2026", "en": "12 December 2026"}  # privacy policy, terms and deletion pages
# What the guides show comes from the game itself: tools/export_game.py writes this file.
GAMEDATA = json.loads((ROOT / "data" / "game.json").read_text(encoding="utf-8"))
SKY = GAMEDATA["constellations"]
# Every count on the site reads from here. The "+" follows the store listing (user, 2026-11-04): new constellations never make it false.
GAME = {"constellations": "20+", "levels": "150+", "languages": "13", "stars": f"{sum(len(c['stars']) for c in SKY)}+", "space": f"{len(GAMEDATA['guide']['space'])}+"}
PROMO = {"tr": "https://www.youtube.com/watch?v=xBwJEss7ArU", "en": "https://www.youtube.com/watch?v=RyvFsGcgpys"}  # a plain link: never embedded

# Every page and its twin. Paths are the files; URLs are root-absolute so the 404 page works at any depth.
PAGES = {
    "home": {"tr": "index.html", "en": "en/index.html"},
    "games": {"tr": "oyunlar.html", "en": "en/games.html"},
    "about": {"tr": "hakkimizda.html", "en": "en/about.html"},
    "starjars": {"tr": "starjars.html", "en": "en/starjars.html"},
    "press": {"tr": "basin.html", "en": "en/press.html"},
    "support": {"tr": "destek.html", "en": "en/support.html"},
    "privacy": {"tr": "gizlilik.html", "en": "en/privacy.html"},
    "terms": {"tr": "kullanim-kosullari.html", "en": "en/terms.html"},
    "delete": {"tr": "hesap-silme.html", "en": "en/delete-account.html"},
    # Monarch Rush's legal pages: the game links /monarch-rush/gizlilik and /monarch-rush/kosullar (PermissionWindowUi). A folder's index.html
    # answers both with and without the slash on GitHub Pages (/x 301s to /x/). The owner allowed these two pages on 2026-11-28; the game is
    # otherwise unannounced, so they stay out of search and the sitemap (NOINDEX) and nothing links to them.
    "mr-privacy": {"tr": "monarch-rush/gizlilik/index.html", "en": "en/monarch-rush/privacy/index.html"},
    "mr-terms": {"tr": "monarch-rush/kosullar/index.html", "en": "en/monarch-rush/terms/index.html"},
    # Snake Hunters' policy, at the address the game links (HomeUi.PrivacyUrl); allowed by the owner 2026-11-29, kept like Monarch Rush's.
    "sh-privacy": {"tr": "snake-hunters/gizlilik/index.html", "en": "en/snake-hunters/privacy/index.html"},
    "sh-support": {"tr": "snake-hunters/destek/index.html", "en": "en/snake-hunters/support/index.html"},
    "news": {"tr": "yenilikler.html", "en": "en/news.html"},
    "guide": {"tr": "rehber.html", "en": "en/guide.html"},
    "makingof": {"tr": "yapim-hikayesi.html", "en": "en/making-of.html"},
    "sky": {"tr": "gokyuzu/index.html", "en": "en/sky/index.html"},
    **{f"sky:{c['id']}": {"tr": f"gokyuzu/{c['slug']}.html", "en": f"en/sky/{c['id']}.html"} for c in SKY},
}


def u(key, lang):
    return "/" + PAGES[key][lang].removesuffix("index.html")


def mailto(subject=None, to=MAIL):
    q = f"?subject={subject.replace(' ', '%20')}" if subject else ""
    return f'<a href="mailto:{to}{q}">{to}</a>'


# ---------------------------------------------------------------- Zar, the logo (vectors from studio-core/Tools/art/studio-logo, key "tekgoz")

Z = json.loads((ROOT / "brand" / "zar.json").read_text(encoding="utf-8"))
ZAR_VB = "120 70 790 900"


def zar(cls=""):
    """The character, inline so his eyes can move. --z-ink and --z-hole set the two colours; the logo's cuts show --z-hole."""
    return (f'<svg class="zar {cls}" viewBox="{ZAR_VB}" aria-hidden="true" focusable="false"><path class="z-ink" d="{Z["legL"]}"/><path class="z-ink" d="{Z["legR"]}"/><path class="z-ink" d="{Z["body"]}"/>'
            f'<path class="z-hole" d="{Z["eyeL"]}"/><path class="z-hole" d="{Z["eyeR"]}"/><path class="z-pup" d="{Z["pupL"]}"/><path class="z-pup" d="{Z["pupR"]}"/>'
            f'<circle class="z-lid" cx="330" cy="300" r="78"/><circle class="z-lid" cx="680" cy="272" r="78"/><path class="z-shut" d="M272 296q58 38 116 0"/><path class="z-shut" d="M622 268q58 38 116 0"/>'
            f'<path class="z-hole" d="{Z["nose"]}"/><path class="z-hole" d="{Z["cheekL"]}"/><path class="z-hole" d="{Z["cheekR"]}"/><path class="z-hole" d="{Z["smile"]}"/></svg>')


def zar_mask(uid):
    """The mark with real holes, for files shown on any ground."""
    white = "".join(f'<path d="{Z[k]}" fill="#fff"/>' for k in ("legL", "legR", "body"))
    black = "".join(f'<path d="{Z[k]}" fill="#000"/>' for k in ("eyeL", "eyeR", "nose", "cheekL", "cheekR", "smile"))
    pupils = "".join(f'<path d="{Z[k]}" fill="#fff"/>' for k in ("pupL", "pupR"))
    return f'<mask id="{uid}" maskUnits="userSpaceOnUse" x="120" y="70" width="790" height="900" style="mask-type:luminance"><rect x="120" y="70" width="790" height="900" fill="#000"/>{white}{black}{pupils}</mask>'


def logo_file(colour):
    """The horizontal lockup: mark, SYMBOL, and INTERACTIVE set to the same width, as on the approved logo."""
    (x0, y0, x1, y1), (a0, b0, a1, b1) = Z["wordBox"][:4], Z["subBox"][:4]
    k = (x1 - x0) / (a1 - a0)
    hw, gap, hs = y1 - y0, 12, (b1 - b0) * k
    h = hw + gap + hs
    mh = h * 1.34
    mw = mh * 790 / 900
    ox, top = mw + 16, (mh - h) / 2
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {ox + x1 - x0:.1f} {mh:.1f}" width="{ox + x1 - x0:.0f}" height="{mh:.0f}"><title>Symbol Interactive</title>'
            f'<g transform="scale({mh / 900:.4f}) translate(-120 -70)">{zar_mask("z")}<rect x="120" y="70" width="790" height="900" fill="{colour}" mask="url(#z)"/></g>'
            f'<path fill="{colour}" transform="translate({ox - x0:.2f} {top - y0:.2f})" d="{Z["word"]}"/>'
            f'<path fill="{colour}" transform="translate({ox - a0 * k:.2f} {top + hw + gap - b0 * k:.2f}) scale({k:.4f})" d="{Z["sub"]}"/></svg>\n'), round(ox + x1 - x0), round(mh)


LOGO_W, LOGO_H = logo_file("#111")[1:]


def logo(colour="ink"):
    return f'<img src="/img/logo-{colour}.svg" width="{LOGO_W}" height="{LOGO_H}" alt="">'


def pip_die(n):
    pos = {1: [(50, 50)], 2: [(28, 28), (72, 72)], 3: [(26, 26), (50, 50), (74, 74)], 4: [(28, 28), (72, 28), (28, 72), (72, 72)]}[n]
    return ('<svg class="pipdie" viewBox="0 0 100 100" aria-hidden="true"><rect class="pd-b" x="3" y="3" width="94" height="94" rx="24"/>'
            + "".join(f'<circle class="pd-p" cx="{x}" cy="{y}" r="9.5"/>' for x, y in pos) + "</svg>")


# The Star Jars jar: the favicon the demo and the game's page use.
def star(cx, cy, r, fill, rot=0.0, inner=0.48):
    d = ""
    for i in range(10):
        a = -math.pi / 2 + rot + i * math.pi / 5
        k = r * inner if i % 2 else r
        d += ("L" if i else "M") + f"{cx + k * math.cos(a):.1f} {cy + k * math.sin(a):.1f}"
    return f'<path d="{d}Z" fill="{fill}" stroke="#fff" stroke-width="{r * 0.18:.1f}" stroke-linejoin="round"/>'


JAR_STARS = [(77, 193, 22, "#FF4FA6", .1), (123, 191, 22, "#14DCC8", -.25), (99, 156, 22, "#FFCC2E", .3), (75, 120, 19, "#A273FF", 0), (121, 118, 19, "#3FDD77", .2)]


def jar_icon():
    stars = "".join(star(x, y, r, c, rot) for x, y, r, c, rot in JAR_STARS)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 240">
  <rect x="44" y="52" width="112" height="170" rx="40" fill="rgba(255,255,255,.13)" stroke="#fff" stroke-width="6"/>
  {stars}
  <rect x="58" y="70" width="8" height="34" rx="4" fill="#fff" opacity=".42"/>
  <rect x="62" y="30" width="76" height="28" rx="9" fill="#FFC93C" stroke="#fff" stroke-width="5"/>
</svg>
'''


# ---------------------------------------------------------------- the frame of every page

T = {
    "tr": {"skip": "İçeriğe geç", "nav": "Ana menü", "games": "Oyunlar", "about": "Hakkımızda", "studio_nav": "Stüdyo", "support": "Destek", "other": "English", "other_lang": "en",
           "home": "Symbol Interactive ana sayfa", "foot_about": "Türkiye’de kurulmuş bağımsız bir oyun stüdyosu.",
           "no_track": "Bu site, yalnız izin verirsen Google çerezlerini kullanır.", "studio": "Stüdyo", "help": "Yardım", "legal": "Yasal", "press": "Basın kiti",
           "home_l": "Ana sayfa", "privacy": "Gizlilik politikası", "terms": "Kullanım koşulları", "delete": "Hesap silme", "starjars": "Star Jars",
           "contents": "Bu sayfada", "game_page": "Oyunun sayfası", "guide": "Kavanoz ve kural rehberi", "sky": "Gökyüzü rehberi", "news": "Yenilikler", "making": "Yapım hikâyesi"},
    "en": {"skip": "Skip to content", "nav": "Main menu", "games": "Games", "about": "About", "studio_nav": "Studio", "support": "Support", "other": "Türkçe", "other_lang": "tr",
           "home": "Symbol Interactive home", "foot_about": "An independent game studio founded in Türkiye.",
           "no_track": "This site uses Google cookies only if you allow them.", "studio": "Studio", "help": "Help", "legal": "Legal", "press": "Press kit",
           "home_l": "Home", "privacy": "Privacy policy", "terms": "Terms of use", "delete": "Delete account", "starjars": "Star Jars",
           "contents": "On this page", "game_page": "The game’s page", "guide": "Jar and rule guide", "sky": "Sky guide", "news": "What’s new", "making": "The making of"},
}


def alternates(key, own_lang, own_path=None):
    if key is None:
        return '<meta name="robots" content="noindex">'
    canon = SITE + (own_path or u(key, own_lang))
    robots = '<meta name="robots" content="noindex">\n' if key in NOINDEX else ""
    return (f'{robots}<link rel="canonical" href="{canon}">\n'
            f'<link rel="alternate" hreflang="tr" href="{SITE}{u(key, "tr")}">\n'
            f'<link rel="alternate" hreflang="en" href="{SITE}{u(key, "en")}">\n'
            f'<link rel="alternate" hreflang="x-default" href="{SITE}{u(key, "tr")}">')


def head(lang, title, description, key, own_path=None, favicon="/favicon.svg", theme="#F4B90B", og=None, ld=None):
    url = SITE + (own_path or (u(key, lang) if key else "/"))
    image = SITE + (og or f"/img/og-{lang}.jpg")
    data = f'\n<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>' if ld else ""
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{description}">
<meta name="theme-color" content="{theme}">
{alternates(key, lang, own_path)}
<meta property="og:type" content="website">
<meta property="og:site_name" content="Symbol Interactive">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{image}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="{"tr_TR" if lang == "tr" else "en_US"}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{favicon}" type="image/svg+xml">
<link rel="apple-touch-icon" href="/img/apple-touch-icon.png">
<link rel="preload" href="/fonts/SymbolDisplay.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/site.css">{data}
<script src="/consent.js"></script>
</head>'''


def nav_items(lang, key, other_href):
    t = T[lang]
    labels = {"games": t["games"], "about": t["studio_nav"], "support": t["support"]}
    items = []
    in_game = key in ("starjars", "guide", "news") or (key or "").startswith("sky")
    for k, label in labels.items():
        cur = ' aria-current="page"' if k == key or (k == "games" and in_game) or (k == "about" and key == "makingof") else ""
        items.append(f'<li><a href="{u(k, lang)}"{cur}>{label}</a></li>')
    items.append(f'<li><a href="{other_href}" lang="{t["other_lang"]}" hreflang="{t["other_lang"]}">{t["other"]}</a></li>')
    return f'<nav aria-label="{t["nav"]}"><ul>{"".join(items)}</ul></nav>'


def brand(lang, colour="ink"):
    return f'<a class="brand" href="{u("home", lang)}" aria-label="{T[lang]["home"]}">{logo(colour)}</a>'


def sitebar(lang, key, other_href):
    """The quiet top of every page that is not a packaged card."""
    return f'<header class="sitebar">{brand(lang)}{nav_items(lang, key, other_href)}</header>'


def float_bar(lang, key, other_href, colour="ink", cls=""):
    """The pages with a printed card: their menu scrolls away with the card, so this one takes over until the card is back (site.js)."""
    return f'<header class="sitebar floatbar {cls}" id="floatbar">{brand(lang, colour)}{nav_items(lang, key, other_href)}</header>'


def hero_bar(lang, key, other_href, colour="ink"):
    """The same menu, printed on the card."""
    return f'<header class="bar">{brand(lang, colour)}{nav_items(lang, key, other_href)}</header>'


def footer(lang, other_href):
    t = T[lang]
    return f'''<footer>
  <div><a class="brand" href="{u("home", lang)}" aria-label="{t["home"]}">{logo("yellow")}</a>
    <p class="promise">{t["foot_about"]}</p><p class="promise">{t["no_track"]}</p><p class="promise">© 2026 Symbol Interactive</p></div>
  <div><h2>{t["studio"]}</h2><ul>
    <li><a href="{u("home", lang)}">{t["home_l"]}</a></li><li><a href="{u("games", lang)}">{t["games"]}</a></li>
    <li><a href="{u("about", lang)}">{t["about"]}</a></li><li><a href="{u("makingof", lang)}">{t["making"]}</a></li><li><a href="{u("press", lang)}">{t["press"]}</a></li></ul></div>
  <div><h2>{t["starjars"]}</h2><ul>
    <li><a href="{u("starjars", lang)}">{t["game_page"]}</a></li><li><a href="{u("guide", lang)}">{t["guide"]}</a></li>
    <li><a href="{u("sky", lang)}">{t["sky"]}</a></li><li><a href="{u("news", lang)}">{t["news"]}</a></li></ul></div>
  <div><h2>{t["help"]}</h2><ul>
    <li><a href="{u("support", lang)}">{t["support"]}</a></li><li><a href="{u("delete", lang)}">{t["delete"]}</a></li>
    <li><a href="mailto:{MAIL}">{MAIL.replace("@", "<wbr>@").replace(".com", "<wbr>.com")}</a></li></ul></div>
  <div><h2>{t["legal"]}</h2><ul>
    <li><a href="{u("privacy", lang)}">{t["privacy"]}</a></li><li><a href="{u("terms", lang)}">{t["terms"]}</a></li>
    <li><a href="{other_href}" lang="{t["other_lang"]}" hreflang="{t["other_lang"]}">{t["other"]}</a></li></ul></div>
</footer>'''


def write(path, html):
    out = ROOT / path
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")


def page(lang, key, title, description, body, own_path=None, other_href=None, plain=False, script=False, og=None, ld=None):
    """plain: the body brings its own full-width sections; otherwise it is a reading page."""
    path = own_path.lstrip("/") if own_path else PAGES[key][lang]
    other_href = other_href or (u(key, "en" if lang == "tr" else "tr") if key else "/en/")
    main = f'<main id="main">\n{body}\n</main>' if plain else f'<main id="main" class="reading"><div class="wrap">\n{body}\n</div></main>'
    js = '\n<script src="/site.js" defer></script>' if script else ""
    write(path, f'''{head(lang, title, description, key, own_path, og=og, ld=ld)}
<body>
<a class="skip" href="#main">{T[lang]["skip"]}</a>
{sitebar(lang, key, other_href)}
{main}
{footer(lang, other_href)}{js}
</body>
</html>
''')


def doc(lang, title, metas, intro, sections, summary=None, toc=True):
    """A long text page: title, dates, an optional summary box, numbered-free sections with a contents list."""
    meta = '<div class="metas">' + "".join(f'<p class="meta">{m}</p>' for m in metas) + "</div>"
    box = f'<section class="summary" aria-labelledby="summary"><h2 id="summary">{summary[0]}</h2><ul>{"".join(f"<li>{x}</li>" for x in summary[1])}</ul></section>' if summary else ""
    body = "".join(f'<section aria-labelledby="{sid}"><h2 id="{sid}">{stitle}</h2>{shtml}</section>' for sid, stitle, shtml in sections)
    if not toc:
        return f'<div class="doc single"><article class="prose"><h1>{title}</h1>{meta}{intro}{box}{body}</article></div>'
    links = "".join(f'<li><a href="#{sid}">{stitle}</a></li>' for sid, stitle, _ in sections)
    c = T[lang]["contents"]
    # Desktop: an open, sticky list beside the text. Phone: the title first, then the same list folded.
    return (f'<div class="doc"><div class="doc-head prose"><h1>{title}</h1>{meta}</div>'
            f'<nav class="toc" aria-label="{c}"><p class="toc-title">{c}</p><ol>{links}</ol></nav>'
            f'<details class="toc-fold"><summary>{c}</summary><ol>{links}</ol></details>'
            f'<article class="prose doc-body">{intro}{box}{body}</article></div>')


def table(caption, heads, rows):
    th = "".join(f'<th scope="col">{h}</th>' for h in heads)
    trs = "".join("<tr>" + f'<th scope="row">{r[0]}</th>' + "".join(f'<td data-label="{heads[i + 1]}">{c}</td>' for i, c in enumerate(r[1:])) + "</tr>" for r in rows)
    return f'<table class="table"><caption>{caption}</caption><thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table>'


# ---------------------------------------------------------------- the packaging's parts, used on several pages

PLAY_ICON = '<svg width="16" height="18" viewBox="0 0 16 18" aria-hidden="true"><path fill="currentColor" d="M1 1.800c0-1 1-1.600 1.900-1.100l11.600 7.200c.8.500.8 1.700 0 2.200L2.900 17.300c-.9.500-1.900-.1-1.900-1.100Z"/></svg>'
APPLE = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M16.700 12.700c0-2.300 1.900-3.400 2-3.500-1.100-1.600-2.800-1.800-3.400-1.800-1.400-.1-2.800.9-3.500.9s-1.900-.9-3.100-.8c-1.600 0-3 .9-3.800 2.300-1.600 2.800-.4 7 1.200 9.300.8 1.100 1.700 2.400 2.900 2.300 1.200 0 1.600-.7 3-.7s1.800.7 3 .7c1.300 0 2.100-1.100 2.800-2.200.9-1.300 1.300-2.500 1.300-2.600-.1 0-2.400-.9-2.400-3.900ZM14.400 5.800c.6-.8 1.100-1.900 1-3-1 0-2.100.6-2.800 1.400-.6.7-1.200 1.800-1 2.900 1.100.1 2.200-.6 2.800-1.300Z"/></svg>'
PLAY_STORE = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M4 2.600v18.800c0 .4.200.7.500.9L15 12 4.500 1.700c-.3.200-.5.500-.5.900Zm14.300 6.200-3 3.200 3 3.200 3.500-2c.8-.5.800-1.900 0-2.400l-3.500-2ZM5.700 1.100 14.300 11l2.800-2.900L6.700 1.200a1.200 1.200 0 0 0-1-.1Zm0 21.800c.3.100.7.100 1-.1l10.400-6.900-2.800-2.900-8.600 9.900Z"/></svg>'

C = {
    "tr": {
        "desc": "Symbol Interactive, Türkiye’de kurulmuş bağımsız bir oyun stüdyosu. Star Jars Sort Deluxe’ü tarayıcında dene.",
        "h1": "Kutudan oyun çıkar.", "lede": "Symbol Interactive, Türkiye’de kurulmuş bağımsız bir oyun stüdyosu. Oyunlarımızı oyuncak yapar gibi, özenle yapıyoruz.",
        "our_games": "Oyunlarımız", "play_web": "Tarayıcıda oyna", "game_page": "Oyunun sayfası", "age": "13 yaş ve üstü",
        "badges": ["Pil gerekmez", "Türkiye’de yapıldı"], "burst": ("Star Jars<br>yakında!", "Star Jars<br>çıktı!"), "say": "Sonunda! Oyunlar aşağıda.",
        "open": "Ambalajı aç", "shut": "Ambalajı kapat",
        "shelf": "Raftakiler", "alt": "Yıldız Kavanozu", "box_small": f"Sort Deluxe · {GAME['levels']} seviye · {GAME['languages']} dil",
        "game_text": "Renkli yıldızları kavanozlar arasında dök, her kavanozda tek renk kalınca mühürle. Her seviye gerçek bir takımyıldızının bir yıldızını yakar.",
        "soon": ("Yakında App Store ve Google Play’de", "App Store ve Google Play’de"), "soon_short": "Yakında", "store_now": "Şimdi indir",
        "next": "Yandaki paketin içinde ne olduğunu biz de söylemiyoruz: yeni oyunlar üzerinde çalışıyoruz, hazır olduklarında burada olacaklar.",
        "film_label": "Tanıtım videosu", "film_h": "Otuz saniyede Star Jars", "film_p": "Sesi aç, kutunun içindekileri izle.", "film_alt": "Star Jars tanıtım videosu", "film_link": "YouTube’da izle",
        "clips_pause": "Videoları durdur", "clips_play": "Videoları oynat", "parts_label": "İçindekiler · Star Jars Sort Deluxe", "parts_h": "Kutudan neler çıkıyor", "parts_p": "Süre yok, acele yok: kendi hızında oyna.",
        "parts": [
            ("Gerçek takımyıldızlarını yak", f"{GAME['levels']} seviye, {GAME['constellations']} gerçek takımyıldızı: Büyük Ayı’dan Kartal’a, her yıldız gerçek adıyla.", ["map", "solve"], ["Takımyıldızı haritası", "Yıldızlar kavanoza dökülüyor"]),
            ("Her yıldızın kartı", "Uzaklığı, rengi, parlaklığı ve adının anlamı. Her yıldızın gerçek bir hikâyesi var.", ["card"], ["Yıldız kartı"]),
            ("Her takımyıldızına kendi kavanozu", "Bölüm, o takımyıldızına özel çizilmiş bir kavanozla biter. Kartal’ın kanatlı kavanozu gibi.", ["boss"], ["Kartal bölümünün kanatlı kavanozu"]),
            ("Yol boyunca yeni fikirler", "Buzlu, etiketli ve kilitli kavanozlar, joker yıldız, saatli yıldız, hamle sınırı, bağlı yıldızlar, ters ve tek yönlü kavanozlar.", ["clock"], ["Saatli yıldızlı bir seviye"]),
            ("Kendi kuralıyla uzay bölümleri", "Bulutsu, Satürn’ün halkası, Betelgeuse süpernovası, Leonid meteorları, Sombrero Gökadası ve Gliese 581.", ["galaxy"], ["Sombrero Gökadası bölümü"]),
            ("Her gün yeni bir bulmaca", "Günün bulmacası, günlük görevler, seri ödülleri ve kumbara.", ["daily"], ["Günün bulmacası"]),
            ("Yıldızlarını rafına diz", "Topladığın her gök cismi seninle kalır.", ["mystars"], ["Yıldızlarım rafı"]),
        ],
        "all_h": "Herkes oynasın", "all_p": "Renk körü modu: her rengin kendi şekli ve işareti var. Üç yazı boyutu. İnternetsiz oynanır, bulut kaydı isteğe bağlı.", "langs": f"{GAME['languages']} dil",
        "try_label": "Hemen dene", "try_h": "Kutuyu açmadan oyna", "try_p": "Dök, ayır, mühürle. İki bölümü tarayıcında oyna: oyunun gerçek kuralları ve görselleri. İndirme yok, hesap yok.", "try_note": "Süpernova bölümü oyunun ilerleyen kısmından.",
        "play": "Oyna", "demo_alt": "Demonun ilk bölümü: kavanozlarda renkli yıldızlar", "demo_title": "Star Jars demosu", "demo_close": "Kapat",
        "facts_h": "Oyun Değerleri", "facts_for": "Star Jars Sort Deluxe, bir kutu için", "facts": [("Takımyıldızı", GAME["constellations"]), ("Seviye", GAME["levels"]), ("Dil", GAME["languages"]), ("Fiyat", "Ücretsiz*")],
        "facts2": [("Yıldız kartı", GAME["stars"]), ("Uzay bölümü", GAME["space"]), ("Her gün yeni bulmaca", "1")],
        "facts_note": "* Reklam ve uygulama içi satın alma içerir. 13 yaş ve üstü içindir. Neyi neden işlediğimiz gizlilik politikasında yazar.",
        "rules_h": "Nasıl oyun yapıyoruz",
        "rules": [("Önce oynarız", "Kararı kâğıt üstünde değil, oynayarak veririz. Tutmayan fikri cilalamak yerine bırakırız."),
                  ("Her oyun kendine benzer", "Her oyunun görünüşü, sesi ve kuralları o oyun için yapılır. İki oyunumuz yan yana geldiğinde kardeş gibi durmaz."),
                  ("Ayrıntıdan vazgeçmeyiz", "Bir dokunuşun hissini, bir animasyonun süresini, bir bilginin doğruluğunu, kimse fark etmeyecek olsa da düzeltiriz."),
                  ("Çıkınca bitmez", "Yayın başlangıçtır. Oyunlarımıza düzenli olarak yeni bölüm ve yeni kural eklemeyi sürdürürüz.")],
        "maker_h": "Üretici", "maker_p": "Symbol Interactive 2026’da kuruldu. Oyunlarımızı tasarlıyor, yazıyor, çiziyor ve yayımlıyoruz; büyük bir ekip değiliz, oyunun her ayrıntısına dokunuyoruz.",
        "maker_more": "Stüdyoyu tanı", "maker_rows": [("Üretici", "Symbol Interactive"), ("Adres", "Aydın, Türkiye")], "write": "Bize yaz",
    },
    "en": {
        "desc": "Symbol Interactive is an independent game studio from Türkiye. Play Star Jars Sort Deluxe in your browser.",
        "h1": "There’s a game in this box.", "lede": "Symbol Interactive is an independent game studio founded in Türkiye. We make games the way you’d make a good toy: with care.",
        "our_games": "Our games", "play_web": "Play in your browser", "game_page": "The game’s page", "age": "Ages 13 and up",
        "badges": ["No batteries needed", "Made in Türkiye"], "burst": ("Star Jars<br>soon!", "Star Jars<br>is out!"), "say": "At last! The games are below.",
        "open": "Open the packaging", "shut": "Close the packaging",
        "shelf": "On the shelf", "alt": "A calm sorting puzzle", "box_small": f"Sort Deluxe · {GAME['levels']} levels · {GAME['languages']} languages",
        "game_text": "Pour colourful stars between jars until every jar holds a single colour, then seal it. Every level lights a star of a real constellation.",
        "soon": ("Coming soon to the App Store and Google Play", "On the App Store and Google Play"), "soon_short": "Coming soon", "store_now": "Download now",
        "next": "We’re not saying what’s in the other box either: more games are in development, and they’ll appear here when they’re ready.",
        "film_label": "The trailer", "film_h": "Star Jars in thirty seconds", "film_p": "Turn the sound on and see what’s in the box.", "film_alt": "Star Jars trailer", "film_link": "Watch on YouTube",
        "clips_pause": "Pause the clips", "clips_play": "Play the clips", "parts_label": "Contents · Star Jars Sort Deluxe", "parts_h": "What’s in the box", "parts_p": "No timers, no rush: play at your own pace.",
        "parts": [
            ("Light up real constellations", f"{GAME['levels']} levels across {GAME['constellations']} real constellations, from the Great Bear to the Eagle, every star by its real name.", ["map", "solve"], ["The constellation map", "Stars pouring into a jar"]),
            ("A card for every star", "Its distance, colour, brightness and what its name means. Every star has a true story.", ["card"], ["A star card"]),
            ("A jar for every constellation", "Each chapter ends with a jar drawn for its constellation, like the Eagle’s winged jar.", ["boss"], ["The Eagle chapter’s winged jar"]),
            ("New ideas along the way", "Icy, labelled and locked jars, joker stars, clock stars, move limits, bound stars, upside-down and one-way jars.", ["clock"], ["A level with a clock star"]),
            ("Space chapters with their own rules", "A nebula, Saturn’s ring, the Betelgeuse supernova, the Leonid meteors, the Sombrero Galaxy and Gliese 581.", ["galaxy"], ["The Sombrero Galaxy chapter"]),
            ("A new puzzle every day", "A daily puzzle, daily quests, streak rewards and a piggy bank.", ["daily"], ["The daily puzzle"]),
            ("Fill your shelf of stars", "Every sky object you win stays with you.", ["mystars"], ["The shelf of stars"]),
        ],
        "all_h": "Everyone plays", "all_p": "Colour-blind mode: every colour has its own shape and mark. Three text sizes. Plays offline; cloud save is optional.", "langs": f"{GAME['languages']} languages",
        "try_label": "Try it now", "try_h": "Play before you open it", "try_p": "Pour, sort, seal. Play two boards in your browser, with the game’s real rules and art. No download, no account.", "try_note": "The supernova chapter comes from later in the game.",
        "play": "Play", "demo_alt": "The demo’s first board: colourful stars in jars", "demo_title": "Star Jars demo", "demo_close": "Close",
        "facts_h": "Game Facts", "facts_for": "Star Jars Sort Deluxe, per box", "facts": [("Constellations", GAME["constellations"]), ("Levels", GAME["levels"]), ("Languages", GAME["languages"]), ("Price", "Free*")],
        "facts2": [("Star cards", GAME["stars"]), ("Space chapters", GAME["space"]), ("New puzzle every day", "1")],
        "facts_note": "* Contains ads and in-app purchases. For ages 13 and up. What we process and why is in the privacy policy.",
        "rules_h": "How we make games",
        "rules": [("We play first", "We decide by playing, not on paper. An idea that doesn’t work gets dropped, not polished."),
                  ("Every game looks like itself", "Each game’s look, sound and rules are made for that game. Put two of our games side by side and they won’t look like siblings."),
                  ("We don’t give up on details", "The feel of a tap, the length of an animation, the accuracy of a fact: we fix them even when nobody would notice."),
                  ("Release isn’t the end", "Release is the start. We keep adding new chapters and new rules to our games.")],
        "maker_h": "Made by", "maker_p": "Symbol Interactive was founded in 2026. We design, write, draw and publish our games ourselves; we are not a big team, and we touch every detail of every game.",
        "maker_more": "About the studio", "maker_rows": [("Made by", "Symbol Interactive"), ("Address", "Aydın, Türkiye")], "write": "Write to us",
    },
}
LANGS = [("tr", "Türkçe"), ("en", "English"), ("es", "Español"), ("pt", "Português"), ("de", "Deutsch"), ("fr", "Français"), ("it", "Italiano"), ("ru", "Русский"), ("id", "Bahasa Indonesia"), ("ja", "日本語"), ("ko", "한국어"), ("zh-Hans", "简体中文"), ("ar", "العربية")]


def live_i(lang):
    return 1 if STORES["live"] else 0


def store_buttons(lang):
    """Pills until launch day; real links once STORES["live"] is set."""
    c = C[lang]
    small = c["store_now"] if STORES["live"] else c["soon_short"]
    def one(icon, name, url):
        inner = f'{icon}<span><small>{small}</small>{name}</span>'
        return f'<a class="store" href="{url}">{inner}</a>' if STORES["live"] else f'<div class="store">{inner}</div>'
    return one(APPLE, "App Store", STORES["ios"]) + one(PLAY_STORE, "Google Play", STORES["android"])


def blister(lang, inside, say_style=""):
    c = C[lang]
    return (f'<button class="blister" id="blister" type="button" aria-label="{c["open"]}" data-open="{c["open"]}" data-shut="{c["shut"]}">{inside}<span class="bubble"></span></button>'
            f'<div class="say" aria-hidden="true"{say_style}>{c["say"]}</div>')


def next_box():
    """The second box on the shelf: wrapped until NEXT_GAME is set, then it wears the game's name."""
    if not NEXT_GAME:
        return '<div class="box3d small wrapped" aria-hidden="true"><div class="box"><div class="bt"></div><div class="bs"><span>?</span></div><div class="bf"><b>?</b></div></div></div>'
    name = esc(NEXT_GAME["name"])
    return f'<div class="box3d small opened" aria-hidden="true"><div class="box"><div class="bt"></div><div class="bs"><span>{name}</span></div><div class="bf"><b>{name}</b></div></div></div>'


def next_line(lang):
    if not NEXT_GAME:
        return C[lang]["next"]
    n = NEXT_GAME
    steam = f' · <a href="{n["steam"]}" rel="noopener">{NEXT_STEAM[lang]}</a>' if n.get("steam") else ""
    title = f'<a href="{n["url"]}">{esc(n["name"])}</a>' if n.get("url") else f'<b>{esc(n["name"])}</b>'
    return f'{NEXT_SOON[lang]}: {title}. {esc(n[lang])}{steam}'


def shelf(lang, tag="h2", title=None, lede="", play=None):
    c = C[lang]
    play = play or u("starjars", lang) + "#dene"
    intro = f'<p class="lede">{lede}</p>' if lede else ""
    sub = "h2" if tag == "h1" else "h3"
    return f'''<section class="shelf" id="oyunlar" aria-labelledby="shelf-h">
  <{tag} id="shelf-h">{title or c["shelf"]}</{tag}>{intro}
  <div class="onshelf">
    <div class="box3d" aria-hidden="true"><div class="box">
      <div class="bt"></div>
      <div class="bs"><span>STAR JARS · SYMBOL INTERACTIVE</span></div>
      <div class="bf"><div class="bfh">{logo()}<b>13+</b></div><div class="bft"><p class="bftitle">Star Jars</p><small>{c["box_small"]}</small></div><img src="/img/sj/{lang}-board.jpg" width="560" height="1213" alt="" loading="lazy"></div>
    </div></div>
    {next_box()}
    <article class="info" aria-labelledby="sj">
      <span class="label">{c["alt"]}</span>
      <{sub} id="sj">Star Jars Sort Deluxe</{sub}>
      <p>{c["game_text"]}</p>
      <p class="soon">{c["soon"][live_i(lang)]}</p>
      <div class="actions"><a class="btn" href="{play}">{c["play_web"]}</a><a class="btn line" href="{u("starjars", lang)}">{c["game_page"]}</a></div>
      <p class="nextgame">{next_line(lang)}</p>
    </article>
  </div>
  <div class="plank" aria-hidden="true"></div>
</section>'''


def media(lang, name, alt, cls=""):
    """Clips play only while on screen (site.js); stills are lazy."""
    posters = {"map": "map", "solve": "clip-solve", "card": "clip-card"}
    if name in posters:
        return f'<div class="shot {cls}"><video class="auto" src="/media/{lang}-{name}.mp4" poster="/img/sj/{lang}-{posters[name]}.jpg" width="460" height="996" muted loop playsinline preload="none" aria-label="{alt}"></video></div>'
    return f'<div class="shot {cls}"><img src="/img/sj/{lang}-{name}.jpg" width="560" height="1100" alt="{alt}" loading="lazy"></div>'


def parts(lang, night=False):
    c = C[lang]
    tiles = ""
    for i, (title, text, names, alts) in enumerate(c["parts"]):
        letter = "ABCDEFG"[i]
        wide = " wide" if i == 0 else ""
        shots = "".join(media(lang, n, a, "s2" if j else "") for j, (n, a) in enumerate(zip(names, alts)))
        tiles += f'<article class="part{wide}"><div class="tx"><b class="let" aria-hidden="true">{letter}</b><h3>{title}</h3><p>{text}</p></div>{shots}</article>'
    names = "".join(f'<li lang="{code}"{" dir=" + chr(34) + "rtl" + chr(34) if code == "ar" else ""}>{n}</li>' for code, n in LANGS)
    tiles += f'<article class="part all"><div class="tx"><b class="let" aria-hidden="true">H</b><h3>{c["all_h"]}</h3><p>{c["all_p"]}</p><ul class="langs" aria-label="{c["langs"]}">{names}</ul></div></article>'
    return f'''<section class="inbox{" night" if night else ""}" id="ozellikler" aria-labelledby="parts-h">
  <div class="sec-head"><div><span class="label">{c["parts_label"]}</span><h2 id="parts-h">{c["parts_h"]}</h2></div><div class="sec-side"><p>{c["parts_p"]}</p><button class="clips-toggle" id="clips-toggle" type="button" hidden data-pause="{c["clips_pause"]}" data-play="{c["clips_play"]}">{c["clips_pause"]}</button></div></div>
  <div class="parts">{tiles}</div>
</section>'''


def facts_label(lang):
    c = C[lang]
    rows = "".join(f"<dt>{k}</dt><dd>{v}</dd>" for k, v in c["facts"][:-1])
    k, v = c["facts"][-1]
    rows += f'<dt class="gap">{k}</dt><dd class="gap">{v}</dd>' + "".join(f"<dt>{k}</dt><dd>{v}</dd>" for k, v in c["facts2"])
    return f'<aside class="facts" aria-labelledby="facts-h"><h3 id="facts-h">{c["facts_h"]}</h3><p class="for">{c["facts_for"]}</p><dl>{rows}</dl><p>{c["facts_note"]}</p></aside>'


def demo_dialog(lang):
    c = C[lang]
    return f'<dialog class="demo-box" id="demo-box" aria-label="{c["demo_title"]}"><div class="demo-bar"><span>{c["demo_title"]}</span><button type="button" id="demo-close">{c["demo_close"]}</button></div><div class="demo-frame" id="demo-frame"></div></dialog>'


def demo_block(lang, gold=False):
    """The real demo. Nothing loads until asked; without JavaScript the button is a plain link to it."""
    c = C[lang]
    return f'''<section class="back{" gold" if gold else ""}" id="dene" aria-labelledby="try-h">
  <div>
    <span class="label">{c["try_label"]}</span>
    <h2 id="try-h">{c["try_h"]}</h2>
    <p class="say2">{c["try_p"]}</p>
    <small>{c["try_note"]}</small>
  </div>
  <div class="devwrap"><div class="device" id="device"><img src="/img/{lang}-demo.jpg" width="488" height="1055" alt="{c["demo_alt"]}" loading="lazy"><a class="btn gold go" href="/demo/starjars.html#web-{lang}" data-demo data-title="{c["demo_title"]}">{PLAY_ICON}{c["play"]}</a></div><button class="demo-stop" id="demo-stop" type="button" hidden>{c["demo_close"]}</button></div>
  {facts_label(lang)}
</section>'''


def film(lang, dark=False):
    """The trailer comes from our own server: the privacy policy promises nothing loads from elsewhere. Nothing downloads until play is pressed."""
    c = C[lang]
    return f'''<section class="film{" dark" if dark else ""}" id="tanitim" aria-labelledby="film-h">
  <div>
    <span class="label">{c["film_label"]}</span>
    <h2 id="film-h">{c["film_h"]}</h2>
    <p>{c["film_p"]}</p>
    <p class="filmlink"><a href="{PROMO[lang]}" rel="noopener">{c["film_link"]}</a></p>
  </div>
  <div class="device film-d"><video controls playsinline preload="none" poster="/img/sj/{lang}-promo.jpg" width="720" height="1280" aria-label="{c["film_alt"]}"><source src="/media/{lang}-promo.mp4" type="video/mp4"></video></div>
</section>'''


def rules(lang):
    c = C[lang]
    items = "".join(f"<li>{pip_die(i + 1)}<h3>{h}</h3><p>{p}</p></li>" for i, (h, p) in enumerate(c["rules"]))
    return f'<section class="howto" id="kurallar" aria-labelledby="rules-h"><h2 id="rules-h">{c["rules_h"]}</h2><ol>{items}</ol></section>'


def maker(lang):
    c = C[lang]
    rows = "".join(f"<span>{k}: {v}</span>" for k, v in c["maker_rows"])
    return f'''<section class="maker" id="studyo" aria-labelledby="maker-h">
  <div><h2 id="maker-h">{c["maker_h"]}</h2><p>{c["maker_p"]}</p><p class="more-link"><a href="{u("about", lang)}">{c["maker_more"]}</a> · <a href="{u("makingof", lang)}">{T[lang]["making"]}</a></p></div>
  <div class="spec">{rows}<span>{c["write"]}: <a href="mailto:{MAIL}">{MAIL}</a></span></div>
</section>'''


ORG = {"@context": "https://schema.org", "@type": "Organization", "name": "Symbol Interactive", "url": SITE + "/", "logo": SITE + "/img/apple-touch-icon.png", "email": MAIL,
       "foundingDate": "2026", "address": {"@type": "PostalAddress", "addressLocality": "Aydın", "addressCountry": "TR"}}


def home_page(lang):
    c = C[lang]
    other = u("home", "en" if lang == "tr" else "tr")
    badges = "".join(f'<span class="note">{b}</span>' for b in c["badges"])
    html = f'''{head(lang, "Symbol Interactive", c["desc"], "home", ld=ORG)}
<body>
<a class="skip" href="#h">{T[lang]["skip"]}</a>
{float_bar(lang, "home", other)}
<main id="main">
<section class="peg" aria-labelledby="h">
  <div class="pack">
    <div class="hook" aria-hidden="true"></div>
    <div class="tab" aria-hidden="true"><div class="slot"></div></div>
    <div class="card">
      {hero_bar(lang, "home", other)}
      <div class="front">
        <div>
          <h1 id="h" tabindex="-1">{c["h1"]}</h1>
          <p class="lede">{c["lede"]}</p>
          <div class="actions"><a class="btn" href="#oyunlar">{c["our_games"]}</a><a class="btn line" href="#dene">{c["play_web"]}</a></div>
          <div class="badges"><span class="age" aria-label="{c["age"]}">13+</span>{badges}</div>
        </div>
        <div class="blisterwrap">
          <div class="burst" aria-hidden="true"><span>{c["burst"][live_i(lang)]}</span></div>
          {blister(lang, zar())}
        </div>
      </div>
      <div class="code" aria-hidden="true"><i></i><span>TÜRKİYE · 2026</span></div>
    </div>
  </div>
</section>
{shelf(lang, play="#dene")}
{film(lang)}
{parts(lang)}
{demo_block(lang)}
{rules(lang)}
{maker(lang)}
</main>
{demo_dialog(lang)}
{footer(lang, other)}
<script src="/site.js" defer></script>
</body>
</html>
'''
    write(PAGES["home"][lang], html)


# ---------------------------------------------------------------- games, about, press

GAMES_TOP = {"tr": ("Oyunlar", ("Şu an yayına hazırlanan bir oyunumuz var; yenileri üzerinde çalışıyoruz.", "Bir oyunumuz yayında; yenileri üzerinde çalışıyoruz.")),
             "en": ("Games", ("One game is getting ready for release; more are in development.", "One game is out; more are in development."))}
GAME_ROWS = {"tr": [("Tür", "Sıralama bulmacası"), ("Platformlar", "iOS ve Android"), ("Diller", f"{GAME['languages']} dil"), ("Hedef kitle", "13 yaş ve üzeri")],
             "en": [("Genre", "Sorting puzzle"), ("Platforms", "iOS and Android"), ("Languages", GAME["languages"]), ("Audience", "Ages 13 and up")]}
HELP_LINKS = {"tr": ("Yardım ve yasal", [("support", "Destek"), ("privacy", "Gizlilik politikası"), ("terms", "Kullanım koşulları"), ("delete", "Hesap silme")]),
              "en": ("Help and legal", [("support", "Support"), ("privacy", "Privacy policy"), ("terms", "Terms of use"), ("delete", "Delete account")])}


def more_links(lang):
    title, links = HELP_LINKS[lang]
    items = "".join(f'<li><a href="{u(k, lang)}">{label}</a></li>' for k, label in links)
    return f'<section class="more" aria-labelledby="more-h"><h2 id="more-h">{title}</h2><ul>{items}</ul></section>'


def games_body(lang):
    h, lede = GAMES_TOP[lang]
    rows = "".join(f"<span>{k}: {v}</span>" for k, v in GAME_ROWS[lang])
    return f'''{shelf(lang, "h1", h, lede[live_i(lang)])}
<div class="gamespec"><div class="spec">{rows}<span>{C[lang]["soon"][live_i(lang)]}</span></div></div>
{more_links(lang)}'''


ABOUT = {
    "tr": {"h1": "Hakkımızda", "lede": "Symbol Interactive, özenle yapılmış, oynayanın kendini iyi hissettiği oyunlar yapan bağımsız bir oyun stüdyosu.",
           "vision_h": "Vizyonumuz", "vision": "Çoğu oyun dikkatini çekmek için bağırıyor. Biz tersini deniyoruz: ilk dokunuşta anlaşılan, her yeni bölümde yeni bir fikir getiren oyunlar. Büyük bir katalog yerine, üzerinde çalışmayı sürdürdüğümüz birkaç oyun.",
           "who_h": "Kim", "who": f"Symbol Interactive 2026’da Türkiye’de kuruldu. Bir şirket unvanı değil, oyunlarımızı yayımladığımız addır. Oyunlarımızdaki kişisel verilerin sorumlusu <a href=\"{u('privacy', 'tr')}\">gizlilik politikasında</a> yazar.",
           "rows": [("Kuruluş", "2026"), ("Adres", "Aydın, Türkiye")], "games": "Oyunlar", "more": "yenileri geliştiriliyor", "contact": "İletişim"},
    "en": {"h1": "About", "lede": "Symbol Interactive is an independent game studio making games with care, games that leave you feeling good.",
           "vision_h": "Our vision", "vision": "Most games shout for your attention. We try the opposite: games you understand at the first touch, with a new idea in every new chapter. A few games we keep working on, rather than a big catalogue.",
           "who_h": "Who", "who": f"Symbol Interactive was founded in Türkiye in 2026. It is not a company name but the name under which our games are published. The controller of the personal data in our games is named in the <a href=\"{u('privacy', 'en')}\">privacy policy</a>.",
           "rows": [("Founded", "2026"), ("Address", "Aydın, Türkiye")], "games": "Games", "more": "more in development", "contact": "Contact"},
}


def about_body(lang):
    a = ABOUT[lang]
    rows = "".join(f"<span>{k}: {v}</span>" for k, v in a["rows"])
    return f'''<div class="reading"><div class="wrap studio-grid">
<article class="prose">
<h1>{a["h1"]}</h1>
<p class="lede">{a["lede"]}</p>
<h2>{a["vision_h"]}</h2>
<p>{a["vision"]}</p>
<h2>{a["who_h"]}</h2>
<p>{a["who"]}</p>
<p class="more-link"><a href="{u("makingof", lang)}">{T[lang]["making"]}</a></p>
</article>
<aside class="studio-side">{zar()}
<div class="spec">{rows}<span>{a["games"]}: <a href="{u("starjars", lang)}">Star Jars Sort Deluxe</a> (iOS, Android); {a["more"]}</span><span>{a["contact"]}: <a href="mailto:{MAIL}">{MAIL}</a></span></div>
</aside>
</div></div>
{rules(lang)}'''


PRESS = {
    "tr": {"h1": "Basın kiti", "lede": "Oyunlarımız hakkında yazacaksan ihtiyacın olan her şey burada. Haber ve inceleme yazılarında bu görselleri kullanabilirsin.",
           "zip": "Hepsini indir", "zip_note": "logolar, ikon, ekran görüntüleri", "logos": "Logo", "logo_y": "Sarı zeminde", "logo_k": "Siyah zeminde", "logo_svg": "Vektör (SVG)", "icon": "Star Jars ikonu",
           "video": "Tanıtım videosu", "video_tr": "Türkçe", "video_en": "İngilizce", "yt": "YouTube", "mp4": "MP4 dosyası",
           "sheet": "Oyun bilgileri", "desc_h": "Kısa tanıtım", "desc": "Star Jars Sort Deluxe, sakin bir renk sıralama bulmacası: renkli yıldızları kavanozlar arasında dök, her kavanozda tek renk kalınca mühürle. Her seviye gerçek bir takımyıldızının bir yıldızını yakar.",
           "rows": [("Oyun", "Star Jars Sort Deluxe (Yıldız Kavanozu)"), ("Geliştirici", "Symbol Interactive"), ("Adres", "Aydın, Türkiye"), ("Tür", "Sıralama bulmacası"), ("Platformlar", "iOS ve Android"),
                    ("İçerik", f"{GAME['levels']} seviye, {GAME['constellations']} gerçek takımyıldızı"), ("Diller", f"{GAME['languages']} dil"), ("Fiyat", "Ücretsiz; reklam ve uygulama içi satın alma içerir")],
           "status": "Durum", "write": "Basın için yaz"},
    "en": {"h1": "Press kit", "lede": "Writing about our games? Everything you need is here. You can use these images in news and reviews.",
           "zip": "Download everything", "zip_note": "logos, icon, screenshots", "logos": "Logo", "logo_y": "On yellow", "logo_k": "On black", "logo_svg": "Vector (SVG)", "icon": "Star Jars icon",
           "video": "Trailer", "video_tr": "Turkish", "video_en": "English", "yt": "YouTube", "mp4": "MP4 file",
           "sheet": "Game facts", "desc_h": "Short description", "desc": "Star Jars Sort Deluxe is a calm colour sort puzzle: pour colourful stars between jars until every jar holds a single colour, then seal it. Every level lights a star of a real constellation.",
           "rows": [("Game", "Star Jars Sort Deluxe"), ("Developer", "Symbol Interactive"), ("Address", "Aydın, Türkiye"), ("Genre", "Sorting puzzle"), ("Platforms", "iOS and Android"),
                    ("Content", f"{GAME['levels']} levels across {GAME['constellations']} real constellations"), ("Languages", GAME["languages"]), ("Price", "Free; contains ads and in-app purchases")],
           "status": "Status", "write": "Press contact"},
}


def press_body(lang):
    p = PRESS[lang]
    zip_path = ROOT / "press" / "symbol-interactive-press-kit.zip"
    size = f" · {zip_path.stat().st_size / 1048576:.0f} MB" if zip_path.exists() else ""
    rows = "".join(f"<dt>{k}</dt><dd>{v}</dd>" for k, v in p["rows"]) + f'<dt>{p["status"]}</dt><dd>{C[lang]["soon"][live_i(lang)]}</dd>' + f'<dt>{p["write"]}</dt><dd><a href="mailto:{PRESS_MAIL}">{PRESS_MAIL}</a></dd>'
    return f'''<div class="doc single press">
<article class="prose">
<h1>{p["h1"]}</h1>
<p class="lede">{p["lede"]}</p>
<p><a class="btn" href="/press/symbol-interactive-press-kit.zip">{p["zip"]}</a><span class="zipnote">{p["zip_note"]}{size}</span></p>
<h2>{p["logos"]}</h2>
<div class="kit">
  <a class="tile y" href="/press/symbol-interactive-yellow.png"><img src="/img/logo-ink.svg" width="{LOGO_W}" height="{LOGO_H}" alt=""><span>{p["logo_y"]} (PNG)</span></a>
  <a class="tile k" href="/press/symbol-interactive-black.png"><img src="/img/logo-white.svg" width="{LOGO_W}" height="{LOGO_H}" alt=""><span>{p["logo_k"]} (PNG)</span></a>
  <a class="tile" href="/img/logo-ink.svg"><img src="/img/logo-ink.svg" width="{LOGO_W}" height="{LOGO_H}" alt=""><span>{p["logo_svg"]}</span></a>
  <a class="tile sj" href="/press/star-jars-icon.png"><img class="ic" src="/img/sj/icon.jpg" width="256" height="256" alt=""><span>{p["icon"]} (PNG)</span></a>
</div>
<h2>{p["video"]}</h2>
<ul class="vids"><li><strong>{p["video_tr"]}:</strong> <a href="/media/tr-promo.mp4">{p["mp4"]}</a> · <a href="{PROMO["tr"]}" rel="noopener">{p["yt"]}</a></li><li><strong>{p["video_en"]}:</strong> <a href="/media/en-promo.mp4">{p["mp4"]}</a> · <a href="{PROMO["en"]}" rel="noopener">{p["yt"]}</a></li></ul>
<h2>{p["desc_h"]}</h2>
<p>{p["desc"]}</p>
<h2>{p["sheet"]}</h2>
<dl class="sheet">{rows}</dl>
</article>
</div>'''


# ---------------------------------------------------------------- support

SUPPORT = {
    "tr": f'''<h1>Destek</h1>
<p class="lede">Bir sorun mu var, bir önerin mi? {mailto()} adresine yaz.</p>
<p>Oyunun adını, telefonunun modelini, oyunun Ayarlar ekranında görünen sürüm numarasını ve ne olduğunu kısaca anlatırsan daha çabuk yardım edebiliriz.</p>
<h2>İlerlemem nerede saklanıyor?</h2>
<p>Telefonunda. 0.63.0 sürümünden itibaren (test sürümleri dahil) ayrıca bulut kaydında: oyun ilk açılışta senin için anonim bir hesap açar ve ilerlemeni ona kaydeder. Ayarlar → Bulut kaydı'ndan Apple ya da Google hesabını bağlarsan ilerlemen yeni telefonuna da gelir. Daha eski sürümlerde bulut kaydı yoktur; oyunu silersen ilerlemen de silinir.</p>
<h2>Satın aldığım bir şey görünmüyor</h2>
<p>Reklamsız gibi kalıcı satın almalar, aynı App Store ya da Google Play hesabıyla Ayarlar'daki <strong>Satın alımları geri yükle</strong>'ye dokununca geri gelir. Gelmezse bize yaz; satın alma tarihini ve mağazanın gönderdiği makbuzu eklemen yeterli.</p>
<h2>Para iadesi</h2>
<p>Ödemeleri mağazalar alır, iadeyi de onlar yapar: App Store için <a href="https://reportaproblem.apple.com">reportaproblem.apple.com</a>, Google Play için <a href="https://support.google.com/googleplay/answer/2479637">Google Play iade sayfası</a>. Ayrıntılar <a href="{u("terms", "tr")}">kullanım koşullarında</a>.</p>
<h2>Reklam ve gizlilik tercihlerimi değiştirmek istiyorum</h2>
<p>İzin sorulan ülkelerde oyunun Ayarlar ekranındaki <strong>Gizlilik seçenekleri</strong> satırından seçimini istediğin an değiştirebilirsin. iOS'ta Ayarlar → Gizlilik ve Güvenlik → Takip'ten, Android'de telefon ayarlarının reklamlar bölümünden de reklam izinlerini yönetebilirsin. Ayrıntılar <a href="{u("privacy", "tr")}">gizlilik politikasında</a>.</p>
<h2>Hesabımı ve verilerimi silmek istiyorum</h2>
<p>Hesabını ve bulut kaydını oyunun içinden silebilirsin: Ayarlar → Bulut kaydı → Hesabı sil. Oyunu açamıyorsan bize yaz. Neyin silinip neyin kaldığı <a href="{u("delete", "tr")}">hesap silme sayfasında</a>.</p>
<h2>Bir hata buldum ya da bir önerim var</h2>
<p>Çok iyi! {mailto("Star Jars")} adresine yaz; ekran görüntüsü eklersen daha da iyi.</p>''',
    "en": f'''<h1>Support</h1>
<p class="lede">Something wrong, or an idea to share? Write to {mailto()}.</p>
<p>Telling us the game, your phone model, the version number shown in the game's Settings and what happened helps us help you sooner.</p>
<h2>Where is my progress saved?</h2>
<p>On your phone. From version 0.63.0 (test versions included) also in your cloud save: on first launch the game creates an anonymous account for you and saves your progress to it. Link your Apple or Google account in Settings → Cloud save, and your progress comes with you to a new phone. Earlier versions have no cloud save; deleting the game deletes your progress.</p>
<h2>Something I bought is missing</h2>
<p>Permanent purchases, such as Remove Ads, come back when you tap <strong>Restore purchases</strong> in Settings with the same App Store or Google Play account. If one doesn't, write to us with the purchase date and the receipt the store sent you.</p>
<h2>Refunds</h2>
<p>The stores take the payments and handle refunds: <a href="https://reportaproblem.apple.com">reportaproblem.apple.com</a> for the App Store, and <a href="https://support.google.com/googleplay/answer/2479637">Google Play's refund page</a> for Google Play. The details are in the <a href="{u("terms", "en")}">terms of use</a>.</p>
<h2>Changing my ad and privacy choices</h2>
<p>In countries where the game asks for consent, the <strong>Privacy options</strong> row in the game's Settings lets you change your choice at any time. You can also manage ad permissions in iOS Settings → Privacy &amp; Security → Tracking, or in the ads section of your Android phone's settings. The details are in the <a href="{u("privacy", "en")}">privacy policy</a>.</p>
<h2>Deleting my account and data</h2>
<p>You can delete your account and cloud save in the game: Settings → Cloud save → Delete account. If you can't open the game, write to us. What is deleted and what remains is on the <a href="{u("delete", "en")}">account deletion page</a>.</p>
<h2>I found a bug, or I have an idea</h2>
<p>Great! Write to {mailto("Star Jars")}; a screenshot helps a lot.</p>''',
}

# ---------------------------------------------------------------- privacy policy (decisions memo D1–D15)

PRIVACY_SUMMARY = {
    "tr": ("Kısaca", [
        "Oynamak için adını, e-postanı ya da telefon numaranı istemeyiz; oyun senin için anonim bir hesap açar.",
        "İlerlemen telefonunda ve Unity Gaming Services'teki bulut kaydında durur. Hesabını istediğin an oyunun içinden silebilirsin.",
        "1.4.0'dan itibaren Google Firebase Analytics kullanmıyoruz. Oyunu dengelemek için kimliksiz, günlük toplam sayılar tutarız; Ayarlar'dan kapatabilirsin. Türkiye'de, Avrupa Ekonomik Alanı'nda, Birleşik Krallık'ta ve İsviçre'de kişiselleştirilmiş reklam yalnızca izin verirsen çalışır.",
        "Izin yaşının altındaysan (Türkiye'de 18; AEA'da ve Birleşik Krallık'ta ülkene göre 13 ile 16 arası, örneğin Birleşik Krallık'ta 13, Fransa'da 15, Almanya'da 16; diğer ülkelerde 16) izin sorulmaz; kişiselleştirilmiş reklam kapalı kalır.",
        "Satın almaları Apple ve Google yönetir; kart bilgilerini hiç görmeyiz. Bilgilerini para karşılığında satmayız.",
        "0.56.0 ve önceki test sürümleri hiçbir kişisel veri toplamaz; 0.62.0'dan itibaren test sürümleri de bu politikaya tabidir."]),
    "en": ("In short", [
        "We never ask for your name, email or phone number to play; the game creates an anonymous account for you.",
        "Your progress is kept on your phone and in a cloud save on Unity Gaming Services. You can delete your account in the game at any time.",
        "From 1.4.0 we no longer use Google Firebase Analytics. To balance the game we keep anonymous daily totals, which you can turn off in Settings. In Türkiye, the European Economic Area, the UK and Switzerland, personalised ads run only if you allow them.",
        "If you are under the age of consent (18 in Türkiye; in the EEA and the UK your country's own, between 13 and 16, for example 13 in the UK, 15 in France, 16 in Germany; 16 elsewhere), you are not asked for consent; personalised ads stay off.",
        "Apple and Google handle purchases; we never see your card details. We don't sell your information for money.",
        "Test versions 0.56.0 and earlier collect no personal data; from 0.62.0, test versions follow this policy too."]),
}

PRIVACY = {
    "tr": [
        ("kapsam", "Bu politika neyi kapsar", f'''
<p>Bu politika, Symbol Interactive'in mobil oyunu <strong>Star Jars Sort Deluxe</strong>'ı (Türkçede Yıldız Kavanozu) iOS ve Android'de <strong>0.62.0 sürümünden itibaren (test sürümleri dahil)</strong> kapsar: hangi bilgileri neden işlediğimizi, kimlerin aldığını, ne kadar saklandığını ve haklarını anlatır. 6698 sayılı Kişisel Verilerin Korunması Kanunu (KVKK) kapsamındaki aydınlatma metnimiz ve Avrupa'daki oyuncular için GDPR'ın istediği bilgilendirme budur. Yeni bir oyun yayımladığımızda onun bilgilerini de bu sayfaya ekleriz.</p>
<p><strong>Test sürümleri.</strong> 0.56.0 ve önceki test sürümleri analitik, reklam, hesap ya da bulut kaydı içermez ve bizim için hiçbir kişisel veri toplamaz; ilerleme yalnızca telefonda kalır. 0.62.0'dan itibaren test sürümleri bu politikada anlatılan analitiği (iznine bağlı), çökme raporlarını ve reklamları içerir; bulut kaydı ve hesap bağlama 0.63.0 ile gelir. Bir teste katılırsan seni davet etmek için e-posta adresini kullanırız. Apple ve Google, TestFlight ya da Google Play üzerinden gönderdiğin geri bildirimleri ve test sürümünün çökme raporlarını bize iletebilir; bunları yalnızca hataları düzeltmek için kullanırız.</p>
<p id="site"><strong>Bu site.</strong> symbolinteractive.com.tr, sitenin kullanımını ve reklamlarımızın sonuçlarını ölçmek için Google Tag Manager kullanır; ancak yalnızca sayfanın altındaki bantta <strong>Kabul et</strong>e basarsan. Kabul edene kadar Google'dan hiçbir betik yüklenmez ve çerez yazılmaz; reddetmek kabul etmek kadar kolaydır ve seçimin yalnızca bu cihazda saklanır. Kabul edersen Google, ziyaretinle ilgili bilgileri (ziyaret edilen sayfalar, cihaz ve tarayıcı bilgisi, IP adresinden yaklaşık konum) çerezlerle işleyebilir; hukuki sebep açık rızandır (KVKK m. 5/1, GDPR m. 6/1-a) ve Google LLC'ye ABD'ye aktarım bu rızaya ve AB-ABD Veri Gizliliği Çerçevesi'ne dayanır. Seçimini sayfanın altındaki <strong>Çerez tercihleri</strong> bağlantısından istediğin an değiştirebilirsin. Yazı tipleri sitenin kendisinden yüklenir. Site GitHub Pages'te barındırılır; GitHub, sayfaları sunarken IP adresini kendi kayıtlarında işleyebilir (<a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement">GitHub Gizlilik Bildirimi</a>).</p>'''),
        ("sorumlu", "Veri sorumlusu ve iletişim", f'''
<p>Veri sorumlusu <strong>{CONTROLLER}</strong>'dir: Symbol Interactive adıyla oyun geliştiren bireysel geliştirici, Aydın, Türkiye.</p>
<p>Her soru ve istek için: {mailto(to=PRIVACY_MAIL)}. Yazılı başvuru yapmak istersen posta adresimizi e-postayla isteyebilirsin.</p>'''),
        ("bilgiler", "Hangi bilgileri, neden işliyoruz", f'''
<p>Bilgiler oyun çalışırken, oyunun ve içindeki hizmet sağlayıcı kütüphanelerinin (SDK) yardımıyla otomatik olarak toplanır; bize e-posta yazarsan e-postayla. Hangi bilginin hangi ülkede hangi izinle işlendiği <a href="#hukuki-sebepler">hukuki sebepler</a> ve <a href="#izinler">izinler</a> bölümlerinde.</p>
<h3>Yaş sorusu</h3>
<p>Oyun doğum yılını gerektiği ilk anda sorar: bir izin sormadan önce ya da Arkadaşlar'ı veya Arena'yı ilk açtığında. Telefonunda yalnızca yaş grubun saklanır (13'ten küçük, izin yaşından küçük ya da daha büyük; izin yaşı Türkiye'de 18, AEA'da ve Birleşik Krallık'ta ülkene göre 13 ile 16 arası, diğer ülkelerde 16); doğum yılın da yaş grubun da bize ya da başka birine gönderilmez. Yaş grubun, hangi izinlerin sorulacağını ve hangi özelliklerin kapalı kalacağını belirler (<a href="#cocuklar">çocuklar ve gençler</a>).</p>
<h3>Hesap</h3>
<p>Oyun ilk açıldığında Unity Gaming Services'in (Unity Technologies) Authentication hizmeti senin için anonim bir hesap açar. Bu hesabın yalnızca rastgele bir kimlik numarası vardır; Ayarlar → Bulut kaydı'nda <strong>oyuncu kimliği</strong> olarak görünür. iPhone'da Game Center'a, Android'de Google Play Oyunlar'a giriş yapmışsan oyun hesabını ona kendiliğinden bağlar; bunu yapmak için hiçbir pencere açmaz. Bu durumda Apple ya da Google, Unity'ye bu oyun için verdiği oyuncu kimliğini ve kimliği doğrulayan imzalı bir kanıt verir. Bağlarken senden ad ya da e-posta izni istemeyiz. Bunları yalnızca seni tanımak ve ilerlemeni başka bir telefona taşımak için kullanırız. Unity'nin sunucuları bağlantıyı kurmak ve hesapları kötüye kullanıma karşı korumak için IP adresini işler.</p>
<p><strong>1.3.1 ve önceki sürümlerden gelenler.</strong> Bu sürümlerde hesap ve bulut kaydı Google Firebase'deydi. 1.4.0, eski kaydını bir kez telefondan okuyup Unity'deki bulut kaydına taşır: telefondaki eski Firebase oturumunu, o yoksa Game Center ya da Google Play Oyunlar ile pencere açmadan yapılan bir Firebase girişini kullanır. Bu girişle yeni açılan ve kaydı olmayan bir Firebase hesabı hemen silinir. Eski arkadaşlıkların yeni sürümde de sürmesi için telefon, eski Firebase oturumunun kanıtını bir kez sunucumuza gönderir; sunucu bunu Google'a doğrulatır ve arkadaşlarını yeni hesabına bağlar. Firebase'de kalan eski kayıtlar 1.4.0'dan 90 gün sonra silinir (<a href="#saklama">ne kadar saklıyoruz</a>).</p>
<h3>Bulut kaydı</h3>
<p>İlerlemeni kaybetmemen ve yeni bir telefona taşıyabilmen için kaydın, hesabına bağlı olarak Unity Cloud Save'de saklanır. Kayıtta oyun ilerlemen (seviyeler, yıldızlar, yıldız tozu ve öğelerin), bir ilerleme özeti (seviye, yıldız ve toz sayısı), cihazının türü (iPhone, iPad ya da Android), oyunun sürümü ve kaydın zamanları bulunur. Ayarların, verdiğin izinler, kullanım sayıları ve mağaza kayıtları telefonunda kalır, bulut kaydına gitmez. Bu kaydı yalnızca senin hesabın ve oyunun sunucu kodu okuyup yazabilir. İlerlemenin bir kopyası telefonunda da durur.</p>
<p><strong>Rozetler.</strong> iPhone'da Game Center'a ya da Android'de Google Play Oyunlar'a giriş yapmışsan oyun, kazandığın her rozeti pencere açmadan Apple'a ya da Google'a bildirir; onlar da rozeti oradaki profilinde tutar. Bildirimde yalnızca hangi rozet olduğu gider; kaydın ve oyuncu kimliğin gitmez. Başka kimlerin görebileceği o servislerdeki ayarlarına bağlıdır. 13 yaşından küçük olduğunu söylediysen hiçbir şey bildirilmez.</p>
<h3>Satın almalar</h3>
<p>Ödemeyi App Store ya da Google Play alır; kart bilgilerini hiç görmeyiz. Mağazadan yalnızca satın alma makbuzunu (hangi ürün, işlem numarası, zaman) alırız; öğeyi vermek ve gerektiğinde geri yüklemek için makbuzu telefonunda doğrularız. Hangi ürünün kaç kez satın alındığı, aşağıdaki kimliksiz günlük sayılara girer; tutar, para birimi ve makbuz gitmez.</p>
<h3>Reklamlar</h3>
<p>Oyun, Unity LevelPlay aracılığıyla ironSource Ads, Unity Ads ve Google AdMob reklamları gösterir: bir ödül için izlemeyi kendin seçtiğin ödüllü reklamlar ve bazı galibiyetlerden sonra iki seviye arasında çıkan geçiş reklamları. Banner reklam yoktur. Bu servisler reklamları seçmek, göstermek, saymak ve dolandırıcılığı önlemek için IP adresini ve ona dayanan yaklaşık konumunu, cihaz bilgilerini (model, işletim sistemi, dil gibi), reklamlarla etkileşimini ve izin verdiysen reklam kimliğini (Android'de reklam kimliği; iOS'ta IDFA, yalnızca uygulama takibine izin verirsen) işler. Bunun için reklamlar telefonunda biraz bilgi saklar ve okur; örneğin aynı reklamın art arda gösterilmemesi ve sahte gösterimlerin ayıklanması için. Reklamlar kişiselleştirilmese de bu böyledir. Kişiselleştirilmiş reklamda reklam ortakları, ilgi alanlarını tahmin etmek için bu bilgileri başka uygulama ve sitelerden gelen bilgilerle birleştirebilir; kişiselleştirilmiş reklam olmadan reklamlar ilgi alanlarına göre seçilmez. Oyun hesabını ya da oyuncu kimliğini reklam ortaklarına vermeyiz. <strong>Reklamsız</strong> satın alımı geçiş reklamlarını kapatır; ödüllü reklamlar, istediğinde izleyebilmen için kalır. Kaç ödüllü ve geçiş reklamı izlendiği, aşağıdaki kimliksiz günlük sayılara girer; reklam gelirini reklam ağının kendi panelinden görürüz. Unity LevelPlay, oyunda gösterilen reklamları (reklam içeriği ve reklamların nasıl çalıştığı dahil) izleyen Ad Quality SDK'sını da içerir. Unity, bunun bir cihaz kimliğini, performans verilerini ve tanılama verilerini sana bağlamadan ve seni takip etmeden işleyebildiğini beyan eder.</p>
<h3>Anonim kullanım sayıları</h3>
<p>Oyunu geliştirmek ve zorluğunu dengelemek için oyun, kendi sunucumuza (Unity Gaming Services'te çalışan sunucu kodumuz) kimliksiz sayılar gönderir: her gün hangi seviyelere kaç kez başlandığı, kaçının kazanıldığı ya da kaybedildiği ve bunlarda geçen süre; takılma, canların bitmesi; gösterilen ve alınan teklifler, alınan ve kullanılan güçlendiriciler; izlenen ödüllü ve geçiş reklamları; hangi ürünün kaç kez satın alındığı; günün bulmacası denemeleri, paylaşımlar, ana ekranda nelere dokunulduğu ve mağazanın açılması; oyunun ilk dakikalarındaki adımlar (oyunun açılması, tanıtımın bitmesi, ilk seviyelerin kazanılması gibi, her kurulumda birer kez). Sayılarla birlikte yalnızca günün tarihi, oyunun kurulduğu gün, oyunun sürümü ve platform (iOS ya da Android) gider. Adın, oyuncu kimliğin, reklam kimliğin, cihaz kimliğin ve saatli zaman bilgisi gitmez; sunucu yalnızca bütün oyuncuların günlük toplamlarını tutar, kimin ne yaptığını gösteren bir kayıt tutulmaz. Sayıları göndermek için oyun hesabının oturumu kullanılır; sunucu kodumuz kimliği okumaz ve sayılarla birlikte saklamaz.</p>
<p>Gönderilemeyen günler telefonunda en çok 14 gün bekler. Sayıları istediğin an Ayarlar → Gizlilik seçenekleri → <strong>Anonim kullanım sayıları</strong>'ndan kapatabilirsin; kapatınca telefonunda bekleyen sayılar da silinir. Daha önce analitiğe "hayır" dediysen sayılar kapalı başlar. 13 yaşından küçük olduğunu bildirdiysen hiçbir şey gönderilmez. AEA'da, Birleşik Krallık'ta ve İsviçre'de sayılar yalnızca izin verirsen gönderilir.</p>
<h3>Çökme raporları</h3>
<p>Hataları bulup düzeltmek için Firebase Crashlytics kullanırız. Oyun çöktüğünde ya da bir hata kaydettiğinde Crashlytics; hata kaydını, teşhis bilgilerini (cihaz modeli, işletim sistemi ve uygulama sürümü, bellek durumu, zaman) ve rastgele bir kurulum kimliğini alır. AEA'da, Birleşik Krallık'ta ve İsviçre'de çökme raporları yalnızca izin verirsen gönderilir.</p>
<h3>Uzaktan ayarlar</h3>
<p>Firebase Remote Config ile oyunun bazı ayarlarını (örneğin geçiş reklamlarının sıklığını) güncelleme yayınlamadan değiştiririz. Ayarlar herkes için aynıdır, kişiye göre seçilmez. Bunun için Firebase, oyunun bu kurulumuna özgü bir kimlik (Firebase kurulum kimliği) kullanır.</p>
<p><strong>Gökyüzü Penceresi.</strong> Gökyüzü Penceresi'nde kamerayı açarsan görüntü yalnızca yıldızların arkasında, telefonunun ekranında gösterilir: kaydetmeyiz, işlemeyiz, telefonundan çıkmaz. Kamera izni yalnızca kamera düğmesine bastığında sorulur; vermesen de pencere kamerasız çalışır. Konum izni istemeyiz: şehrini telefonun saat diliminden tahmin ederiz ya da listeden sen seçersin, seçimin yalnızca bu telefonda kalır, bulut kaydına girmez ve bize gelmez. Telefonun yönünü, gökyüzünü ekranda döndürmek için o an telefonda kullanırız; saklanmaz, gönderilmez. Gök olayı hatırlatmaları (meteor yağmuru, tutulma) telefonunda zamanlanır, bize bir şey gelmez; Ayarlar → Bildirimler kapalıysa ya da 13 yaşından küçük olduğunu bildirdiysen zamanlanmaz.</p>
<p><strong>Paylaşma.</strong> Bir resmi ya da Yıldız Kodunu paylaşırsan bunu telefonunun paylaşım ekranı yapar, bize hiçbir şey gelmez. iPhone'da oradan Görüntüyü Kaydet'i seçersen iOS, resmi Fotoğraflar'a eklemek için izin ister; oyun fotoğraflarına bakmaz.</p>
<p><strong>Bildirimler.</strong> Telefonun bildirim iznini verdiysen ve Ayarlar → Bildirimler açıksa, oyun can, günün hediyesi ve gök olayları gibi hatırlatmaları telefonunda kendisi kurar; bunlar için telefondan bir şey çıkmaz. Oyundan haber ve etkinlik bildirimleri için Firebase Cloud Messaging kullanırız; Firebase bu kuruluma özgü bir bildirim belirteci oluşturur. Haberler herkese, dile ve saat dilimine göre konulara gider; saat dilimi yalnız haberin akşam saatinde gelmesi içindir. Arkadaşlar'ı açtıysan, bir arkadaşın sana can gönderdiğinde, isteğini kabul ettiğinde ya da seni düelloya çağırdığında haber verebilmek için bu belirteci, dilini ve saat dilimini Unity Cloud Save'de, yalnız sunucu kodumuzun yazabildiği bir alanda, hesabınla saklarız. Bildirimi sunucu kodumuz Firebase Cloud Messaging üzerinden gönderir. Bildirimleri kapattığında ya da hesabını sildiğinde silinir. 13 yaşından küçük olduğunu bildiğimiz oyunculara sunucudan bildirim göndermeyiz; telefonun kendi hatırlatmaları onlara da gelir.</p>
<p><strong>Saat kontrolü.</strong> Günlük ödüllerin saatini doğrulamak için oyun, ara sıra bu sitenin sunucusuna, ulaşamazsa Google'ın Firebase sunucusuna kısa bir istek gönderir ve yalnızca yanıttaki saati okur. Bu istekte oyuncu kimliği ya da hesap bilgisi yoktur. İstek sırasında sunucu, her internet bağlantısında olduğu gibi IP adresini görür; bunu oyuncuyla eşleştirmeyiz.</p>
<p><strong>Yeni bölümler.</strong> Oyun, yeni takımyıldızı bölümlerini indirmek için ara sıra (en çok 6 saatte bir) Google'ın Firebase Hosting sunucusuna kısa bir istek gönderir. İndirilen yalnızca oyun içeriğidir: seviyeler, yazılar ve resimler. Bu istekte oyuncu kimliği ya da hesap bilgisi yoktur. İstek sırasında sunucu, her internet bağlantısında olduğu gibi IP adresini görür; bunu oyuncuyla eşleştirmeyiz.</p>
<h3>Arkadaşlar ve sıralama</h3>
<p>Arkadaşlar'ı ya da günün bulmacasının sıralamasını açmadıkça ya da Arena'ya katılmadıkça (aşağıda) bu bölümdeki hiçbir bilgi gönderilmez. İlk açtığında hesabına bağlı bir arkadaş profili oluştururuz. Profilde Yıldız Kodun, hazır listeden seçtiğin takma adın, avatarın, seviyen, yıldız sayın, seviye başına en iyi hamle sayıların, en son oynadığın gün, arkadaş listen, gönderdiğin ve aldığın arkadaşlık istekleri, gönderdiğin ve aldığın canlar, engellediğin oyuncular, seni davet eden oyuncu, davet ödülün ve son günlerde günün bulmacasındaki hamle ve deneme sayıların bulunur. Kayıt, bulut kaydınla birlikte Unity Gaming Services'te saklanır.</p>
<p>Arkadaşların takma adını, avatarını, seviyeni, yıldızlarını, seviye başına en iyi hamlelerini, en son oynadığın günü ve günün bulmacası sonucunu görür. Bir arkadaş eklemek için Yıldız Kodunu bilmek gerekir ve eklenen oyuncu isteği kabul etmedikçe arkadaş olunmaz. Görünür ol'u kapatırsan arkadaşların yalnızca takma adını ve avatarını görür, kodunla seni kimse ekleyemez ve dünya sıralamasında görünmezsin: bugünün sıralamasındaki satırın hemen silinir, eski günlerin satırları en geç 7 gün içinde kalkar. Dünya sıralamasında oyuncular birbirinin takma adını, avatarını, hamle ve deneme sayısını görür. Serbest yazılan ad, sohbet ya da mesaj yoktur. İstediğin zaman bir arkadaşını çıkarabilir ya da engelleyebilir, Ayarlar'dan Arkadaşlar'ı kapatabilirsin.</p>
<p>Arkadaşlar'ı açtığında Game Center (iPhone) ya da Google Play Games (Android) hesabına girmişsen ve 13 yaş ve üstü olduğunu belirtmişsen, oyun o hesabın adını sana gösterir ve arkadaşlarının seni bu adla görebileceğini söyler. "Adımı gizle" dersen ad telefonundan çıkmaz; arkadaşların takma adını görür. Adı istediğin zaman Arkadaşlar'da adına dokunarak gizleyebilir ya da yeniden gösterebilirsin. Ad yalnız gösterdiğin sürece, en çok 20 karakter olarak sunucumuzda tutulur ve yalnız arkadaş olarak kabul ettiğin oyunculara görünür; dünya sıralamasında, arkadaşlık isteklerinde ve bildirimlerde takma adın görünür. Adı gizlediğinde, Arkadaşlar'ı kapattığında, o hesaptan çıktığında, bir şikâyet üzerine adın takma ada döndürüldüğünde ya da hesabını sildiğinde ad sunucumuzdan silinir. 13 yaşından küçük olduğunu belirten ya da yaşını belirtmeyen oyuncularda bu ad hiç okunmaz. Bu işlemenin dayanağı, arkadaşlarının seni tanıması konusundaki meşru menfaattir (KVKK m. 5/2-f; GDPR m. 6/1-f).</p>
<p><strong>Şikayetler.</strong> Arkadaşlar'da bir oyuncuyu şikayet edersen sunucumuz kimin kimi, seçtiğin sebeple (hile, istenmeyen istek ya da can, tanımadığın biri ya da başka bir şey) ve ne zaman şikayet ettiğini kaydeder. Bunu yalnız biz, şikayeti incelemek için görürüz; şikayet ettiğin oyuncu kimin şikayet ettiğini görmez. İnceleme sonunda uygunsuz bir ad takma ada döndürülebilir. Şikayet kayıtları 90 gün sonra silinir. Dayanak, oyuncuları korumaya ilişkin meşru menfaatimizdir (KVKK m. 5/2-f; GDPR m. 6/1-f).</p>
<p>13 yaşından küçük olduğunu söyleyen oyuncular için bu özellikler kapalıdır ve bu bilgiler hiç oluşmaz.</p>
<h3>Arena: lig ve düellolar</h3>
<p>Arena'nın açıldığı seviyeye ulaştığında, yaş sorusunu cevapladıysan ve Arkadaşlar açıksa haftalık lige kendiliğinden katılırsın; yaşını henüz belirtmediysen Arena'yı ilk açtığında katılırsın. Arena arkadaş profilinle çalışır; profilin yoksa o an oluşturulur. Sunucumuz Arena için şunları tutar: eşleştirme puanın, ligin, haftalık lig puanın ve sıran, galibiyet ve yenilgi sayıların, arkadaşlarınla aranızdaki düello sonuçları, düellolara koyduğun ve kazandığın yıldız tozu, düello tahtası, hamlelerin, süren ve kavanozlarının dolduğu anlar, düelloda seçtiğin hazır ifadeler, gönderdiğin ve aldığın düello istekleri, son ne zaman çevrimiçi olduğun ve o an seviye mi düello mu oynadığın. Kayıtlar bulut kaydınla birlikte Unity Gaming Services'te saklanır. Oyun açıkken düellonun gidişatı sana Unity'nin anlık mesaj bağlantısıyla gelir; bu bağlantı bir şey saklamaz.</p>
<p>Düello rakiplerin ve ligindeki oyuncular takma adını, avatarını, seviyeni, ligini, lig puanını, galibiyet ve yenilgi sayılarını ve düello sonuçlarını görür. Game Center ya da Google Play Oyunlar adın, çevrimiçi olup olmadığın ve o an ne oynadığın yalnız arkadaşlarına görünür. Görünür ol'u kapatırsan arkadaşın olmayan oyuncular seni "Gizli oyuncu" olarak görür. Çevrimdışı düelloda oyunun (hamlelerin, süren ve kavanozlarının dolduğu anlar) bir rakip bulunana kadar, en çok 14 gün saklanır; puanı seninkine yakın bir oyuncu bu kayda karşı yarışır ve seni yukarıdaki gibi görür. Bir arkadaşına günün bulmacasında meydan okursan sonucun günün bulmacasının sıralamasına da girer. Serbest yazılan ad, sohbet ya da mesaj yoktur; ifadeler hazır bir listeden seçilir. Bir rakibi düellodan şikayet edebilir ya da engelleyebilirsin; şikayetler Arkadaşlar'daki şikayetler gibi işlenir. Ayarlar'dan Arkadaşlar'ı kapatırsan Arena da kapanır.</p>
<p><strong>Adil oyun.</strong> Bir lig haftasında birbiriyle dört ya da daha çok düello yapan iki oyuncu, anlaşmalı düelloları incelemek için yalnız bizim gördüğümüz bir listeye girer: hafta, iki oyuncunun Yıldız Kodu, kaç düello yaptıkları, kaçının yıldız tozuyla olduğu ve kimin kaç kez kazandığı. Liste kendiliğinden kimseyi cezalandırmaz; kayıtlar 28 gün sonra silinir. Dayanak, oyunun adil kalmasına ilişkin meşru menfaatimizdir (KVKK m. 5/2-f; GDPR m. 6/1-f).</p>
<p>13 yaşından küçük olduğunu söyleyen oyuncular için Arena kapalıdır ve bu bilgiler hiç oluşmaz.</p>
<h3>İzin tercihlerin</h3>
<p>Verdiğin ya da vermediğin izinler telefonunda saklanır; böylece her açılışta yeniden sorulmaz ve reklam ortaklarına iletilebilir.</p>
<h3>Destek yazışmaları</h3>
<p>Bize e-posta yazarsan, adresini ve mesajını yalnızca cevap vermek ve isteğini yerine getirmek için kullanırız.</p>'''),
        ("hukuki-sebepler", "Hangi hukuki sebeple", table("Her amacın hukuki sebebi", ["Amaç", "KVKK", "GDPR (AEA, Birleşik Krallık, İsviçre)"], [
            ("Hesap, bulut kaydı, rozetler, satın almalar ve geri yükleme", "Sözleşmenin kurulması ve ifası (m. 5/2-c)", "Sözleşme (m. 6/1-b)"),
            ("Arkadaşlar, günün bulmacasının sıralaması ve Arena", "Sözleşmenin ifası (m. 5/2-c)", "Sözleşme (m. 6/1-b)"),
            ("Arena'da adil oyun: anlaşmalı düelloları incelemek", "Meşru menfaat (m. 5/2-f)", "Meşru menfaat (m. 6/1-f)"),
            ("Destek yazışmaları ve hak başvuruları", "Sözleşmenin ifası; hukuki yükümlülük (m. 5/2-c, ç)", "Sözleşme; hukuki yükümlülük (m. 6/1-b, c)"),
            ("Anonim kullanım sayıları", "Meşru menfaat (m. 5/2-f)", "Rıza (m. 6/1-a; telefona bilgi yazıldığı için)"),
            ("Kişiselleştirilmiş reklam", "Açık rıza (m. 5/1)", "Rıza (m. 6/1-a), Google'ın rıza mesajıyla"),
            ("Reklamların gösterilmesi, sayılması, dolandırıcılığın önlenmesi", "Meşru menfaat (m. 5/2-f)", "Meşru menfaat (m. 6/1-f); telefona bilgi yazılması ve okunması rıza mesajındaki seçimine göre"),
            ("Çökme raporları", "Meşru menfaat (m. 5/2-f)", "Rıza (m. 6/1-a)"),
            ("Uzaktan ayarlar", "Meşru menfaat (m. 5/2-f)", "Meşru menfaat (m. 6/1-f)"),
            ("Sunucu istek kayıtları: hataları ve kötüye kullanımı incelemek", "Meşru menfaat (m. 5/2-f)", "Meşru menfaat (m. 6/1-f)"),
            ("Yetkili makamların yasal talepleri", "Kanunlarda öngörülme; hukuki yükümlülük (m. 5/2-a, ç)", "Hukuki yükümlülük (m. 6/1-c)"),
        ]) + '''
<p>Meşru menfaatimiz, oyunu çalışır, güvenli, dengeli ve ücretsiz tutmaktır. Bu işlemeye itiraz edebilirsin.</p>
<p><strong>Diğer ülkelerde</strong> kullanım sayıları ve çökme raporları meşru menfaatimize dayanır; kişiselleştirilmiş reklam, telefonunun ayarlarına (iOS'ta takip izni, Android'de reklam kimliği) ve ülkenin yasasının tanıdığı vazgeçme haklarına göre çalışır. Kullanım sayılarını Ayarlar → Gizlilik seçenekleri'nden kapatabilirsin.</p>
<p><strong>Zorunlu olan ve olmayan.</strong> Hesap kimliği ve bulut kaydı hizmetin parçasıdır; onlar olmadan bulut kaydı çalışmaz. Anonim kullanım sayıları, izin sorulan yerlerde çökme raporları ve kişiselleştirilmiş reklam isteğe bağlıdır; reddetmen oyunu oynamanı engellemez.</p>
<p><strong>Otomatik kararlar.</strong> Hakkında hukuki ya da benzer önemde sonuç doğuran, yalnızca otomatik işlemeye dayanan bir karar vermeyiz. Kişiselleştirilmiş reklama izin verdiysen reklam ortakları ilgi alanlarını tahmin etmek için profil oluşturur.</p>'''),
        ("izinler", "İzinleri nerede ve nasıl soruyoruz", f'''
<ul>
<li><strong>Türkiye:</strong> oyun kendi izin kartında kişiselleştirilmiş reklamı ilk reklam oynamak üzereyken sorar, açılışta sormaz; izin vermezsen kapalı kalır. Anonim kullanım sayıları için izin sorulmaz (yukarıda); Ayarlar'dan kapatabilirsin.</li>
<li><strong>AEA, Birleşik Krallık ve İsviçre:</strong> oyunun izin kartı anonim kullanım sayılarını ve çökme raporlarını 3. seviyeyi kazandıktan sonra sorar; Google'ın rıza mesajı reklam ortaklarını ve reklam kişiselleştirmesini ilk reklam oynamak üzereyken sorar. Reklamlar yalnız orada kabul edersen kişiselleştirilir. Google'ın mesajı gösterilemezse ya da kabul etmezsen reklamlar kişiselleştirilmez; ödül için reklam izlemeye yine devam edebilirsin.</li>
<li><strong>ABD'nin gizlilik yasası olan eyaletleri:</strong> Google'ın eyalet mesajıyla, bilgilerinin kişiselleştirilmiş reklam için kullanılmasını (yasanın deyişiyle "satılmasını" ya da "paylaşılmasını") reddedebilirsin.</li>
<li><strong>iOS:</strong> reklam kimliği (IDFA) yalnızca Apple'ın uygulama takibi sorusuna izin verirsen kullanılır. Kişiselleştirilmiş reklamı reddettiysen ya da yaşın küçükse bu soru hiç sorulmaz.</li>
<li><strong>İzin yaşının altındakiler</strong> (Türkiye'de 18; AEA'da ve Birleşik Krallık'ta ülkeye göre 13–16; diğer ülkelerde 16): izin sorulmaz; kişiselleştirilmiş reklam kapalı kalır.</li>
</ul>
<p>Seçimini istediğin an, her ülkede, Ayarlar → <strong>Gizlilik seçenekleri</strong>'nden değiştirebilirsin. Burada bu politikanın ve kullanım koşullarının bağlantıları ve yaşın küçük değilse <strong>Anonim kullanım sayıları</strong> anahtarı bulunur; Türkiye'de kişiselleştirilmiş reklam, AEA'da, Birleşik Krallık'ta ve İsviçre'de çökme raporları ve Google'ın mesajı açılabildiğinde reklam ayarları, ABD'de "satış" ya da "paylaşım"ı reddetme de buradadır. Her ülkede telefonunun ayarlarını da kullanabilirsin: iOS'ta Ayarlar → Gizlilik ve Güvenlik → Takip'ten oyunun takip iznini kapatabilir, Android'de telefon ayarlarının reklamlar bölümünden reklam kimliğini silebilir ya da sıfırlayabilirsin. İznini geri alman, o ana kadar yapılan işlemeyi etkilemez.</p>'''),
        ("alicilar", "Kimler alır", '''
<p>Bilgilerini kimseye para karşılığında satmayız. Yukarıdaki işler için bilgiler şu şirketlere gider:</p>
<ul>
<li><strong>Google</strong> (Google LLC ve bağlı şirketleri). Cloud Messaging, Crashlytics, Remote Config ve Firebase Hosting'de; 1.3.1 ve önceki sürümler için ayrıca Firebase Authentication ve Cloud Firestore'da (eski kayıtlar silinene kadar) Google, bilgileri bizim adımıza ve talimatımızla işleyen <strong>veri işleyendir</strong>. AdMob'da, Google Play'de ve Google Play Oyunlar'da Google, bilgileri kendi amaçları için de kullanan ayrı bir <strong>veri sorumlusudur</strong>. <a href="https://policies.google.com/privacy">Google Gizlilik Politikası</a>, <a href="https://firebase.google.com/support/privacy">Firebase'de gizlilik</a>, <a href="https://policies.google.com/technologies/partner-sites">Google'ın, hizmetlerini kullanan uygulamalardan gelen bilgileri nasıl kullandığı</a>.</li>
<li><strong>Unity</strong> (Unity Technologies ve bağlı şirketleri; ironSource bir Unity şirketidir): LevelPlay ve onun Ad Quality SDK'sı, Unity Ads ve ironSource Ads. Unity, reklam verilerinin ayrı bir veri sorumlusudur. Oyun hesabı, bulut kaydı, arkadaşlar, Arena, anonim kullanım sayıları ve sunucu kodu için Unity Gaming Services (Authentication, Cloud Save, Cloud Code); Unity burada bizim adımıza işleyen <strong>veri işleyendir</strong>. <a href="https://unity.com/legal/game-player-and-app-user-privacy-policy">Unity'nin oyuncu ve uygulama kullanıcısı gizlilik politikası</a>.</li>
<li><strong>Apple</strong> (Apple Inc. ve bağlı şirketleri): App Store, satın almalar ve kazandığın rozetlerle Game Center; Apple ayrı bir veri sorumlusudur. <a href="https://www.apple.com/legal/privacy/">Apple Gizlilik Politikası</a>.</li>
<li><strong>Yöncü Bilişim Çözümleri</strong> (Türkiye): bize yazdığın e-postaları barındıran posta hizmeti. Bizim adımıza işleyen <strong>veri işleyendir</strong>.</li>
</ul>
<p><strong>Diğer oyuncular.</strong> Arkadaşlar'ı, sıralamayı ya da Arena'yı kullanırsan, yukarıdaki "Arkadaşlar ve sıralama" ve "Arena" bölümlerinde yazılı bilgilerini arkadaşların, sıralamadaki oyuncular, düello rakiplerin ve ligindeki oyuncular görür. E-postan ve oyuncu kimliğin onlara gitmez; Game Center ya da Google Play Oyunlar adın yalnız göstermeyi seçtiysen ve yalnız arkadaşlarına görünür.</p>
<p>Bir yasa ya da yetkili bir makamın kararı gerektirirse bilgileri yetkili kurum ve kuruluşlarla da paylaşırız.</p>'''),
        ("yurt-disi", "Yurt dışına aktarım", '''
<p>Bilgilerin Türkiye dışında işlenir: hesabın, bulut kaydın, arkadaş ve Arena kayıtların ve kullanım sayıları Unity'nin; çökme raporları, uzaktan ayarlar ve bildirimler Google'ın; reklam verileri Google'ın ve Unity'nin başta Amerika Birleşik Devletleri olmak üzere çeşitli ülkelerdeki sunucularında. 1.3.1 ve önceki sürümlerin eski kayıtları silinene kadar Google'da kalır (bulut kaydı Avrupa Birliği'nde, Belçika; hesap kaydı ABD'de). Bu aktarımlar yukarıda yazılan amaçlarla ve yalnızca yukarıdaki şirketlere yapılır. Türkiye'den yurt dışına aktarım KVKK'nın 9. maddesine tabidir.</p>
<p>AEA'daki, Birleşik Krallık'taki ve İsviçre'deki oyuncular için ABD'ye aktarımlar, alıcı sertifikalıysa (Google gibi) AB-ABD Veri Gizliliği Çerçevesi'ne ve onun Birleşik Krallık ve İsviçre uzantılarına, değilse (Unity gibi) Avrupa Komisyonu'nun standart sözleşme hükümlerine dayanır. Bu güvencelerin bir kopyasını bize yazarak isteyebilirsin.</p>'''),
        ("saklama", "Ne kadar saklıyoruz", '''
<ul>
<li><strong>Hesap ve bulut kaydı:</strong> sen silene kadar. Oyun bir hesapla 24 ay boyunca hiç açılmazsa o hesabı ve bulut kaydını biz sileriz.</li>
<li><strong>Arkadaş profili:</strong> hesabınla birlikte silinir. Gelen canlar 7 gün sonra geçersiz olur; yanıtlanmayan arkadaşlık istekleri 30 gün, reddedilenler 7 gün sonra. Kayıtları, oyunu bir sonraki açışında silinir.</li>
<li><strong>Günün bulmacası sıralaması:</strong> 7 gün.</li>
<li><strong>Arena:</strong> lig ve düello profilin hesabınla birlikte silinir. Biten düellolar 24 saat sonra, rakip bekleyen çevrimdışı oyunlar en geç 14 gün sonra, adil oyun listesindeki kayıtlar 28 gün sonra silinir.</li>
<li><strong>1.3.1 ve önceki sürümlerden kalan kayıtlar:</strong> Firebase'deki hesaplar, bulut kayıtları, arkadaş ve Arena kayıtları 1.4.0'ın yayımlanmasından 90 gün sonra silinir. Bu tarihten önce hesabını oyunun içinden silersen eski bulut kaydın ve Firebase hesabın da hemen silinir.</li>
<li><strong>Hesapların IP kayıtları:</strong> Unity'nin politikasındaki sürelerle; eski Firebase hesapları için birkaç hafta.</li>
<li><strong>Sunucu kayıtları:</strong> sunucu kodumuzun kayıtlarına IP adresin, oyuncu kimliğin ya da Yıldız Kodun yazılmaz; hataları incelemek için yalnız ne olduğunu yazarız. 18 Kasım 2026'dan beri Google'ın sunucu günlükleri de tutulmuyor.</li>
<li><strong>Anonim kullanım sayıları:</strong> sunucuda yalnız günlük toplamlar kalır ve en geç 25 ay sonra silinir. 1.3.1 ve önceki sürümlerin Firebase Analytics olayları 14 ay sonra kendiliğinden silinir.</li>
<li><strong>Çökme raporları:</strong> 90 gün.</li>
<li><strong>Firebase kurulum kimliği:</strong> 270 gün kullanılmazsa Firebase tarafından silinir.</li>
<li><strong>Silinen veriler:</strong> Google, silinen hesap verilerini canlı ve yedek sistemlerinden en geç 180 gün içinde temizler. Unity, silinen verileri kendi politikasındaki sürelerle yedeklerinden temizler.</li>
<li><strong>Reklam ortakları:</strong> kendi politikalarındaki sürelerle (bağlantılar yukarıda).</li>
<li><strong>Satın almalar:</strong> aldığın öğeler ilerlemenin parçası olarak yukarıdaki gibi saklanır. Apple ve Google kendi satın alma kayıtlarını kendi politikalarına göre tutar.</li>
<li><strong>Destek yazışmaları:</strong> iş bittikten sonra en geç bir yıl içinde silinir.</li>
<li><strong>Yaş grubu ve izin tercihlerin:</strong> telefonunda, oyunu silene kadar.</li>
</ul>
<p>Süre dolunca bilgiler silinir ya da kimseyi tanıtmayacak biçimde anonim hâle getirilir.</p>'''),
        ("haklar", "Hakların", f'''
<p>KVKK'nın 11. maddesine göre şu hakların var: kişisel verilerinin işlenip işlenmediğini öğrenme; işlendiyse bilgi isteme; işleme amacını ve amaca uygun kullanılıp kullanılmadığını öğrenme; yurt içinde ya da yurt dışında kimlere aktarıldığını bilme; eksik ya da yanlışsa düzeltilmesini isteme; kanundaki şartlar varsa silinmesini ya da yok edilmesini isteme; düzeltme ve silme işlemlerinin bilgilerin aktarıldığı kişilere bildirilmesini isteme; yalnızca otomatik sistemlerle yapılan bir analizin aleyhine bir sonuç doğurmasına itiraz etme ve kanuna aykırı işleme yüzünden zarara uğradıysan zararının giderilmesini isteme.</p>
<p>AEA'da, Birleşik Krallık'ta ya da İsviçre'deysen GDPR ve benzeri yasalara göre bilgilerine erişme, düzeltilmesini ya da silinmesini isteme, işlemenin kısıtlanmasını isteme, bilgilerini taşınabilir bir biçimde alma, meşru menfaate dayanan işlemeye itiraz etme ve verdiğin rızayı istediğin an geri alma hakların da var. Yaşadığın ülkenin yasası sana başka haklar da tanıyorsa (örneğin Brezilya'da LGPD), onları da aynı yoldan kullanabilirsin.</p>
<h3>Nasıl başvurursun</h3>
<ul>
<li><strong>Oyunun içinden:</strong> hesabını ve bulut kaydını Ayarlar → Bulut kaydı → Hesabı sil ile kendin silebilirsin.</li>
<li><strong>E-postayla:</strong> {mailto(to=PRIVACY_MAIL)} adresine yaz ve oyunun Ayarlar ekranında görünen oyuncu kimliğini ekle; bilgilerini bu kimlikle buluruz.</li>
<li><strong>Yazılı olarak:</strong> posta adresimizi e-postayla isteyebilirsin.</li>
</ul>
<p>Başvurunu en geç 30 gün içinde, ücretsiz ve yazılı olarak (e-postayla) cevaplarız. Kimliğinden emin olmamız gerekirse ek bilgi isteyebiliriz.</p>
<p><strong>Şikâyet.</strong> Başvurun reddedilirse, cevabımızı yetersiz bulursan ya da süresinde cevap vermezsek, cevabı öğrendiğin tarihten itibaren 30 gün ve her hâlde başvuru tarihinden itibaren 60 gün içinde <a href="https://www.kvkk.gov.tr">Kişisel Verileri Koruma Kurulu</a>'na şikâyette bulunabilirsin. Avrupa'daysan yaşadığın ülkenin veri koruma otoritesine şikâyette bulunabilirsin.</p>'''),
        ("abd", "ABD'deki oyuncular", '''
<p>Bilgilerini para karşılığında satmayız. Ancak ABD'nin bazı eyalet yasaları (Kaliforniya'nın CCPA'sı gibi), reklam ortaklarının kişiselleştirilmiş reklam için tanımlayıcıları almasını "satış" ya da "paylaşım" sayar. Bu yasal anlamda, kişiselleştirilmiş reklam için Unity'ye ve Google'a şu kategorilerdeki bilgileri "satmış" ya da "paylaşmış" sayılabiliriz: tanımlayıcılar (reklam kimliği, IP adresi), uygulama içi etkinlik (reklamlarla etkileşim) ve yaklaşık konum. Bunu oyunun Ayarlar → Gizlilik seçenekleri satırından ya da telefonunun reklam ayarlarından reddedebilirsin.</p>
<p>Topladığımız bilgi kategorileri, kaynakları (sen ve telefonun), amaçları ve saklama süreleri yukarıdaki bölümlerde. Hassas kişisel bilgi toplamayız. 16 yaşından küçüklerin bilgilerini bilerek satmaz ya da paylaşmayız.</p>
<p>Eyaletinin yasası sana hangi bilgileri topladığımızı öğrenme, düzeltilmesini ya da silinmesini isteme, satışı ve paylaşımı reddetme ve reddedilen bir talebe itiraz etme hakları verebilir. Bunun için bize e-postayla yazman yeterli. Bu haklarını kullandığın için sana farklı davranmayız.</p>'''),
        ("hesap", "Hesabını silmek", f'''
<p>Hesabını ve bulut kaydını oyunun içinden silebilirsin: <strong>Ayarlar → Bulut kaydı → Hesabı sil</strong>. Oyunu açamıyorsan bize e-postayla yazabilirsin. Neyin silinip neyin kaldığı ve ne kadar sürdüğü <a href="{u("delete", "tr")}">hesap silme sayfasında</a>.</p>'''),
        ("cocuklar", "Çocuklar ve gençler", f'''
<p>Oyunlarımız 13 yaş ve üzeri içindir; 13 yaşından küçük çocuklara yönelik değildir. Oyun doğum yılını, gerektiği ilk anda (bir izin sormadan önce) sorar ve buna göre davranır; "Söylemek istemiyorum" diyen küçük sayılır:</p>
<ul>
<li><strong>Izin yaşının altındaysan (Türkiye'de 18; AEA'da ve Birleşik Krallık'ta ülkene göre 13 ile 16 arası, örneğin Birleşik Krallık'ta 13, Fransa'da 15, Almanya'da 16; diğer ülkelerde 16):</strong> izin sorulmaz; kişiselleştirilmiş reklam kapalı kalır, iOS'ta takip sorusu gösterilmez. AEA'da, Birleşik Krallık'ta ve İsviçre'de anonim kullanım sayıları ve çökme raporları da gönderilmez. Reklamlar ilgi alanlarına göre seçilmez.</li>
<li><strong>13 yaşından küçüksen:</strong> bunlara ek olarak reklam ortaklarına seni çocuk olarak işlemeleri bildirilir; hesap bağlanmaz ve rozet bildirilmez (Game Center ya da Google).</li>
</ul>
<p>13 yaşından küçük bir çocuğun bilgilerinin bize ulaştığını düşünüyorsan {mailto(to=PRIVACY_MAIL)} adresine yaz; bilgileri sileriz.</p>'''),
        ("guvenlik", "Güvenlik", '''
<p>Bilgiler telefonunla sunucular arasında şifreli bağlantıyla (HTTPS/TLS) gider. Bulut kaydını yalnızca senin hesabın ve oyunun sunucu kodu okuyup yazabilir. Kart bilgilerini hiç görmeyiz. Bir veri ihlali olursa yasaların istediği şekilde Kurul'a ve gerekirse sana haber veririz.</p>'''),
        ("degisiklikler", "Değişiklikler", '''
<p>Bu politikayı değiştirirsek güncel hâlini bu sayfada, yeni tarihiyle yayınlarız. Yeni bir amaç izin gerektiriyorsa iznini yeniden sorarız.</p>
<p><strong>12 Aralık 2026:</strong> 1.4.0 ile hesap, bulut kaydı, arkadaşlar ve Arena Google Firebase'den Unity Gaming Services'e taşındı; Firebase Analytics kaldırıldı, yerine kimliksiz günlük sayılar geldi.</p>'''),
    ],
    "en": [
        ("scope", "What this policy covers", f'''
<p>This policy covers Symbol Interactive's mobile game <strong>Star Jars Sort Deluxe</strong> (Yıldız Kavanozu in Turkish) on iOS and Android <strong>from version 0.62.0 (test versions included)</strong>: what information it processes and why, who receives it, how long it is kept and what your rights are. It is our privacy notice under Türkiye's Personal Data Protection Law No. 6698 (KVKK) and the information the GDPR requires for players in Europe. When we release a new game, we add its details to this page.</p>
<p><strong>Test versions.</strong> Test versions 0.56.0 and earlier have no analytics, ads, account or cloud save and collect no personal data for us; progress stays on the phone. From 0.62.0, test versions include the analytics (with your consent), crash reports and ads described in this policy; cloud save and account linking arrive with 0.63.0. If you join a test, we use your email address to invite you. Apple and Google may pass on feedback you send through TestFlight or Google Play and crash reports from test versions; we use them only to fix bugs.</p>
<p id="site"><strong>This website.</strong> symbolinteractive.com.tr uses Google Tag Manager to measure how the site is used and how our ads perform, but only if you tap <strong>Accept</strong> on the banner at the bottom of the page. Until you accept, nothing loads from Google and no cookie is written; declining is as easy as accepting, and your choice is kept only on this device. If you accept, Google may process information about your visit (pages visited, device and browser details, approximate location from your IP address) with cookies; the legal basis is your consent (KVKK Art. 5(1), GDPR Art. 6(1)(a)), and the transfer to Google LLC in the US relies on that consent and the EU-US Data Privacy Framework. You can change your choice at any time with the <strong>Cookie settings</strong> link at the bottom of the page. Fonts load from the site itself. It is hosted on GitHub Pages; GitHub may process your IP address in its own logs when serving the pages (<a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement">GitHub Privacy Statement</a>).</p>'''),
        ("controller", "Data controller and contact", f'''
<p>The data controller is <strong>{CONTROLLER}</strong>, an individual developer making games as Symbol Interactive, Aydın, Türkiye.</p>
<p>For any question or request: {mailto(to=PRIVACY_MAIL)}. If you want to apply in writing by post, ask us for our postal address by email.</p>'''),
        ("information", "What information we process, and why", f'''
<p>Information is collected automatically while the game runs, through the game and the service providers' libraries (SDKs) inside it; and by email if you write to us. Which information is processed where and on what basis is in <a href="#legal-bases">legal bases</a> and <a href="#consent">consent</a>.</p>
<h3>Age question</h3>
<p>The game asks for your year of birth the first time it needs it: before asking for a permission, or when you first open Friends or the Arena. Only your age group is kept on your phone (under 13, under the age of consent, or older; the age of consent is 18 in Türkiye, your country's own between 13 and 16 in the EEA and the UK, and 16 elsewhere); neither your year of birth nor your age group is sent to us or anyone else. Your age group decides which permissions are asked and which features stay off (<a href="#children">children and teenagers</a>).</p>
<h3>Account</h3>
<p>When the game first opens, Unity Gaming Services' Authentication (Unity Technologies) creates an anonymous account for you. All it has is a random ID, shown in Settings → Cloud save as your <strong>player ID</strong>. If you're signed in to Game Center on iPhone or to Google Play Games on Android, the game links the account to it by itself, without opening any window. Apple or Google then gives Unity the player ID it has for this game and a signed proof of it. We don't ask for your name or email when you link. We use these only to recognise you and to bring your progress to another phone. Unity's servers process your IP address to make the connection and to protect accounts from abuse.</p>
<p><strong>Coming from 1.3.1 or earlier.</strong> In those versions the account and the cloud save were on Google Firebase. 1.4.0 reads your old save once, from the phone, and moves it to the cloud save on Unity: it uses the old Firebase session on the phone or, without one, a Firebase sign-in through Game Center or Google Play Games that opens no window. A Firebase account made by that sign-in that has no save is deleted at once. So that your old friendships carry over, the phone sends proof of the old Firebase session to our server once; the server has Google check it and links your friends to your new account. What is left on Firebase is deleted 90 days after 1.4.0 (<a href="#retention">how long we keep it</a>).</p>
<h3>Cloud save</h3>
<p>So that you don't lose your progress and can take it to a new phone, your save is stored with your account in Unity Cloud Save. It holds your game progress (levels, stars, stardust and your items), a progress summary (level, stars and stardust), your device type (iPhone, iPad or Android), the game's version and when it was saved. Your settings, the permissions you gave, the usage counts and the store's records stay on your phone and never go to the cloud save. Only your own account and the game's server code can read or write it. A copy of your progress also stays on your phone.</p>
<p><strong>Badges.</strong> If you're signed in to Game Center on iPhone or Google Play Games on Android, the game reports each badge you earn to Apple or Google, without opening a window, and they keep it on your profile there. Only which badge it is goes with that report; your save and player ID don't. Who else can see it depends on your settings on those services. Nothing is reported if you told us you are under 13.</p>
<h3>Purchases</h3>
<p>The App Store or Google Play takes the payment; we never see your card details. From the store we receive only the purchase receipt (which product, the transaction ID, the time), which we check on your phone to give you the item and to restore it when needed. How many times each product is bought goes into the anonymous daily counts below; the amount, the currency and the receipt don't.</p>
<h3>Ads</h3>
<p>The game shows ads from ironSource Ads, Unity Ads and Google AdMob through Unity LevelPlay: rewarded ads, which you choose to watch for a reward, and interstitial ads, which appear between levels after some wins. There are no banner ads. To choose, show and count ads and to prevent fraud, these services process your IP address and the approximate location it suggests, device information (such as model, operating system and language), how you interact with ads and, if you allow it, your advertising ID (the advertising ID on Android; the IDFA on iOS, only if you allow app tracking). For this, ads store and read a little information on your phone, for example so the same ad isn't shown again and again and fake impressions are filtered out; this happens even when ads aren't personalised. For personalised ads, ad partners may combine this with information from other apps and websites to guess your interests; without personalisation, ads are not chosen by your interests. We never give your game account or player ID to ad partners. The <strong>Remove Ads</strong> purchase turns interstitial ads off; rewarded ads stay, for whenever you want one. How many rewarded and interstitial ads are watched goes into the anonymous daily counts below; we see ad revenue in the ad network's own dashboard. Unity's LevelPlay includes its Ad Quality SDK, which monitors the ads shown in the game, including ad content and how ads perform. Unity declares that it can process a device ID, performance data and diagnostic data, not linked to you and not used to track you.</p>
<h3>Anonymous usage counts</h3>
<p>To improve the game and balance its difficulty, the game sends anonymous counts to our own server (our server code running on Unity Gaming Services): each day, how many times which levels were started, how many were won or lost and the time spent on them; getting stuck and running out of lives; offers shown and taken, boosters bought and used; rewarded and interstitial ads watched; how many times each product was bought; daily puzzle tries, shares, what was tapped on the home screen and the shop being opened; and the steps of the game's first minutes (the game opening, the tour ending, the first levels being won, each once per installation). Only the date, the day the game was installed, the game's version and the platform (iOS or Android) go with the counts. Your name, player ID, advertising ID, device ID and the time of day don't; the server keeps only the daily totals of all players together, with no record of who did what. The counts are sent with your game account's session; our server code doesn't read the ID and doesn't keep it with the counts.</p>
<p>Days that couldn't be sent wait on your phone for at most 14 days. You can turn the counts off at any time in Settings → Privacy options → <strong>Anonymous usage counts</strong>; turning them off also deletes the counts waiting on your phone. If you said no to analytics before, the counts start off. Nothing is sent if you told us you're under 13. In the EEA, the UK and Switzerland the counts are sent only if you allow them.</p>
<h3>Crash reports</h3>
<p>To find and fix bugs we use Firebase Crashlytics. When the game crashes or logs an error, Crashlytics receives the error log, diagnostic information (device model, operating system and app version, memory state, time) and a random installation ID. In the EEA, the UK and Switzerland, crash reports are sent only if you allow it.</p>
<h3>Remote settings</h3>
<p>With Firebase Remote Config we change some of the game's settings (how often interstitial ads appear, for example) without releasing an update. The settings are the same for everyone, not chosen per person. For this, Firebase uses an ID unique to this installation of the game (the Firebase installation ID).</p>
<p><strong>Sky window.</strong> If you turn on the camera in the sky window, the picture is only shown behind the stars on your phone's screen: we don't save it or process it, and it doesn't leave your phone. The camera permission is asked only when you tap the camera button; without it the window works with no camera. We don't ask for your location: we guess your city from your phone's time zone or you pick one from a list, and your choice stays on this phone, out of the cloud save, and never reaches us. Your phone's direction is used on the phone at that moment to turn the sky on the screen; it isn't kept or sent. Sky event reminders (meteor showers, eclipses) are scheduled on your phone and nothing reaches us; they aren't scheduled if Settings → Notifications is off or you told us you're under 13.</p>
<p><strong>Sharing.</strong> If you share a picture or your star code, your phone's share sheet handles it and nothing reaches us. On iPhone, if you pick Save Image there, iOS asks for permission to add the picture to Photos; the game doesn't look at your photos.</p>
<p><strong>Notifications.</strong> If you allowed notifications on your phone and Settings → Notifications is on, the game sets reminders such as lives, today's gift and sky events on your phone itself; nothing leaves the phone for these. For news and events from the game we use Firebase Cloud Messaging, which creates a notification token unique to this installation. News goes to topics for everyone, by language and by time zone; the time zone is used only so news arrives in your evening. If you joined Friends, we keep this token, your language and your time zone with your account in Unity Cloud Save, in a place only our server code can write, so we can tell you when a friend sends you a life, accepts your request or challenges you to a duel. Our server code sends the notification through Firebase Cloud Messaging. They are deleted when you turn notifications off or delete your account. We do not send server notifications to players we know are under 13; the phone's own reminders reach them too.</p>
<p><strong>Clock check.</strong> To check the time for daily rewards, the game now and then sends a short request to this site's server or, if it can't reach it, to Google's Firebase server, and reads only the time in the answer. The request carries no player ID or account details. As with any internet connection, the server sees the IP address during the request; we don't match it to a player.</p>
<p><strong>New chapters.</strong> To download new constellation chapters, the game now and then (at most every 6 hours) sends a short request to Google's Firebase Hosting server. What it downloads is game content only: levels, words and pictures. The request carries no player ID or account details. As with any internet connection, the server sees your IP address during the request; we don't match it to a player.</p>
<h3>Friends and the ranking</h3>
<p>Nothing in this section is sent unless you open Friends or the daily puzzle's ranking, or join the Arena (below). The first time you do, we create a friends profile tied to your account. It holds your star code, the nickname you picked from a preset list, your avatar, your level, your star count, your best move count per level, the last day you played, your friends list, the friend requests you sent and received, the lives you sent and received, the players you blocked, the player who invited you and your invite reward, and your moves and tries in the daily puzzle over the last few days. It is stored with your cloud save on Unity Gaming Services.</p>
<p>Your friends see your nickname, avatar, level, stars, best moves per level, the last day you played and your daily puzzle result. Adding a friend takes your star code, and nobody becomes a friend until the other player accepts. If you turn off Visible to others, friends see only your nickname and avatar, nobody can add you by your code, and you don't appear on the world ranking: your line on today's ranking is deleted at once, and lines on earlier days go within 7 days. On the world ranking, players see each other's nickname, avatar, moves and tries. There are no typed names, no chat and no messages. You can remove or block a friend at any time, and turn Friends off in Settings.</p>
<p>When you open Friends while signed in to Game Center (iPhone) or Google Play Games (Android), and you've told us you're 13 or over, the game shows you that account's name and tells you your friends may see you by it. If you choose "Hide my name", it never leaves your phone and your friends see your nickname. You can hide it or show it again at any time by tapping your name in Friends. We keep the name on our server only while you show it, at most 20 characters, and only players you've accepted as friends can see it; the world ranking, friend requests and notifications show your nickname. It is deleted from our server when you hide it, switch Friends off, sign out of that account, when your name is reset to your nickname after a report, or when you delete your account. For players who tell us they're under 13, or who don't give an age, the name is never read. We rely on our legitimate interest in letting friends recognise each other (KVKK Art. 5(2)(f); GDPR Art. 6(1)(f)).</p>
<p><strong>Reports.</strong> If you report a player in Friends, our server records who reported whom, the reason you picked (cheating, unwanted requests or lives, someone you don't know, or something else) and when. Only we see it, to look into the report; the player you reported never sees who reported them. After a review, an unsuitable name may be reset to the nickname. Reports are deleted after 90 days. We rely on our legitimate interest in keeping players safe (KVKK Art. 5(2)(f); GDPR Art. 6(1)(f)).</p>
<p>These features are off for players who say they are under 13, and none of this information is created for them.</p>
<h3>Arena: the league and duels</h3>
<p>When you reach the level where the Arena opens, you join the weekly league by yourself if you have answered the age question and Friends is on; if you haven't told us your age yet, you join when you first open the Arena. The Arena works with your friends profile, which is created then if you don't have one. For the Arena our server keeps your matchmaking rating, your league, your weekly league points and place, your wins and losses, your duel results against your friends, the stardust you put into duels and won, the duel's board, your moves, your time and the moments your jars filled, the preset emotes you pick in a duel, the duel requests you sent and received, when you were last online and whether you were playing a level or a duel at that moment. It is stored with your cloud save on Unity Gaming Services. While the game is open, the duel's progress reaches you over Unity's live message connection, which keeps nothing.</p>
<p>Your duel opponents and the players in your league see your nickname, avatar, level, league, league points, wins and losses, and duel results. Your Game Center or Google Play Games name, whether you're online and what you're playing are visible only to your friends. If you turn off Visible to others, players who aren't your friends see you as "Hidden player". In an offline duel, your game (your moves, your time and the moments your jars filled) is kept until an opponent is found, for at most 14 days; a player with a rating close to yours races against it and sees you as above. If you challenge a friend on the daily puzzle, your result also goes on the daily puzzle's ranking. There are no typed names, no chat and no messages; emotes come from a preset list. You can report or block an opponent from a duel; reports are handled like reports in Friends. Turning Friends off in Settings turns the Arena off too.</p>
<p><strong>Fair play.</strong> Two players who play four or more duels against each other in one league week go on a list only we see, so we can look into arranged duels: the week, both players' star codes, how many duels they played, how many were for stardust and who won how often. The list punishes no one by itself; its records are deleted after 28 days. We rely on our legitimate interest in keeping the game fair (KVKK Art. 5(2)(f); GDPR Art. 6(1)(f)).</p>
<p>The Arena is off for players who say they are under 13, and none of this information is created for them.</p>
<h3>Your consent choices</h3>
<p>The permissions you give or refuse are stored on your phone, so that you aren't asked at every launch and so that they can be passed on to ad partners.</p>
<h3>Support emails</h3>
<p>If you write to us, we use your address and message only to answer you and carry out your request.</p>'''),
        ("legal-bases", "Legal bases", table("The legal basis for each purpose", ["Purpose", "KVKK", "GDPR (EEA, UK, Switzerland)"], [
            ("Account, cloud save, badges, purchases and restoring them", "Entering into and performing a contract (Art. 5(2)(c))", "Contract (Art. 6(1)(b))"),
            ("Friends, the daily puzzle's ranking and the Arena", "Performing a contract (Art. 5(2)(c))", "Contract (Art. 6(1)(b))"),
            ("Fair play in the Arena: looking into arranged duels", "Legitimate interests (Art. 5(2)(f))", "Legitimate interests (Art. 6(1)(f))"),
            ("Support emails and rights requests", "Performing a contract; legal obligation (Art. 5(2)(c), (ç))", "Contract; legal obligation (Art. 6(1)(b), (c))"),
            ("Anonymous usage counts", "Legitimate interests (Art. 5(2)(f))", "Consent (Art. 6(1)(a), as information is stored on the phone)"),
            ("Personalised ads", "Explicit consent (Art. 5(1))", "Consent (Art. 6(1)(a)), through Google's consent message"),
            ("Showing and counting ads, preventing fraud", "Legitimate interests (Art. 5(2)(f))", "Legitimate interests (Art. 6(1)(f)); storing and reading information on the phone follows your choice in the consent message"),
            ("Crash reports", "Legitimate interests (Art. 5(2)(f))", "Consent (Art. 6(1)(a))"),
            ("Remote settings", "Legitimate interests (Art. 5(2)(f))", "Legitimate interests (Art. 6(1)(f))"),
            ("Server request logs: looking into errors and abuse", "Legitimate interests (Art. 5(2)(f))", "Legitimate interests (Art. 6(1)(f))"),
            ("Lawful requests from authorities", "Required by law; legal obligation (Art. 5(2)(a), (ç))", "Legal obligation (Art. 6(1)(c))"),
        ]) + '''
<p>Our legitimate interest is keeping the game working, safe, balanced and free to play. You can object to this processing.</p>
<p><strong>In other countries</strong> the usage counts and crash reports rely on our legitimate interests; personalised ads follow your phone's settings (app tracking on iOS, the advertising ID on Android) and the opt-out rights your country's law gives you. You can turn the usage counts off in Settings → Privacy options.</p>
<p><strong>What is required and what is not.</strong> The account ID and the cloud save are part of the service; without them the cloud save doesn't work. Anonymous usage counts, crash reports where we ask, and personalised ads are optional; refusing them doesn't stop you playing.</p>
<p><strong>Automated decisions.</strong> We make no decision based solely on automated processing that has legal or similarly significant effects on you. If you allow personalised ads, ad partners build a profile to guess your interests.</p>'''),
        ("consent", "Where and how we ask for consent", f'''
<ul>
<li><strong>Türkiye:</strong> the game asks about personalised ads on its own consent card the first time an ad is about to play, not at launch; they stay off unless you allow them. No consent is asked for the anonymous usage counts (above); you can turn them off in Settings.</li>
<li><strong>EEA, UK and Switzerland:</strong> the game's consent card asks about the anonymous usage counts and crash reports after you win level 3; Google's consent message asks about ad partners and ad personalisation the first time an ad is about to play. Ads are personalised only if you agree there. If Google's message can't be shown, or you don't agree, ads are not personalised, and you can still watch an ad for a reward.</li>
<li><strong>US states with privacy laws:</strong> Google's state message lets you opt out of your information being used for personalised ads (a "sale" or "sharing" in those laws' words).</li>
<li><strong>iOS:</strong> the advertising ID (IDFA) is used only if you allow app tracking when Apple's prompt asks. If you refused personalised ads, or you are under age, the prompt is never shown.</li>
<li><strong>Under the age of consent</strong> (18 in Türkiye; 13–16 by country in the EEA and the UK; 16 elsewhere): no consent is asked; personalised ads stay off.</li>
</ul>
<p>You can change your choice at any time in Settings → <strong>Privacy options</strong>, in every country. It holds the links to this policy and the terms and, unless you are under age, the <strong>Anonymous usage counts</strong> switch; in Türkiye also personalised ads, in the EEA, the UK and Switzerland also crash reports and, when Google's message is available, ad settings, in the US also the opt-out from "sale" or "sharing". Everywhere, you can also use your phone's settings: on iOS, turn off tracking for the game in Settings → Privacy &amp; Security → Tracking; on Android, delete or reset your advertising ID in the ads section of your phone's settings. Withdrawing consent does not affect processing that took place before.</p>'''),
        ("recipients", "Who receives it", '''
<p>We don't sell your information to anyone for money. For the purposes above, information goes to these companies:</p>
<ul>
<li><strong>Google</strong> (Google LLC and its affiliates). For Cloud Messaging, Crashlytics, Remote Config and Firebase Hosting, and for 1.3.1 and earlier also Firebase Authentication and Cloud Firestore (until the old records are deleted), Google is our <strong>processor</strong>, acting on our behalf and instructions. For AdMob, Google Play and Google Play Games, Google is a separate <strong>controller</strong> that also uses information for its own purposes. <a href="https://policies.google.com/privacy">Google Privacy Policy</a>, <a href="https://firebase.google.com/support/privacy">Privacy and security in Firebase</a>, <a href="https://policies.google.com/technologies/partner-sites">How Google uses information from sites or apps that use its services</a>.</li>
<li><strong>Unity</strong> (Unity Technologies and its affiliates; ironSource is a Unity company): LevelPlay with its Ad Quality SDK, Unity Ads and ironSource Ads. Unity is a separate controller of ad data. Unity Gaming Services (Authentication, Cloud Save, Cloud Code) for the game account, the cloud save, Friends, the Arena, the anonymous usage counts and our server code; here Unity is our <strong>processor</strong>, acting on our behalf. <a href="https://unity.com/legal/game-player-and-app-user-privacy-policy">Unity Game Player and App User Privacy Policy</a>.</li>
<li><strong>Apple</strong> (Apple Inc. and its affiliates): the App Store, purchases and Game Center, with the badges you earn; Apple is a separate controller. <a href="https://www.apple.com/legal/privacy/">Apple Privacy Policy</a>.</li>
<li><strong>Yöncü Bilişim Çözümleri</strong> (Türkiye): the mail service that hosts the emails you send us. It is our <strong>processor</strong>, acting on our behalf.</li>
</ul>
<p><strong>Other players.</strong> If you use Friends, the ranking or the Arena, your friends, the players on the ranking, your duel opponents and the players in your league see the information listed under "Friends and the ranking" and "Arena" above. Your email and player ID do not go to them; your Game Center or Google Play Games name only if you chose to show it, and only to your friends.</p>
<p>If a law or a decision of a competent authority requires it, we also share information with the competent authorities.</p>'''),
        ("transfers", "Transfers abroad", '''
<p>Your information is processed outside Türkiye: your account, cloud save, friends and Arena records and the usage counts on Unity's servers; crash reports, remote settings and notifications on Google's; ad data on Google's and Unity's; in several countries, mainly the United States. Old records from 1.3.1 and earlier stay with Google until they are deleted (the cloud save in the European Union, Belgium; the account record in the United States). These transfers are made for the purposes above and only to the companies above. Transfers from Türkiye are subject to Article 9 of the KVKK.</p>
<p>For players in the EEA, the UK and Switzerland, transfers to the United States rely on the EU-US Data Privacy Framework and its UK and Swiss extensions where the recipient is certified (such as Google), and otherwise on the European Commission's standard contractual clauses (such as Unity). You can ask us for a copy of these safeguards.</p>'''),
        ("retention", "How long we keep it", '''
<ul>
<li><strong>Account and cloud save:</strong> until you delete them. If the game isn't opened with an account for 24 months, we delete that account and its cloud save.</li>
<li><strong>Friends profile:</strong> deleted with your account. Lives waiting for you stop being valid after 7 days, unanswered friend requests after 30 days and declined ones after 7. Their records are deleted the next time you open the game.</li>
<li><strong>Daily puzzle ranking:</strong> 7 days.</li>
<li><strong>Arena:</strong> your league and duel profile is deleted with your account. Finished duels are deleted after 24 hours, offline games waiting for an opponent after 14 days at most, and fair-play list records after 28 days.</li>
<li><strong>Records left from 1.3.1 and earlier:</strong> the accounts, cloud saves, friends and Arena records on Firebase are deleted 90 days after 1.4.0 is released. If you delete your account in the game before then, your old cloud save and Firebase account are deleted at once too.</li>
<li><strong>Account IP logs:</strong> for the periods in Unity's policy; a few weeks for the old Firebase accounts.</li>
<li><strong>Server logs:</strong> our server code's logs never get your IP address, player ID or star code; to look into errors we write only what happened. Google's server logs haven't been kept since 18 November 2026.</li>
<li><strong>Anonymous usage counts:</strong> the server keeps only daily totals, deleted after 25 months at most. Firebase Analytics events from 1.3.1 and earlier delete themselves after 14 months.</li>
<li><strong>Crash reports:</strong> 90 days.</li>
<li><strong>Firebase installation ID:</strong> deleted by Firebase after 270 days without use.</li>
<li><strong>Deleted data:</strong> Google clears deleted account data from its live and backup systems within 180 days. Unity clears deleted data from its backups for the periods in its own policy.</li>
<li><strong>Ad partners:</strong> for the periods in their own policies (linked above).</li>
<li><strong>Purchases:</strong> the items you bought are kept as part of your progress, as above. Apple and Google keep their own purchase records under their own policies.</li>
<li><strong>Support emails:</strong> deleted within a year of the matter being closed.</li>
<li><strong>Your age group and consent choices:</strong> on your phone, until you delete the game.</li>
</ul>
<p>When a period ends, the information is deleted or made anonymous so that it identifies no one.</p>'''),
        ("rights", "Your rights", f'''
<p>Under Article 11 of the KVKK you can: learn whether your personal data is processed; if it is, ask for information about it; learn why it is processed and whether it is used for that purpose; know who receives it in Türkiye or abroad; have it corrected if it is incomplete or wrong; have it deleted or destroyed where the law's conditions are met; have corrections and deletions passed on to whoever received it; object to a result against you that comes solely from automated analysis; and claim compensation if unlawful processing has harmed you.</p>
<p>If you are in the EEA, the UK or Switzerland, the GDPR and similar laws also give you the right to access your information, have it corrected or deleted, restrict its processing, receive it in a portable format, object to processing based on legitimate interests and withdraw your consent at any time. If the law where you live gives you other rights (for example the LGPD in Brazil), you can use them the same way.</p>
<h3>How to apply</h3>
<ul>
<li><strong>In the game:</strong> delete your account and cloud save yourself in Settings → Cloud save → Delete account.</li>
<li><strong>By email:</strong> write to {mailto(to=PRIVACY_MAIL)} with the player ID shown in the game's Settings; we find your information by that ID.</li>
<li><strong>In writing:</strong> ask us for our postal address by email.</li>
</ul>
<p>We answer within 30 days, free of charge, in writing (by email). If we need to be sure who you are, we may ask for more information.</p>
<p><strong>Complaints.</strong> If your application is refused, you find our answer inadequate or we don't answer in time, you can complain to the <a href="https://www.kvkk.gov.tr">Personal Data Protection Board</a> in Türkiye within 30 days of learning our answer, and in any case within 60 days of your application. If you are in Europe, you can complain to the data protection authority of the country you live in.</p>'''),
        ("us", "Players in the United States", '''
<p>We don't sell your information for money. But some US state laws (such as California's CCPA) count ad partners receiving identifiers for personalised advertising as a "sale" or "sharing". In that legal sense, we may "sell" or "share" these categories of information with Unity and Google for personalised ads: identifiers (advertising ID, IP address), in-app activity (how you interact with ads) and approximate location. You can opt out in the game's Settings → Privacy options row, or in your phone's ad settings.</p>
<p>The categories of information we collect, their sources (you and your phone), purposes and retention periods are in the sections above. We collect no sensitive personal information. We do not knowingly sell or share the information of anyone under 16.</p>
<p>Your state's law may give you the right to know what information we collect, to have it corrected or deleted, to opt out of sale and sharing, and to appeal a refused request. Just email us. We won't treat you differently for using these rights.</p>'''),
        ("deleting", "Deleting your account", f'''
<p>You can delete your account and cloud save in the game: <strong>Settings → Cloud save → Delete account</strong>. If you can't open the game, you can email us. What is deleted, what remains and how long it takes is on the <a href="{u("delete", "en")}">account deletion page</a>.</p>'''),
        ("children", "Children and teenagers", f'''
<p>Our games are for ages 13 and up; they are not directed at children under 13. The game asks for your year of birth the first time it needs it (before asking for a permission) and acts on it; "I'd rather not say" counts as under age:</p>
<ul>
<li><strong>If you are under the age of consent (18 in Türkiye; in the EEA and the UK your country's own, between 13 and 16, for example 13 in the UK, 15 in France, 16 in Germany; 16 elsewhere):</strong> no consent is asked; personalised ads stay off and the iOS tracking prompt is not shown. In the EEA, the UK and Switzerland the anonymous usage counts and crash reports are not sent either. Ads are not chosen by your interests.</li>
<li><strong>Under 13:</strong> in addition, ad partners are told to treat you as a child, and no account is linked and no badge is reported (Game Center or Google).</li>
</ul>
<p>If you think a child under 13 has given us information, write to {mailto(to=PRIVACY_MAIL)} and we will delete it.</p>'''),
        ("security", "Security", '''
<p>Information travels between your phone and the servers over encrypted connections (HTTPS/TLS). Only your own account and the game's server code can read or write your cloud save. We never see your card details. If a data breach happens, we notify the authorities and, where needed, you, as the law requires.</p>'''),
        ("changes", "Changes", '''
<p>If we change this policy, we publish the new version on this page with its new date. If a new purpose needs your consent, we ask for it again.</p>
<p><strong>12 December 2026:</strong> with 1.4.0 the account, cloud save, Friends and the Arena moved from Google Firebase to Unity Gaming Services; Firebase Analytics was removed, replaced by anonymous daily counts.</p>'''),
    ],
}

# ---------------------------------------------------------------- terms of use (memo D16)

TERMS = {
    "tr": [
        ("biz", "Biz kimiz", f'''
<p>Oyunları Symbol Interactive adıyla bireysel bir geliştirici geliştirir ve yayımlar (Aydın, Türkiye; {mailto()}); kimliği <a href="{u("privacy", "tr")}">gizlilik politikasında</a> yazar. Bu koşullarda "biz" bu geliştiriciyi anlatır.</p>
<p>Oyunu App Store'dan indirdiysen Apple'ın standart <a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/">Lisanslı Uygulama Son Kullanıcı Lisans Sözleşmesi</a> da geçerlidir; oyunu kullanma lisansı konusunda bu koşullarla farklılık olursa Apple'ın sözleşmesi esas alınır. Google Play'den indirdiysen Google Play'in hizmet şartları da geçerlidir.</p>'''),
        ("yas", "Yaş", '''
<p>Oyunlarımız 13 yaş ve üzeri içindir. 18 yaşından küçüksen satın alma yapmadan önce anne, baba ya da vasinden izin al.</p>'''),
        ("lisans", "Oyunu kullanma hakkın", '''
<p>Sana oyunu kendi cihazlarında, kişisel ve ticari olmayan amaçla oynaman için kişisel, devredilemez ve münhasır olmayan bir kullanım hakkı veriyoruz. Oyunun kodu, çizimleri, animasyonları, sesleri ve metinleri bize ya da lisans verenlerimize aittir. Yasaların açıkça izin verdiği durumlar dışında oyunu kopyalayamaz, değiştiremez, tersine mühendislikle çözemez, kiralayamaz ya da satamazsın.</p>'''),
        ("ogeler", "Oyun içi öğeler", '''
<p>Oyunda yıldız tozu, can, ipucu, ek kavanoz ve geri alma gibi oyun içi para ve öğeler kazanabilir ya da satın alabilirsin. Bunlar yalnızca oyunda kullanılan bir lisanstır:</p>
<ul>
<li>Gerçek para değerleri yoktur; paraya çevrilemez, satılamaz ve başka bir oyuncuya aktarılamaz.</li>
<li>Arena düellolarına koyduğun yıldız tozunu düellonun sonucuna göre kazanır ya da kaybedersin. Düello bir beceri yarışıdır, şansa dayanmaz; kazanılan toz da yalnız oyunda kullanılır.</li>
<li>Oyunu dengeli tutmak için öğelerin oyundaki fiyatlarını, miktarlarını ve etkilerini değiştirebiliriz; satın aldığın bir paketin içeriğini sonradan geri alıp azaltmayız.</li>
<li>Reklamsız gibi kalıcı satın almalar mağaza hesabına bağlıdır; aynı App Store ya da Google Play hesabıyla Ayarlar'daki <strong>Satın alımları geri yükle</strong> ile geri gelir.</li>
<li>Diğer öğeler ilerlemenle birlikte saklanır. Bulut kaydı olmadan oyunu silersen ya da telefon değiştirirsen bunlar kaybolabilir; bulut kaydı 1.0.0 sürümüyle gelir.</li>
<li>Hileyle ya da bir hatayı kötüye kullanarak elde edilen öğeleri düzeltebilir ya da kaldırabiliriz.</li>
</ul>'''),
        ("satin-alma", "Satın almalar ve fiyatlar", '''
<p>Satın almaları App Store ya da Google Play üzerinden yaparsın; ödemeyi, vergileri ve makbuzu mağaza yönetir ve satın alma mağazanın koşullarına da tabidir. Fiyatlar mağazada, ülkenin para birimiyle ve vergiler dahil gösterilir; ülkeden ülkeye farklı olabilir. Süreli kampanyalar oyunda gösterilen süre boyunca geçerlidir. Satın aldığın bir şey oyuna gelmezse bize yaz; satın alma tarihini ve mağazanın gönderdiği makbuzu eklemen yeterli.</p>'''),
        ("iade", "İade ve cayma hakkı", '''
<p>Ödemeleri mağazalar aldığı için iadeyi de mağazalar yapar: App Store için <a href="https://reportaproblem.apple.com">reportaproblem.apple.com</a>, Google Play için <a href="https://support.google.com/googleplay/answer/2479637">Google Play iade sayfası</a>.</p>
<p>Türkiye'de tüketiciysen, Mesafeli Sözleşmeler Yönetmeliği'nin 15. maddesine göre elektronik ortamda anında ifa edilen hizmetlerde ve tüketiciye anında teslim edilen gayrimaddi mallarda cayma hakkı yoktur; oyun içi satın almalar ödeme onaylanınca hemen teslim edilir. Avrupa Birliği'nde ve Birleşik Krallık'ta da dijital içeriğin teslimine senin açık onayınla başlandığında cayma hakkı sona erer. Bunlar, hiç teslim edilmeyen ya da hatalı bir ürün için yasal haklarını ve mağazaların kendi iade kurallarını etkilemez.</p>'''),
        ("reklamlar", "Reklamlar", f'''
<p>Oyun ücretsizdir ve reklamlarla desteklenir. Ödüllü reklamları izleyip izlememek senin seçimindir. Bazı galibiyetlerden sonra iki seviye arasında geçiş reklamı çıkabilir. Reklamsız satın alımı geçiş reklamlarını kapatır; ödüllü reklamlar, bir ödül istediğinde izleyebilmen için kalır. Reklamların içeriğini reklam ağları seçer; uygunsuz bir reklam görürsen bize yaz. Reklamlarla ilgili bilgiler <a href="{u("privacy", "tr")}">gizlilik politikasında</a>.</p>'''),
        ("hesap", "Hesap ve bulut kaydı", f'''
<p>1.0.0 sürümünden itibaren oyun senin için anonim bir hesap açar ve ilerlemeni buluta kaydeder. Hesabını Apple ya da Google hesabına bağlarsan, o hesabın güvenliği senin sorumluluğundadır. Hesabını istediğin an oyunun içinden silebilirsin (<a href="{u("delete", "tr")}">hesap silme</a>).</p>'''),
        ("adil", "Adil oyun", '''
<p>Hile yapmak, oyunu değiştiren ya da kendi kendine oynayan araçlar kullanmak, bir hatayı bilerek kötüye kullanmak ve oyunun sunucularına zarar vermeye çalışmak yasaktır. Bunu görürsek ilgili öğeleri düzeltebilir ya da bulut kaydını kapatabiliriz. Bir hata bulursan bize haber vermen bizi çok sevindirir.</p>
<p>Arena'da anlaşmalı düello (bilerek kaybetmek, puan ya da toz aktarmak için oynamak) yasaktır; görürsek lig puanlarını ve tozu düzeltebiliriz.</p>'''),
        ("degisiklik", "Oyundaki değişiklikler ve oyunun sona ermesi", '''
<p>Oyunu güncelleyerek içerik ekleyebilir, değiştirebilir ya da kaldırabiliriz. Satın alınabilir öğeleri olan bir oyunu tamamen kapatmaya karar verirsek bunu en az 30 gün önceden bu sitede duyururuz.</p>'''),
        ("sorumluluk", "Sorumluluk", '''
<p>Oyunu özenle yapıyoruz ama her cihazda kesintisiz ve hatasız çalışacağını garanti edemeyiz. Kanunun izin verdiği ölçüde, oyunun kullanımından doğan dolaylı zararlardan sorumlu değiliz. Kastımızla ya da ağır ihmalimizle verdiğimiz zararlardan ve tüketici olarak vazgeçilemeyen haklarından doğan sorumluluğumuz saklıdır.</p>'''),
        ("hukuk", "Uygulanacak hukuk ve uyuşmazlıklar", '''
<p>Bu koşullara Türk hukuku uygulanır. Başka bir ülkede tüketiciysen o ülkenin tüketiciyi koruyan zorunlu kuralları da geçerlidir. Bir sorun olursa önce bize yaz; çoğu şeyi birlikte çözebiliriz. Türkiye'de tüketiciysen, 6502 sayılı Tüketicinin Korunması Hakkında Kanun'daki parasal sınırlar içinde tüketici hakem heyetine, bu sınırların üstünde tüketici mahkemesine başvurabilirsin.</p>'''),
        ("gizlilik", "Gizlilik", f'''
<p>Hangi bilgileri neden işlediğimiz <a href="{u("privacy", "tr")}">gizlilik politikasında</a>.</p>'''),
        ("degisiklikler", "Bu koşulların değişmesi", f'''
<p>Bu koşulları değiştirirsek yeni hâlini bu sayfada yeni tarihiyle yayınlarız; değişiklikler yayınlandıkları tarihten sonraki kullanım için geçerlidir. Sorular için: {mailto()}.</p>'''),
    ],
    "en": [
        ("us", "Who we are", f'''
<p>The games are made and published as Symbol Interactive by an individual developer (Aydın, Türkiye; {mailto()}), identified in the <a href="{u("privacy", "en")}">privacy policy</a>. "We" in these terms means that developer.</p>
<p>If you downloaded the game from the App Store, Apple's standard <a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/">Licensed Application End User License Agreement</a> also applies; where it and these terms differ about the licence to use the game, Apple's agreement prevails. If you downloaded it from Google Play, Google Play's terms of service also apply.</p>'''),
        ("age", "Age", '''
<p>Our games are for ages 13 and up. If you are under 18, ask a parent or guardian before you buy anything.</p>'''),
        ("licence", "Your right to use the game", '''
<p>We give you a personal, non-transferable, non-exclusive right to play the game on your own devices for personal, non-commercial purposes. The game's code, art, animation, sound and text belong to us or our licensors. Except where the law expressly allows it, you may not copy, modify, reverse-engineer, rent or sell the game.</p>'''),
        ("items", "Virtual items", '''
<p>In the game you can earn or buy virtual currency and items such as stardust, lives, hints, extra jars and undos. They are a licence to use inside the game only:</p>
<ul>
<li>They have no real-money value; they can't be cashed out, sold or transferred to another player.</li>
<li>Stardust you put into an Arena duel is won or lost by the duel's result. A duel is a contest of skill, not chance, and stardust you win is likewise for use in the game only.</li>
<li>To keep the game balanced we may change their in-game prices, amounts and effects; we won't take back or reduce what a pack you bought gave you.</li>
<li>Permanent purchases such as Remove Ads belong to your store account; with the same App Store or Google Play account they come back through <strong>Restore purchases</strong> in Settings.</li>
<li>Other items are kept with your progress. Without a cloud save they can be lost if you delete the game or change phones; the cloud save arrives with version 1.0.0.</li>
<li>We may correct or remove items obtained by cheating or by exploiting a bug.</li>
</ul>'''),
        ("purchases", "Purchases and prices", '''
<p>You buy through the App Store or Google Play; the store handles payment, taxes and receipts, and the purchase is also subject to the store's terms. Prices are shown in the store, in your country's currency and including taxes; they can differ between countries. Time-limited offers are valid for the time shown in the game. If something you bought doesn't arrive in the game, write to us with the purchase date and the receipt the store sent you.</p>'''),
        ("refunds", "Refunds and the right of withdrawal", '''
<p>The stores take the payments, so the stores handle refunds: <a href="https://reportaproblem.apple.com">reportaproblem.apple.com</a> for the App Store, and <a href="https://support.google.com/googleplay/answer/2479637">Google Play's refund page</a> for Google Play.</p>
<p>If you are a consumer in Türkiye, under Article 15 of the Distance Contracts Regulation there is no right of withdrawal for services performed instantly online or intangible goods delivered instantly; in-game purchases are delivered as soon as the payment is confirmed. In the European Union and the UK, too, the right of withdrawal ends once delivery of digital content has begun with your express consent. None of this affects your legal rights for a product that is never delivered or is faulty, or the stores' own refund rules.</p>'''),
        ("ads", "Ads", f'''
<p>The game is free and supported by ads. Watching rewarded ads is your choice. After some wins, an interstitial ad may appear between levels. The Remove Ads purchase turns interstitial ads off; rewarded ads stay, for whenever you want a reward. Ad networks choose the ads' content; if you see an inappropriate ad, tell us. How ads use information is in the <a href="{u("privacy", "en")}">privacy policy</a>.</p>'''),
        ("account", "Account and cloud save", f'''
<p>From version 1.0.0 the game creates an anonymous account for you and saves your progress to the cloud. If you link it to an Apple or Google account, keeping that account secure is up to you. You can delete your account in the game at any time (<a href="{u("delete", "en")}">account deletion</a>).</p>'''),
        ("fair-play", "Fair play", '''
<p>Cheating, using tools that modify the game or play it for you, knowingly exploiting a bug, and trying to harm the game's servers are not allowed. If we see this, we may correct the items involved or turn off the cloud save. If you find a bug, telling us makes our day.</p>
<p>Arranged duels in the Arena (losing on purpose, or playing to pass points or stardust to someone) are not allowed; if we see them, we may correct the league points and stardust involved.</p>'''),
        ("ending", "Changes to the game and ending a game", '''
<p>We may add, change or remove content through updates. If we decide to shut down a game that has items for sale, we will announce it on this site at least 30 days in advance.</p>'''),
        ("liability", "Liability", '''
<p>We make the game with care, but we can't promise that it will run without interruption or errors on every device. To the extent the law allows, we are not liable for indirect losses from using the game. Nothing here limits our liability for harm caused intentionally or by gross negligence, or the rights you have as a consumer that cannot be waived.</p>'''),
        ("law", "Governing law and disputes", '''
<p>These terms are governed by Turkish law. If you are a consumer in another country, that country's mandatory consumer protection rules also apply. If there is a problem, write to us first; we can sort most things out together. Consumers in Türkiye can apply to the consumer arbitration committee (tüketici hakem heyeti) within the monetary limits of Consumer Protection Law No. 6502, and to the consumer courts above them.</p>'''),
        ("privacy", "Privacy", f'''
<p>What information we process and why is in the <a href="{u("privacy", "en")}">privacy policy</a>.</p>'''),
        ("changes", "Changes to these terms", f'''
<p>If we change these terms, we publish the new version on this page with its new date; changes apply to use after the date they are published. Questions: {mailto()}.</p>'''),
    ],
}

# ---------------------------------------------------------------- account deletion (memo D14; Google Play's Data safety URL)

DELETE = {
    "tr": [
        ("oyunda", "Oyunun içinden", '''
<ol class="steps">
<li><span>Oyunda <strong>Ayarlar</strong>'ı aç.</span></li>
<li><span><strong>Bulut kaydı</strong> bölümüne dokun.</span></li>
<li><span><strong>Hesabı sil</strong>'e (hesap bağlamadıysan <strong>Bulut kaydını sil</strong>'e) dokun ve <strong>Sil</strong> ile onayla.</span></li>
</ol>
<p>Hesabın ve bulut kaydın o anda silinir; silme bitince oyun bunu sana gösterir. Apple ile Giriş'i bağladıysan ve iPhone'dan siliyorsan Apple'ın oyuna verdiği yetkiyi de geri çekeriz; Android'den sildiysen bu yetkiyi Apple Kimliği ayarlarındaki "Apple ile Giriş" listesinden kaldırabilirsin. Bu telefondaki ilerlemen kalır ve oyun onunla devam eder; bulut kaydı, sen Ayarlar → Bulut kaydı'ndan yeniden açana ya da bir hesap bağlayana kadar kapalı kalır ve buluta hiçbir şey yüklenmez. Bu telefondaki ilerlemeyi de silmek istersen oyunu telefonundan kaldır.</p>'''),
        ("e-posta", "E-postayla", f'''
<p>Oyunu açamıyorsan ya da silmeyi bizim yapmamızı istersen, {mailto("Hesap silme", PRIVACY_MAIL)} adresine konusu <strong>Hesap silme</strong> olan bir e-posta gönder ve oyunun Ayarlar → Bulut kaydı ekranında görünen <strong>oyuncu kimliğini</strong> ekle. Hesabını bu kimlikle bulur, en geç 30 gün içinde siler ve bittiğinde sana e-postayla haber veririz.</p>
<p>Oyunu sildiğin için kimliğini göremiyorsan: hesabını Apple ya da Google ile bağladıysan oyunu yeniden yükleyip aynı hesapla giriş yap; kimliğin Ayarlar'da yine görünür ve silmeyi oradan kendin de yapabilirsin. Hesabını hiç bağlamadıysan, anonim hesap yalnızca o telefondaki oyuna bağlıydı ve hangi hesabın senin olduğunu bilemeyiz; böyle bir hesap 24 ay kullanılmadığında kendiliğinden silinir.</p>'''),
        ("silinenler", "Neler silinir", '''
<ul>
<li><strong>Bulut kaydın:</strong> Unity Cloud Save'deki kaydın; içindeki ilerlemen, ilerleme özetin, cihaz türün, oyunun sürümü ve kayıt zamanları.</li>
<li><strong>Oyun hesabın (Unity):</strong> anonim hesap kimliğin ve, bağladıysan, Apple ya da Google hesabınla olan bağlantısı. 1.3.1 ve önceki sürümlerden kalan Firebase hesabın ve eski bulut kaydın da, bu telefonda eski oturum varsa, hemen silinir; yoksa 1.4.0'dan 90 gün sonra hepsiyle birlikte silinir.</li>
<li><strong>Arkadaş profilin:</strong> Yıldız Kodun, takma adın, gösteriliyorsa platform adın, arkadaş listen, gelen canların ve engellediğin oyuncular; arkadaşlarının listesinden de çıkarsın. Bugünün sıralamasındaki satırın da silinir; eski günlerin satırları en geç 7 gün içinde kalkar.</li>
<li><strong>Arena profilin:</strong> eşleştirme puanın, ligin, lig puanın, galibiyet ve yenilgi sayıların, düello isteklerin, rakip bekleyen çevrimdışı oyunların ve adil oyun listesindeki kayıtların; süren bir düellodan çıkarsın ve arkadaşlarının seninle olan düello sayaçlarından da silinirsin.</li>
<li><strong>Apple ile Giriş yetkisi:</strong> bağladıysan ve iPhone'dan siliyorsan, Apple'ın oyuna verdiği yetki geri çekilir.</li>
</ul>
<p>Silinen bulut kaydı geri getirilemez. Reklamsız gibi kalıcı satın almalar mağaza hesabına bağlıdır; aynı App Store ya da Google Play hesabıyla geri yükleyebilirsin.</p>'''),
        ("kalanlar", "Neler kalır ve ne kadar", '''
<ul>
<li><strong>Yedekler:</strong> Unity ve Google, silinen verileri yedeklerinden kendi politikalarındaki sürelerle temizler (Google için en geç 180 gün).</li>
<li><strong>Kullanım sayıları ve çökme verileri:</strong> kullanım sayıları zaten kimliksiz günlük toplamlardır, kimseye bağlı değildir ve 25 ay sonra silinir. Crashlytics kayıtları telefondaki kopyaya özgü bir kimliğe bağlıdır ve 90 gün sonra silinir. 1.3.1 ve önceki sürümlerin Firebase Analytics olayları 14 ay sonra silinir.</li>
<li><strong>Uzaktan ayarlar için kurulum kimliği:</strong> 270 gün kullanılmazsa Firebase tarafından silinir.</li>
<li><strong>Reklam ortaklarının verileri:</strong> Unity (LevelPlay, Unity Ads, ironSource Ads) ve Google AdMob, reklam için işledikleri bilgileri kendi politikalarına göre saklar ve siler: <a href="https://unity.com/legal/game-player-and-app-user-privacy-policy">Unity</a>, <a href="https://policies.google.com/privacy">Google</a>. Bu bilgiler oyun hesabına bağlı değildir; telefonunun ayarlarından reklam kimliğini silebilir ya da sıfırlayabilirsin.</li>
<li><strong>Mağaza satın alma kayıtları:</strong> Apple ve Google, satın almalarının kayıtlarını kendi politikalarına göre tutar.</li>
<li><strong>Yazışmalar:</strong> silme için bize yazdıysan, yazışmamız iş bittikten sonra en geç bir yıl içinde silinir.</li>
</ul>'''),
        ("sure", "Ne kadar sürer", f'''
<p>Oyunun içinden istediğinde hemen; e-postayla istediğinde en geç 30 gün içinde. Google'ın yedeklerinden temizlenmesi en geç 180 gün sürer.</p>
<p>Bilgilerinin nasıl işlendiği <a href="{u("privacy", "tr")}">gizlilik politikasında</a>. Soruların için: {mailto(to=PRIVACY_MAIL)}.</p>'''),
    ],
    "en": [
        ("in-game", "In the game", '''
<ol class="steps">
<li><span>Open <strong>Settings</strong> in the game.</span></li>
<li><span>Tap <strong>Cloud save</strong>.</span></li>
<li><span>Tap <strong>Delete account</strong> (or <strong>Delete cloud save</strong> if you never linked an account) and confirm with <strong>Delete</strong>.</span></li>
</ol>
<p>Your account and cloud save are deleted at once, and the game shows you when it's done. If you linked Sign in with Apple and delete on an iPhone, we also revoke the permission Apple gave the game; if you delete on Android, you can remove it from "Sign in with Apple" in your Apple ID settings. The progress on this phone stays and the game carries on with it; the cloud save stays off, and nothing is uploaded, until you turn it back on in Settings → Cloud save or link an account. To remove the progress on this phone too, uninstall the game.</p>'''),
        ("email", "By email", f'''
<p>If you can't open the game, or would rather we did it, email {mailto("Account deletion", PRIVACY_MAIL)} with the subject line <strong>Account deletion</strong> and include the <strong>player ID</strong> shown in the game's Settings → Cloud save. We find your account by that ID, delete it within 30 days and email you when it's done.</p>
<p>If you can't see your ID because you deleted the game: if you linked your account to Apple or Google, install the game again and sign in with the same account; your ID appears in Settings again, and you can delete the account there yourself. If you never linked it, the anonymous account belonged only to the game on that phone and we cannot tell which account is yours; such an account is deleted on its own after 24 months without use.</p>'''),
        ("deleted", "What is deleted", '''
<ul>
<li><strong>Your cloud save:</strong> your save in Unity Cloud Save, with your progress, progress summary, device type, game version and save times.</li>
<li><strong>Your game account (Unity):</strong> your anonymous account ID and, if you linked one, its link to your Apple or Google account. Your Firebase account and old cloud save from 1.3.1 and earlier are deleted at once too if this phone still has the old session; otherwise they go with everything else 90 days after 1.4.0.</li>
<li><strong>Your friends profile:</strong> your star code, nickname, your platform name if shown, friends list, waiting lives and blocked players; you also leave your friends' lists. Your line on today's ranking goes too, and lines from earlier days go within 7 days.</li>
<li><strong>Your Arena profile:</strong> your matchmaking rating, league, league points, wins and losses, duel requests, offline games waiting for an opponent and fair-play list records; you leave any duel under way, and you are removed from your friends' duel tallies with you.</li>
<li><strong>Sign in with Apple permission:</strong> if you linked it and delete on an iPhone, the permission Apple gave the game is revoked.</li>
</ul>
<p>A deleted cloud save cannot be brought back. Permanent purchases such as Remove Ads belong to your store account; you can restore them with the same App Store or Google Play account.</p>'''),
        ("remains", "What remains, and for how long", '''
<ul>
<li><strong>Backups:</strong> Unity and Google clear deleted data from their backups for the periods in their own policies (up to 180 days for Google).</li>
<li><strong>Usage counts and crash data:</strong> the usage counts are anonymous daily totals tied to no one, deleted after 25 months. Crashlytics records are tied to an ID unique to the game's copy on your phone and are deleted after 90 days. Firebase Analytics events from 1.3.1 and earlier are deleted after 14 months.</li>
<li><strong>The installation ID for remote settings:</strong> deleted by Firebase after 270 days without use.</li>
<li><strong>Ad partners' data:</strong> Unity (LevelPlay, Unity Ads, ironSource Ads) and Google AdMob keep and delete what they processed for ads under their own policies: <a href="https://unity.com/legal/game-player-and-app-user-privacy-policy">Unity</a>, <a href="https://policies.google.com/privacy">Google</a>. This information is not tied to your game account; you can delete or reset your advertising ID in your phone's settings.</li>
<li><strong>Store purchase records:</strong> Apple and Google keep records of your purchases under their own policies.</li>
<li><strong>Emails:</strong> if you wrote to us to delete your account, the emails we exchanged are deleted within a year of the matter being closed.</li>
</ul>'''),
        ("time", "How long it takes", f'''
<p>In the game, at once; by email, within 30 days. Clearing Google's backups takes up to 180 days.</p>
<p>How your information is processed is in the <a href="{u("privacy", "en")}">privacy policy</a>. Questions: {mailto(to=PRIVACY_MAIL)}.</p>'''),
    ],
}

DELETE_INTRO = {
    "tr": '<p class="lede">Star Jars Sort Deluxe\'teki hesabını ve bulut kaydını nasıl sileceğin, neyin silinip neyin kaldığı.</p><p>Hesap ve bulut kaydı oyunun 1.0.0 sürümüyle gelir. Daha önceki test sürümlerinde hesap yoktur; ilerlemen yalnızca telefonundadır ve oyunu kaldırınca silinir.</p>',
    "en": '<p class="lede">How to delete your Star Jars Sort Deluxe account and cloud save, and what is deleted and what remains.</p><p>The account and cloud save arrive with version 1.0.0 of the game. Earlier test versions have no account; your progress is only on your phone and goes when you uninstall the game.</p>',
}

# ---------------------------------------------------------------- Monarch Rush: privacy policy and terms of use
# From the proposal in the game's repo (Docs/gizlilik-onerisi.md, Plan 33) checked against its code on 2026-11-28 (branch p32-silahlar):
# what is written here is what the code sends. Lines the proposal marked "verify" (Unity's own retention, roles and regions) are left out
# or said only as far as the code shows. When the game turns on an interstitial, a cloud save or an in-game delete, these pages change first.

MR_UPDATED = {"tr": "28 Kasım 2026", "en": "28 November 2026"}

MR_PRIVACY_SUMMARY = {
    "tr": ("Kısaca", [
        "Oynamak için adını, e-postanı ya da telefon numaranı istemeyiz. İlerlemen yalnızca telefonunda saklanır.",
        "Skorların, oyunun verdiği bir takma adla (örneğin Monarch 1234) herkese açık sıralama tablolarına gider. Tablolar ve birlikte oyun için Unity senin için anonim bir oyuncu hesabı açar.",
        "Birlikte oyunda sohbet yoktur. Koşunun bilgileri yalnızca koşu sürerken iki telefon arasında gider.",
        "Türkiye'de, Avrupa Ekonomik Alanı'nda, Birleşik Krallık'ta ve İsviçre'de analitik ve kişiselleştirilmiş reklam yalnızca izin verirsen çalışır.",
        "İzin yaşının altındaysan (Türkiye'de 18; AEA'da ve Birleşik Krallık'ta ülkene göre 13 ile 16 arası, örneğin Birleşik Krallık'ta 13, Fransa'da 15, Almanya'da 16; diğer ülkelerde 16) izin sorulmaz; analitik ve kişiselleştirilmiş reklam kapalı kalır.",
        "Satın almaları Apple ve Google yönetir; kart bilgilerini hiç görmeyiz. Bilgilerini para karşılığında satmayız."]),
    "en": ("In short", [
        "We never ask for your name, email or phone number to play. Your progress is kept only on your phone.",
        "Your scores go to public leaderboards under a nickname the game gives you (for example Monarch 1234). For the leaderboards and co-op, Unity creates an anonymous player account for you.",
        "There is no chat in co-op. Information about a run travels between the two phones only while the run lasts.",
        "In Türkiye, the European Economic Area, the UK and Switzerland, analytics and personalised ads run only if you allow them.",
        "If you are under the age of consent (18 in Türkiye; in the EEA and the UK your country's own, between 13 and 16, for example 13 in the UK, 15 in France, 16 in Germany; 16 elsewhere), you are not asked for consent; analytics and personalised ads stay off.",
        "Apple and Google handle purchases; we never see your card details. We don't sell your information for money."]),
}

MR_PRIVACY = {
    "tr": [
        ("kapsam", "Bu politika neyi kapsar", f'''
<p>Bu politika, Symbol Interactive'in mobil oyunu <strong>Monarch Rush</strong>'ı iOS ve Android'de, test sürümleri dahil, kapsar: hangi bilgileri neden işlediğimizi, kimlerin aldığını, ne kadar saklandığını ve haklarını anlatır. 6698 sayılı Kişisel Verilerin Korunması Kanunu (KVKK) kapsamındaki aydınlatma metnimiz ve Avrupa'daki oyuncular için GDPR'ın istediği bilgilendirme budur.</p>
<p>Star Jars Sort Deluxe'ün kendi <a href="{u("privacy", "tr")}">gizlilik politikası</a> vardır. Bu sitenin (symbolinteractive.com.tr) kendisi için o sayfadaki <a href="{u("privacy", "tr")}#site">"Bu site" bölümü</a> geçerlidir.</p>'''),
        ("sorumlu", "Veri sorumlusu ve iletişim", f'''
<p>Veri sorumlusu <strong>{CONTROLLER}</strong>'dir: Symbol Interactive adıyla oyun geliştiren bireysel geliştirici, Aydın, Türkiye.</p>
<p>Her soru ve istek için: {mailto(to=PRIVACY_MAIL)}. Yazılı başvuru yapmak istersen posta adresimizi e-postayla isteyebilirsin.</p>'''),
        ("bilgiler", "Hangi bilgileri, neden işliyoruz", '''
<p>Bilgiler oyun çalışırken, oyunun ve içindeki hizmet sağlayıcı kütüphanelerinin (SDK) yardımıyla otomatik olarak toplanır; bize e-posta yazarsan e-postayla. Hangi bilginin hangi ülkede hangi izinle işlendiği <a href="#hukuki-sebepler">hukuki sebepler</a> ve <a href="#izinler">izinler</a> bölümlerinde.</p>
<h3>Telefonundaki kayıt</h3>
<p>İlerlemen (hesap seviyen, Taç ve Nişan'ların, açtığın şampiyonlar, eklentilerin, görevlerin ve en iyi skorların), ayarların ve izin tercihlerin telefonunda saklanır. Bulut kaydı yoktur: oyun bu kaydı bize ya da bir sunucuya göndermez. Oyunu telefonundan kaldırırsan bu kayıt da silinir.</p>
<h3>Yaş sorusu</h3>
<p>Oyun doğum yılını gerektiği ilk anda sorar: bir izin sormadan önce ya da Taçla sandık açmak istediğinde. "Söylemek istemiyorum" da diyebilirsin. Telefonunda yalnızca yaş grubun (13'ten küçük, izin yaşından küçük ya da daha büyük; izin yaşı Türkiye'de 18, AEA'da ve Birleşik Krallık'ta ülkene göre 13 ile 16 arası, diğer ülkelerde 16) ve 18 yaşını doldurup doldurmadığın saklanır. Doğum yılın hiçbir yere gönderilmez; yaş grubun da bize gelmez. Reklam ortaklarına yalnızca, reklamları buna göre seçmeleri için bir işaret gider (<a href="#cocuklar">çocuklar ve gençler</a>).</p>
<h3>Oyuncu hesabı</h3>
<p>Sıralama tabloları ve birlikte oyun için oyun, Unity Gaming Services'te (Unity Authentication) senin için anonim bir oyuncu hesabı açar: ilk skorun gönderildiğinde, sıralamayı açtığında ya da birlikte oyuna girdiğinde. Bu hesabın yalnızca Unity'nin verdiği rastgele bir oyuncu kimliği vardır; bu kimlik ve bir oturum belirteci telefonunda saklanır. Senden ad, e-posta ya da başka bir hesap bilgisi istenmez; hesap Apple, Google ya da başka bir hesaba bağlanmaz. Her internet bağlantısında olduğu gibi Unity'nin sunucuları bu sırada IP adresini görür.</p>
<h3>Sıralama tabloları</h3>
<p>Oyunda dört sıralama tablosu vardır: haftalık tablo (normal koşularda düşürdüğün düşman sayısı), günlük koşu tablosu (günlük koşunun skoru), haftalık meydan okuma tablosu (meydan okumanın skoru) ve birlikte oyun tablosu (birlikte koşularda düşürülen düşman sayısı). En az 30 saniye süren her koşu bittiğinde oyun sonucunu kendiliğinden ilgili tabloya gönderir; oyunu açtığında da bu dönemin en iyi skorlarını yeniden gönderir. Tablo her oyuncunun o dönemdeki en iyi skorunu tutar. Giden bilgiler: Unity oyuncu kimliğin, takma adın, skorun, koşunun haritası, kademesi, şampiyonu, süresi ve hangi hafta ya da güne ait olduğu.</p>
<p>Takma adını oyun verir: "Monarch" ve dört rakam (örneğin Monarch 1234). Ad, telefonunda tutulan rastgele bir numaradan üretilir; gerçek adın ya da başka bir bilgin kullanılmaz ve serbest yazılan ad yoktur. Her tablonun ilk 50 satırı takma ad, skor, harita, kademe, şampiyon ve koşu süresiyle bütün oyunculara gösterilir; kendi satırını da sen görürsün. Haftalık tablolar her pazartesi, günlük koşu tablosu her gün 00:00'da (UTC) sıfırlanır; eski dönemin satırları oyunda gösterilmez.</p>
<h3>Birlikte oyun</h3>
<p>İki kişilik birlikte koşuda biriniz bir oda kurar; Unity odaya bir kod verir, öbürü bu kodu girerek katılır. Rastgele eşleştirme yoktur: kodu bilmeyen biri odaya giremez. Odayı Unity'nin oturum hizmeti (Multiplayer Services) yönetir ve iki telefon birbirine Unity'nin aktarım sunucuları (Relay) üzerinden bağlanır. Bunun için iki oyuncunun Unity oyuncu kimliği Unity'ye gider ve Unity'nin sunucuları IP adreslerini görür.</p>
<p>Odaya katılan oyuncunun telefonu, odayı kuranınkine takma adını, seçtiği şampiyonu ve yalnızca o odaya ait rastgele bir anahtarı gönderir; bu anahtar, bağlantı koparsa koltuğa başkasının değil, yalnızca onun dönebilmesi içindir. Koşu boyunca bu telefon saniyede 20 kez kumanda hareketlerini ve dokunuşlarını gönderir. Odayı kuran telefon koşuyu hesaplar ve öbür telefona saniyede 10 kez koşunun anlık durumunu gönderir: birimlerin ve mermilerin yeri, yönü, sağlığı ve ne yaptığı, kurulan yapılar, koşunun saati ve o ana kadar kazanılanlar. İki oyuncu birbirinin takma adını ve şampiyonunu görür. Bu bilgiler yalnızca koşu sürerken iki telefon arasında gider gelir; oyun bunları bir sunucuya kaydetmez. Sesli ya da yazılı sohbet yoktur. Birlikte koşunun sonucu birlikte oyun tablosuna gider (yukarıda).</p>
<h3>Satın almalar</h3>
<p>Oyunda bazı öğeleri (örneğin şampiyonları) gerçek parayla satın alabilirsin. Ödemeyi App Store ya da Google Play alır; kart bilgilerini hiç görmeyiz. Mağazadan yalnızca satın alma makbuzunu (hangi ürün, işlem numarası, zaman) alırız; öğeyi vermek için makbuzu telefonunda doğrularız. Analitik açıksa hangi ürünü aldığın Firebase Analytics'e de gider.</p>
<h3>Reklamlar</h3>
<p>Oyun, Unity LevelPlay aracılığıyla ironSource Ads, Unity Ads ve Google AdMob reklamları gösterir. Şu an yalnızca ödüllü reklamlar vardır: ikinci şans, kartları yeniden çekmek, koşu sonunda Taç'ı ikiye katlamak, düşen şampiyonu hemen kaldırmak ya da günlük sandık gibi bir ödül için izlemeyi kendin seçtiğin reklamlar. Geçiş reklamı ve banner reklam yoktur; geçiş reklamını açarsak bu politikayı önceden güncelleriz.</p>
<p>Bu servisler reklamları seçmek, göstermek, saymak ve dolandırıcılığı önlemek için IP adresini ve ona dayanan yaklaşık konumunu, cihaz bilgilerini (model, işletim sistemi, dil gibi), reklamlarla etkileşimini ve izin verdiysen reklam kimliğini (Android'de reklam kimliği; iOS'ta IDFA, yalnızca uygulama takibine izin verirsen) işler. Bunun için reklamlar telefonunda biraz bilgi saklar ve okur; örneğin aynı reklamın art arda gösterilmemesi ve sahte gösterimlerin ayıklanması için. Reklamlar kişiselleştirilmese de bu böyledir. Kişiselleştirilmiş reklamda reklam ortakları, ilgi alanlarını tahmin etmek için bu bilgileri başka uygulama ve sitelerden gelen bilgilerle birleştirebilir; kişiselleştirilmiş reklam olmadan reklamlar ilgi alanlarına göre seçilmez. Unity oyuncu kimliğini ve takma adını reklam ortaklarına vermeyiz. Analitik açıksa reklam gösterimlerinin gelirini (reklam ağı, reklam türü, tutar) Firebase Analytics'te ölçeriz.</p>
<h3>Analitik</h3>
<p>Oyunu geliştirmek ve zorluğunu dengelemek için Google Firebase Analytics kullanırız. Analytics; oyundaki etkileşimlerini (koşuların başlaması ve bitmesi, çağ atlamaları, seçilen kartlar, alınan yükseltmeler, görevler, sandıklar, reklam teklifleri ve izlenen reklamlar, satın almalar), cihaz ve uygulama bilgilerini (model, işletim sistemi, uygulama sürümü, dil), oyunun bu telefondaki kopyasına özgü bir kimliği ve IP adresinden çıkarılan yaklaşık konumu (ülke ve şehir düzeyinde) işler. Analytics reklam kimliğini toplamaz; bu bilgiler Unity oyuncu kimliğine ya da takma adına bağlanmaz. Türkiye'de, Avrupa Ekonomik Alanı'nda (AEA), Birleşik Krallık'ta ve İsviçre'de Analytics yalnızca izin verirsen çalışır; izin vermezsen hiç veri toplamaz.</p>
<h3>Çökme raporları</h3>
<p>Hataları bulup düzeltmek için Firebase Crashlytics kullanırız. Oyun çöktüğünde ya da bir hata kaydettiğinde Crashlytics; hata kaydını, teşhis bilgilerini (cihaz modeli, işletim sistemi ve uygulama sürümü, bellek durumu, zaman) ve rastgele bir kurulum kimliğini alır. AEA'da, Birleşik Krallık'ta ve İsviçre'de çökme raporları yalnızca izin verirsen gönderilir.</p>
<h3>Uzaktan ayarlar</h3>
<p>Firebase Remote Config ile oyunun bazı ayarlarını (örneğin reklam sınırlarını ve izin pencerelerinin hangi koşudan sonra çıkacağını) güncelleme yayınlamadan değiştiririz. Ayarlar herkes için aynıdır, kişiye göre seçilmez. Bunun için Firebase, oyunun bu kurulumuna özgü bir kimlik (Firebase kurulum kimliği) kullanır.</p>
<h3>İzin tercihlerin</h3>
<p>Verdiğin ya da vermediğin izinler telefonunda saklanır; böylece her açılışta yeniden sorulmaz ve reklam ortaklarına iletilebilir.</p>
<h3>Destek yazışmaları</h3>
<p>Bize e-posta yazarsan, adresini ve mesajını yalnızca cevap vermek ve isteğini yerine getirmek için kullanırız.</p>'''),
        ("hukuki-sebepler", "Hangi hukuki sebeple", table("Her amacın hukuki sebebi", ["Amaç", "KVKK", "GDPR (AEA, Birleşik Krallık, İsviçre)"], [
            ("Oyuncu hesabı, sıralama tabloları ve birlikte oyun", "Sözleşmenin kurulması ve ifası (m. 5/2-c)", "Sözleşme (m. 6/1-b)"),
            ("Satın almalar", "Sözleşmenin kurulması ve ifası (m. 5/2-c)", "Sözleşme (m. 6/1-b)"),
            ("Destek yazışmaları ve hak başvuruları", "Sözleşmenin ifası; hukuki yükümlülük (m. 5/2-c, ç)", "Sözleşme; hukuki yükümlülük (m. 6/1-b, c)"),
            ("Analitik", "Açık rıza (m. 5/1)", "Rıza (m. 6/1-a)"),
            ("Kişiselleştirilmiş reklam", "Açık rıza (m. 5/1)", "Rıza (m. 6/1-a), Google'ın rıza mesajıyla"),
            ("Reklamların gösterilmesi, sayılması, dolandırıcılığın önlenmesi", "Meşru menfaat (m. 5/2-f)", "Meşru menfaat (m. 6/1-f); telefona bilgi yazılması ve okunması rıza mesajındaki seçimine göre"),
            ("Çökme raporları", "Meşru menfaat (m. 5/2-f)", "Rıza (m. 6/1-a)"),
            ("Uzaktan ayarlar", "Meşru menfaat (m. 5/2-f)", "Meşru menfaat (m. 6/1-f)"),
            ("Yetkili makamların yasal talepleri", "Kanunlarda öngörülme; hukuki yükümlülük (m. 5/2-a, ç)", "Hukuki yükümlülük (m. 6/1-c)"),
        ]) + '''
<p>Meşru menfaatimiz, oyunu çalışır, güvenli, dengeli ve ücretsiz tutmaktır. Bu işlemeye itiraz edebilirsin.</p>
<p><strong>Diğer ülkelerde</strong> analitik ve çökme raporları meşru menfaatimize dayanır; kişiselleştirilmiş reklam, telefonunun ayarlarına (iOS'ta takip izni, Android'de reklam kimliği) ve ülkenin yasasının tanıdığı vazgeçme haklarına göre çalışır. Analitiği Ayarlar → Gizlilik seçenekleri'nden kapatabilirsin.</p>
<p><strong>Zorunlu olan ve olmayan.</strong> Oyuncu hesabı ve sıralama tabloları oyunun parçasıdır: internete bağlıyken skorların takma adınla kendiliğinden tablolara gider. Birlikte oyunu kullanıp kullanmamak senin seçimindir. Analitik, izin sorulan yerlerde çökme raporları ve kişiselleştirilmiş reklam isteğe bağlıdır; reddetmen oyunu oynamanı engellemez.</p>
<p><strong>Otomatik kararlar.</strong> Hakkında hukuki ya da benzer önemde sonuç doğuran, yalnızca otomatik işlemeye dayanan bir karar vermeyiz. Kişiselleştirilmiş reklama izin verdiysen reklam ortakları ilgi alanlarını tahmin etmek için profil oluşturur.</p>'''),
        ("izinler", "İzinleri nerede ve nasıl soruyoruz", '''
<ul>
<li><strong>Türkiye:</strong> oyun kendi izin kartlarında, her birini gerektiği ilk anda sorar, açılışta sormaz: analitiği ilk koşularından birini bitirip ana ekrana dönerken, kişiselleştirilmiş reklamı ilk reklamdan önce. Bunlar ayrı sorulardır; izin vermezsen ikisi de kapalı kalır.</li>
<li><strong>AEA, Birleşik Krallık ve İsviçre:</strong> oyunun izin kartı analitiği ve çökme raporlarını ilk koşularından birini bitirip ana ekrana dönerken sorar; Google'ın rıza mesajı reklam ortaklarını ve reklam kişiselleştirmesini ilk reklamdan önce sorar. Reklamlar yalnız orada kabul edersen kişiselleştirilir. Google'ın mesajı gösterilemezse ya da kabul etmezsen reklamlar kişiselleştirilmez; ödül için reklam izlemeye yine devam edebilirsin.</li>
<li><strong>ABD'nin gizlilik yasası olan eyaletleri:</strong> Google'ın eyalet mesajıyla, bilgilerinin kişiselleştirilmiş reklam için kullanılmasını (yasanın deyişiyle "satılmasını" ya da "paylaşılmasını") reddedebilirsin.</li>
<li><strong>iOS:</strong> reklam kimliği (IDFA) yalnızca Apple'ın uygulama takibi sorusuna izin verirsen kullanılır. Bu soru, oyunun kısa bir açıklamasından sonra ve yalnızca kişiselleştirilmiş reklama izin verdiysen gelir; yaşın küçükse hiç sorulmaz.</li>
<li><strong>İzin yaşının altındakiler</strong> (Türkiye'de 18; AEA'da ve Birleşik Krallık'ta ülkeye göre 13–16; diğer ülkelerde 16): izin sorulmaz; analitik ve kişiselleştirilmiş reklam kapalı kalır.</li>
</ul>
<p>Seçimini istediğin an, her ülkede, Ayarlar → <strong>Gizlilik seçenekleri</strong>'nden değiştirebilirsin. Burada bu politikanın ve kullanım koşullarının bağlantıları ve yaşın küçük değilse analitik anahtarı bulunur; Türkiye'de kişiselleştirilmiş reklam, AEA'da, Birleşik Krallık'ta ve İsviçre'de çökme raporları ve Google'ın mesajı açılabildiğinde reklam ayarları, ABD'de "satış" ya da "paylaşım"ı reddetme de buradadır. Her ülkede telefonunun ayarlarını da kullanabilirsin: iOS'ta Ayarlar → Gizlilik ve Güvenlik → Takip'ten oyunun takip iznini kapatabilir, Android'de telefon ayarlarının reklamlar bölümünden reklam kimliğini silebilir ya da sıfırlayabilirsin. İznini geri alman, o ana kadar yapılan işlemeyi etkilemez.</p>'''),
        ("alicilar", "Kimler alır", '''
<p>Bilgilerini kimseye para karşılığında satmayız. Yukarıdaki işler için bilgiler şu şirketlere gider:</p>
<ul>
<li><strong>Google</strong> (Google LLC ve bağlı şirketleri). Firebase Crashlytics, Remote Config ve Analytics'te Google, bilgileri bizim adımıza ve talimatımızla işleyen <strong>veri işleyendir</strong>. AdMob'da ve Google Play'de Google, bilgileri kendi amaçları için de kullanan ayrı bir <strong>veri sorumlusudur</strong>. <a href="https://policies.google.com/privacy">Google Gizlilik Politikası</a>, <a href="https://firebase.google.com/support/privacy">Firebase'de gizlilik</a>, <a href="https://policies.google.com/technologies/partner-sites">Google'ın, hizmetlerini kullanan uygulamalardan gelen bilgileri nasıl kullandığı</a>.</li>
<li><strong>Unity</strong> (Unity Technologies ve bağlı şirketleri; ironSource bir Unity şirketidir): oyuncu hesabı, sıralama tabloları ve birlikte oyunun oda ve aktarım hizmetleri için Unity Gaming Services; reklamlar için LevelPlay, Unity Ads ve ironSource Ads. Unity, reklam verilerinin ayrı bir veri sorumlusudur. <a href="https://unity.com/legal/game-player-and-app-user-privacy-policy">Unity'nin oyuncu ve uygulama kullanıcısı gizlilik politikası</a>.</li>
<li><strong>Apple</strong> (Apple Inc. ve bağlı şirketleri): App Store ve satın almalar; Apple ayrı bir veri sorumlusudur. <a href="https://www.apple.com/legal/privacy/">Apple Gizlilik Politikası</a>.</li>
<li><strong>Yöncü Bilişim Çözümleri</strong> (Türkiye): bize yazdığın e-postaları barındıran posta hizmeti. Bizim adımıza işleyen <strong>veri işleyendir</strong>.</li>
</ul>
<p><strong>Diğer oyuncular.</strong> Sıralama tablolarında bütün oyuncular takma adını, skorunu ve koşunun haritasını, kademesini, şampiyonunu ve süresini görür. Birlikte oyunda ortağın takma adını ve şampiyonunu görür. Unity oyuncu kimliğin oyunda kimseye gösterilmez.</p>
<p>Bir yasa ya da yetkili bir makamın kararı gerektirirse bilgileri yetkili kurum ve kuruluşlarla da paylaşırız.</p>'''),
        ("yurt-disi", "Yurt dışına aktarım", '''
<p>Bilgilerin Türkiye dışında işlenir: oyuncu hesabın, sıralama tabloları ve birlikte oyunun bağlantısı Unity'nin; analitik, çökme raporları, uzaktan ayarlar ve reklam verileri Google'ın ve Unity'nin başta Amerika Birleşik Devletleri olmak üzere çeşitli ülkelerdeki sunucularında. Bu aktarımlar yukarıda yazılan amaçlarla ve yalnızca yukarıdaki şirketlere yapılır. Türkiye'den yurt dışına aktarım KVKK'nın 9. maddesine tabidir.</p>
<p>AEA'daki, Birleşik Krallık'taki ve İsviçre'deki oyuncular için ABD'ye aktarımlar, alıcı sertifikalıysa (Google gibi) AB-ABD Veri Gizliliği Çerçevesi'ne ve onun Birleşik Krallık ve İsviçre uzantılarına, değilse (Unity gibi) Avrupa Komisyonu'nun standart sözleşme hükümlerine dayanır. Bu güvencelerin bir kopyasını bize yazarak isteyebilirsin.</p>'''),
        ("saklama", "Ne kadar saklıyoruz", '''
<ul>
<li><strong>Telefonundaki kayıt, yaş grubun ve izin tercihlerin:</strong> telefonunda, oyunu kaldırana kadar.</li>
<li><strong>Unity oyuncu hesabın:</strong> silinmesini isteyene kadar (<a href="#silme">verilerini silmek</a>).</li>
<li><strong>Sıralama tabloları:</strong> haftalık tablolar her pazartesi, günlük koşu tablosu her gün sıfırlanır; eski dönemin satırları oyunda gösterilmez. Unity'de kalan eski satırların, silinmesini istediğinde hesabınla birlikte silinir.</li>
<li><strong>Birlikte oyun:</strong> koşunun bilgileri koşu bitince oyun tarafından saklanmaz.</li>
<li><strong>Analitik:</strong> olay verileri en geç 14 ay sonra silinir. Bunlardan üretilen, kimseyi tanıtmayan toplu sayılar (örneğin günlük oyuncu sayısı) daha uzun kalabilir.</li>
<li><strong>Çökme raporları:</strong> 90 gün.</li>
<li><strong>Firebase kurulum kimliği:</strong> 270 gün kullanılmazsa Firebase tarafından silinir.</li>
<li><strong>Reklam ortakları:</strong> kendi politikalarındaki sürelerle (bağlantılar yukarıda).</li>
<li><strong>Satın almalar:</strong> aldığın öğeler telefonundaki kaydın parçası olarak saklanır. Apple ve Google kendi satın alma kayıtlarını kendi politikalarına göre tutar.</li>
<li><strong>Destek yazışmaları:</strong> iş bittikten sonra en geç bir yıl içinde silinir.</li>
</ul>
<p>Süre dolunca bilgiler silinir ya da kimseyi tanıtmayacak biçimde anonim hâle getirilir.</p>'''),
        ("haklar", "Hakların", f'''
<p>KVKK'nın 11. maddesine göre şu hakların var: kişisel verilerinin işlenip işlenmediğini öğrenme; işlendiyse bilgi isteme; işleme amacını ve amaca uygun kullanılıp kullanılmadığını öğrenme; yurt içinde ya da yurt dışında kimlere aktarıldığını bilme; eksik ya da yanlışsa düzeltilmesini isteme; kanundaki şartlar varsa silinmesini ya da yok edilmesini isteme; düzeltme ve silme işlemlerinin bilgilerin aktarıldığı kişilere bildirilmesini isteme; yalnızca otomatik sistemlerle yapılan bir analizin aleyhine bir sonuç doğurmasına itiraz etme ve kanuna aykırı işleme yüzünden zarara uğradıysan zararının giderilmesini isteme.</p>
<p>AEA'da, Birleşik Krallık'ta ya da İsviçre'deysen GDPR ve benzeri yasalara göre bilgilerine erişme, düzeltilmesini ya da silinmesini isteme, işlemenin kısıtlanmasını isteme, bilgilerini taşınabilir bir biçimde alma, meşru menfaate dayanan işlemeye itiraz etme ve verdiğin rızayı istediğin an geri alma hakların da var. Yaşadığın ülkenin yasası sana başka haklar da tanıyorsa (örneğin Brezilya'da LGPD), onları da aynı yoldan kullanabilirsin.</p>
<h3>Nasıl başvurursun</h3>
<ul>
<li><strong>E-postayla:</strong> {mailto(to=PRIVACY_MAIL)} adresine yaz. Unity'deki bilgilerini bulabilmemiz için sıralama ekranında kendi satırında görünen takma adını (örneğin Monarch 1234) ve hangi tabloda, yaklaşık ne zaman oynadığını ekle.</li>
<li><strong>Yazılı olarak:</strong> posta adresimizi e-postayla isteyebilirsin.</li>
</ul>
<p>Başvurunu en geç 30 gün içinde, ücretsiz ve yazılı olarak (e-postayla) cevaplarız. Kimliğinden emin olmamız gerekirse ek bilgi isteyebiliriz.</p>
<p><strong>Şikâyet.</strong> Başvurun reddedilirse, cevabımızı yetersiz bulursan ya da süresinde cevap vermezsek, cevabı öğrendiğin tarihten itibaren 30 gün ve her hâlde başvuru tarihinden itibaren 60 gün içinde <a href="https://www.kvkk.gov.tr">Kişisel Verileri Koruma Kurulu</a>'na şikâyette bulunabilirsin. Avrupa'daysan yaşadığın ülkenin veri koruma otoritesine şikâyette bulunabilirsin.</p>'''),
        ("abd", "ABD'deki oyuncular", '''
<p>Bilgilerini para karşılığında satmayız. Ancak ABD'nin bazı eyalet yasaları (Kaliforniya'nın CCPA'sı gibi), reklam ortaklarının kişiselleştirilmiş reklam için tanımlayıcıları almasını "satış" ya da "paylaşım" sayar. Bu yasal anlamda, kişiselleştirilmiş reklam için Unity'ye ve Google'a şu kategorilerdeki bilgileri "satmış" ya da "paylaşmış" sayılabiliriz: tanımlayıcılar (reklam kimliği, IP adresi), uygulama içi etkinlik (reklamlarla etkileşim) ve yaklaşık konum. Bunu oyunun Ayarlar → Gizlilik seçenekleri satırından ya da telefonunun reklam ayarlarından reddedebilirsin.</p>
<p>Topladığımız bilgi kategorileri, kaynakları (sen ve telefonun), amaçları ve saklama süreleri yukarıdaki bölümlerde. Hassas kişisel bilgi toplamayız. 16 yaşından küçüklerin bilgilerini bilerek satmaz ya da paylaşmayız.</p>
<p>Eyaletinin yasası sana hangi bilgileri topladığımızı öğrenme, düzeltilmesini ya da silinmesini isteme, satışı ve paylaşımı reddetme ve reddedilen bir talebe itiraz etme hakları verebilir. Bunun için bize e-postayla yazman yeterli. Bu haklarını kullandığın için sana farklı davranmayız.</p>'''),
        ("silme", "Verilerini silmek", f'''
<p><strong>Telefonundaki kayıt.</strong> Oyunu telefonundan kaldırırsan ilerlemen, ayarların ve izin tercihlerin silinir. Bu, Unity'deki oyuncu hesabını ve tablolardaki satırlarını silmez.</p>
<p><strong>Unity oyuncu hesabın ve tablo satırların.</strong> {mailto("Monarch Rush veri silme", PRIVACY_MAIL)} adresine konusu <strong>Monarch Rush veri silme</strong> olan bir e-posta gönder ve sıralama ekranında kendi satırında görünen takma adını (örneğin Monarch 1234), hangi tabloda ve yaklaşık ne zaman oynadığını ekle. Hesabını bu bilgilerle bulur, Unity oyuncu hesabını ve tablolardaki satırlarını en geç 30 gün içinde siler, bittiğinde sana e-postayla haber veririz. Takma adını bilmiyorsan hangi hesabın senin olduğunu bulamayabiliriz; bu yüzden oyunu kaldırmadan önce yazman iyi olur.</p>
<p><strong>Kalanlar.</strong> Firebase Analytics ve Crashlytics kayıtları Unity hesabına değil, oyunun telefondaki kopyasına özgü kimliklere bağlıdır ve yukarıdaki sürelerle kendiliğinden silinir. Reklam ortakları reklam için işledikleri bilgileri kendi politikalarına göre saklar ve siler; telefonunun ayarlarından reklam kimliğini silebilir ya da sıfırlayabilirsin. Apple ve Google satın alma kayıtlarını kendi politikalarına göre tutar. Silme için bize yazdıysan yazışmamız iş bittikten sonra en geç bir yıl içinde silinir.</p>'''),
        ("cocuklar", "Çocuklar ve gençler", f'''
<p>Monarch Rush 13 yaş ve üzeri içindir; 13 yaşından küçük çocuklara yönelik değildir. Oyun doğum yılını gerektiği ilk anda (bir izin sormadan ya da Taçla sandık açmadan önce) sorar ve buna göre davranır; "Söylemek istemiyorum" diyen küçük sayılır:</p>
<ul>
<li><strong>İzin yaşının altındaysan (Türkiye'de 18; AEA'da ve Birleşik Krallık'ta ülkene göre 13 ile 16 arası, örneğin Birleşik Krallık'ta 13, Fransa'da 15, Almanya'da 16; diğer ülkelerde 16):</strong> izin sorulmaz; analitik ve kişiselleştirilmiş reklam kapalı kalır, iOS'ta takip sorusu gösterilmez. AEA'da, Birleşik Krallık'ta ve İsviçre'de çökme raporları da gönderilmez. Reklamlar ilgi alanlarına göre seçilmez.</li>
<li><strong>13 yaşından küçüksen:</strong> bunlara ek olarak reklam ortaklarına seni çocuk olarak işlemeleri bildirilir.</li>
<li><strong>18 yaşından küçüksen ya da yaşını söylemediysen:</strong> Taçla sandık açamazsın (<a href="{u("mr-terms", "tr")}">kullanım koşulları</a>).</li>
</ul>
<p>13 yaşından küçük bir çocuğun bilgilerinin bize ulaştığını düşünüyorsan {mailto(to=PRIVACY_MAIL)} adresine yaz; bilgileri sileriz.</p>'''),
        ("guvenlik", "Güvenlik", '''
<p>Hesap, sıralama, analitik ve reklam bilgileri telefonunla sunucular arasında şifreli bağlantıyla (HTTPS/TLS) gider. Kart bilgilerini hiç görmeyiz. Bir veri ihlali olursa yasaların istediği şekilde Kurul'a ve gerekirse sana haber veririz.</p>'''),
        ("degisiklikler", "Değişiklikler", '''
<p>Bu politikayı değiştirirsek güncel hâlini bu sayfada, yeni tarihiyle yayınlarız. Yeni bir amaç izin gerektiriyorsa iznini yeniden sorarız.</p>'''),
    ],
    "en": [
        ("scope", "What this policy covers", f'''
<p>This policy covers Symbol Interactive's mobile game <strong>Monarch Rush</strong> on iOS and Android, test versions included: what information it processes and why, who receives it, how long it is kept and what your rights are. It is our privacy notice under Türkiye's Personal Data Protection Law No. 6698 (KVKK) and the information the GDPR requires for players in Europe.</p>
<p>Star Jars Sort Deluxe has its own <a href="{u("privacy", "en")}">privacy policy</a>. For this website (symbolinteractive.com.tr) itself, the <a href="{u("privacy", "en")}#site">"This website" section</a> of that page applies.</p>'''),
        ("controller", "Data controller and contact", f'''
<p>The data controller is <strong>{CONTROLLER}</strong>, an individual developer making games as Symbol Interactive, Aydın, Türkiye.</p>
<p>For any question or request: {mailto(to=PRIVACY_MAIL)}. If you want to apply in writing by post, ask us for our postal address by email.</p>'''),
        ("information", "What information we process, and why", '''
<p>Information is collected automatically while the game runs, through the game and the service providers' libraries (SDKs) inside it; and by email if you write to us. Which information is processed where and on what basis is in <a href="#legal-bases">legal bases</a> and <a href="#consent">consent</a>.</p>
<h3>Your save on your phone</h3>
<p>Your progress (your account level, your Taç and Medals, the champions you've unlocked, your add-ons, your quests and your best scores), your settings and your consent choices are kept on your phone. There is no cloud save: the game doesn't send this save to us or to any server. If you remove the game from your phone, the save is deleted too.</p>
<h3>Age question</h3>
<p>The game asks for your year of birth the first time it needs it: before asking for a permission, or when you want to open a chest with Taç. You can also say "I'd rather not say". Only your age group (under 13, under the age of consent, or older; the age of consent is 18 in Türkiye, your country's own between 13 and 16 in the EEA and the UK, and 16 elsewhere) and whether you are 18 or over are kept on your phone. Your year of birth is never sent anywhere, and your age group doesn't reach us either. Ad partners receive only a signal, so that they choose ads accordingly (<a href="#children">children and teenagers</a>).</p>
<h3>Player account</h3>
<p>For the leaderboards and co-op, the game creates an anonymous player account for you in Unity Gaming Services (Unity Authentication): when your first score is sent, when you open the leaderboards or when you join co-op. All this account has is a random player ID given by Unity; this ID and a session token are kept on your phone. We don't ask you for a name, email or any other account details, and the account isn't linked to an Apple, Google or any other account. As with any internet connection, Unity's servers see your IP address at this point.</p>
<h3>Leaderboards</h3>
<p>The game has four leaderboards: the weekly board (the number of enemies you fell in normal runs), the daily run board (the daily run's score), the weekly challenge board (the challenge's score) and the co-op board (the number of enemies felled in co-op runs). Whenever a run that lasted at least 30 seconds ends, the game sends its result to the board it belongs to by itself; when you open the game, it also sends the current period's best scores again. A board keeps each player's best score in the period. What is sent: your Unity player ID, your nickname, your score, the run's map, tier, champion and length, and which week or day it belongs to.</p>
<p>The game gives you your nickname: "Monarch" and four digits (for example Monarch 1234). It is made from a random number kept on your phone; your real name and other information about you are not used, and there are no typed names. The top 50 lines of each board are shown to all players with the nickname, score, map, tier, champion and run length; you also see your own line. The weekly boards reset every Monday, and the daily run board every day, at 00:00 (UTC); lines from earlier periods are not shown in the game.</p>
<h3>Co-op</h3>
<p>In a two-player co-op run, one of you creates a room; Unity gives the room a code, and the other joins by entering it. There is no random matchmaking: someone who doesn't know the code can't enter the room. The room is managed by Unity's session service (Multiplayer Services), and the two phones connect to each other through Unity's relay servers (Relay). For this, both players' Unity player IDs go to Unity, and Unity's servers see their IP addresses.</p>
<p>The joining player's phone sends the phone that created the room the player's nickname, the champion they picked and a random key that belongs to that room only; the key is there so that, if the connection drops, only that player, and nobody else, can take the seat again. During the run, this phone sends its joystick movements and taps 20 times a second. The phone that created the room runs the game and sends the other phone the run's current state 10 times a second: the position, facing, health and action of units and projectiles, the buildings built, the run's clock and what has been earned so far. The two players see each other's nickname and champion. This information travels between the two phones only while the run lasts; the game doesn't save it to any server. There is no voice or text chat. The result of a co-op run goes to the co-op board (above).</p>
<h3>Purchases</h3>
<p>You can buy some items in the game (champions, for example) with real money. The App Store or Google Play takes the payment; we never see your card details. From the store we receive only the purchase receipt (which product, the transaction ID, the time), which we check on your phone to give you the item. If analytics is on, which product you bought also goes to Firebase Analytics.</p>
<h3>Ads</h3>
<p>The game shows ads from ironSource Ads, Unity Ads and Google AdMob through Unity LevelPlay. At present there are only rewarded ads: ads you choose to watch for a reward, such as a second chance, redrawing the cards, doubling the Taç at the end of a run, raising a fallen champion at once, or the daily chest. There are no interstitial ads and no banner ads; if we turn interstitial ads on, we will update this policy first.</p>
<p>To choose, show and count ads and to prevent fraud, these services process your IP address and the approximate location it suggests, device information (such as model, operating system and language), how you interact with ads and, if you allow it, your advertising ID (the advertising ID on Android; the IDFA on iOS, only if you allow app tracking). For this, ads store and read a little information on your phone, for example so the same ad isn't shown again and again and fake impressions are filtered out; this happens even when ads aren't personalised. For personalised ads, ad partners may combine this with information from other apps and websites to guess your interests; without personalisation, ads are not chosen by your interests. We never give your Unity player ID or nickname to ad partners. If analytics is on, we measure ad revenue (ad network, ad format, amount) in Firebase Analytics.</p>
<h3>Analytics</h3>
<p>To improve the game and balance its difficulty we use Google Firebase Analytics. Analytics processes how you interact with the game (runs started and finished, age-ups, cards picked, upgrades bought, quests, chests, ad offers and ads watched, purchases), device and app information (model, operating system, app version, language), an ID unique to the game's copy on this phone, and the approximate location derived from your IP address (country and city level). Analytics does not collect the advertising ID, and this information is not linked to your Unity player ID or nickname. In Türkiye, the European Economic Area (EEA), the UK and Switzerland, Analytics runs only if you allow it; if you don't, it collects nothing.</p>
<h3>Crash reports</h3>
<p>To find and fix bugs we use Firebase Crashlytics. When the game crashes or logs an error, Crashlytics receives the error log, diagnostic information (device model, operating system and app version, memory state, time) and a random installation ID. In the EEA, the UK and Switzerland, crash reports are sent only if you allow it.</p>
<h3>Remote settings</h3>
<p>With Firebase Remote Config we change some of the game's settings (for example ad limits, and after which run the consent windows appear) without releasing an update. The settings are the same for everyone, not chosen per person. For this, Firebase uses an ID unique to this installation of the game (the Firebase installation ID).</p>
<h3>Your consent choices</h3>
<p>The permissions you give or refuse are stored on your phone, so that you aren't asked at every launch and so that they can be passed on to ad partners.</p>
<h3>Support emails</h3>
<p>If you write to us, we use your address and message only to answer you and carry out your request.</p>'''),
        ("legal-bases", "Legal bases", table("The legal basis for each purpose", ["Purpose", "KVKK", "GDPR (EEA, UK, Switzerland)"], [
            ("Player account, leaderboards and co-op", "Entering into and performing a contract (Art. 5(2)(c))", "Contract (Art. 6(1)(b))"),
            ("Purchases", "Entering into and performing a contract (Art. 5(2)(c))", "Contract (Art. 6(1)(b))"),
            ("Support emails and rights requests", "Performing a contract; legal obligation (Art. 5(2)(c), (ç))", "Contract; legal obligation (Art. 6(1)(b), (c))"),
            ("Analytics", "Explicit consent (Art. 5(1))", "Consent (Art. 6(1)(a))"),
            ("Personalised ads", "Explicit consent (Art. 5(1))", "Consent (Art. 6(1)(a)), through Google's consent message"),
            ("Showing and counting ads, preventing fraud", "Legitimate interests (Art. 5(2)(f))", "Legitimate interests (Art. 6(1)(f)); storing and reading information on the phone follows your choice in the consent message"),
            ("Crash reports", "Legitimate interests (Art. 5(2)(f))", "Consent (Art. 6(1)(a))"),
            ("Remote settings", "Legitimate interests (Art. 5(2)(f))", "Legitimate interests (Art. 6(1)(f))"),
            ("Lawful requests from authorities", "Required by law; legal obligation (Art. 5(2)(a), (ç))", "Legal obligation (Art. 6(1)(c))"),
        ]) + '''
<p>Our legitimate interest is keeping the game working, safe, balanced and free to play. You can object to this processing.</p>
<p><strong>In other countries</strong> analytics and crash reports rely on our legitimate interests; personalised ads follow your phone's settings (app tracking on iOS, the advertising ID on Android) and the opt-out rights your country's law gives you. You can turn analytics off in Settings → Privacy options.</p>
<p><strong>What is required and what is not.</strong> The player account and the leaderboards are part of the game: while you are online, your scores go to the leaderboards under your nickname by themselves. Whether you play co-op is your choice. Analytics, crash reports where we ask, and personalised ads are optional; refusing them doesn't stop you playing.</p>
<p><strong>Automated decisions.</strong> We make no decision based solely on automated processing that has legal or similarly significant effects on you. If you allow personalised ads, ad partners build a profile to guess your interests.</p>'''),
        ("consent", "Where and how we ask for consent", '''
<ul>
<li><strong>Türkiye:</strong> the game asks on its own consent cards, each at the moment it's first needed, and neither at launch: analytics on your way back to the main screen after one of your first runs, personalised ads before the first ad. They are separate questions, and both are off unless you allow them.</li>
<li><strong>EEA, UK and Switzerland:</strong> the game's consent card asks about analytics and crash reports on your way back to the main screen after one of your first runs; Google's consent message asks about ad partners and ad personalisation before the first ad. Ads are personalised only if you agree there. If Google's message can't be shown, or you don't agree, ads are not personalised, and you can still watch an ad for a reward.</li>
<li><strong>US states with privacy laws:</strong> Google's state message lets you opt out of your information being used for personalised ads (a "sale" or "sharing" in those laws' words).</li>
<li><strong>iOS:</strong> the advertising ID (IDFA) is used only if you allow app tracking when Apple's prompt asks. The prompt comes after a short explanation from the game, and only if you allowed personalised ads; if you are under age, it is never shown.</li>
<li><strong>Under the age of consent</strong> (18 in Türkiye; 13–16 by country in the EEA and the UK; 16 elsewhere): no consent is asked; analytics and personalised ads stay off.</li>
</ul>
<p>You can change your choice at any time in Settings → <strong>Privacy options</strong>, in every country. It holds the links to this policy and the terms and, unless you are under age, the analytics switch; in Türkiye also personalised ads, in the EEA, the UK and Switzerland also crash reports and, when Google's message is available, ad settings, in the US also the opt-out from "sale" or "sharing". Everywhere, you can also use your phone's settings: on iOS, turn off tracking for the game in Settings → Privacy &amp; Security → Tracking; on Android, delete or reset your advertising ID in the ads section of your phone's settings. Withdrawing consent does not affect processing that took place before.</p>'''),
        ("recipients", "Who receives it", '''
<p>We don't sell your information to anyone for money. For the purposes above, information goes to these companies:</p>
<ul>
<li><strong>Google</strong> (Google LLC and its affiliates). For Firebase Crashlytics, Remote Config and Analytics, Google is our <strong>processor</strong>, acting on our behalf and instructions. For AdMob and Google Play, Google is a separate <strong>controller</strong> that also uses information for its own purposes. <a href="https://policies.google.com/privacy">Google Privacy Policy</a>, <a href="https://firebase.google.com/support/privacy">Privacy and security in Firebase</a>, <a href="https://policies.google.com/technologies/partner-sites">How Google uses information from sites or apps that use its services</a>.</li>
<li><strong>Unity</strong> (Unity Technologies and its affiliates; ironSource is a Unity company): Unity Gaming Services for the player account, the leaderboards and co-op's room and relay services; LevelPlay, Unity Ads and ironSource Ads for ads. Unity is a separate controller of ad data. <a href="https://unity.com/legal/game-player-and-app-user-privacy-policy">Unity Game Player and App User Privacy Policy</a>.</li>
<li><strong>Apple</strong> (Apple Inc. and its affiliates): the App Store and purchases; Apple is a separate controller. <a href="https://www.apple.com/legal/privacy/">Apple Privacy Policy</a>.</li>
<li><strong>Yöncü Bilişim Çözümleri</strong> (Türkiye): the mail service that hosts the emails you send us. It is our <strong>processor</strong>, acting on our behalf.</li>
</ul>
<p><strong>Other players.</strong> On the leaderboards, all players see your nickname, your score and the run's map, tier, champion and length. In co-op, your partner sees your nickname and champion. Your Unity player ID is not shown to anyone in the game.</p>
<p>If a law or a decision of a competent authority requires it, we also share information with the competent authorities.</p>'''),
        ("transfers", "Transfers abroad", '''
<p>Your information is processed outside Türkiye: your player account, the leaderboards and the co-op connection on Unity's servers, and analytics, crash reports, remote settings and ad data on Google's and Unity's servers, in several countries, mainly the United States. These transfers are made for the purposes above and only to the companies above. Transfers from Türkiye are subject to Article 9 of the KVKK.</p>
<p>For players in the EEA, the UK and Switzerland, transfers to the United States rely on the EU-US Data Privacy Framework and its UK and Swiss extensions where the recipient is certified (such as Google), and otherwise on the European Commission's standard contractual clauses (such as Unity). You can ask us for a copy of these safeguards.</p>'''),
        ("retention", "How long we keep it", '''
<ul>
<li><strong>Your save on your phone, your age group and your consent choices:</strong> on your phone, until you remove the game.</li>
<li><strong>Your Unity player account:</strong> until you ask us to delete it (<a href="#deleting">deleting your data</a>).</li>
<li><strong>Leaderboards:</strong> the weekly boards reset every Monday and the daily run board every day; lines from earlier periods are not shown in the game. Earlier lines still held by Unity are deleted with your account when you ask us to delete it.</li>
<li><strong>Co-op:</strong> the game doesn't keep a run's information once the run ends.</li>
<li><strong>Analytics:</strong> event data is deleted after 14 months at the latest. Aggregate figures made from it that identify no one (daily player counts, for example) may be kept longer.</li>
<li><strong>Crash reports:</strong> 90 days.</li>
<li><strong>Firebase installation ID:</strong> deleted by Firebase after 270 days without use.</li>
<li><strong>Ad partners:</strong> for the periods in their own policies (linked above).</li>
<li><strong>Purchases:</strong> the items you bought are kept as part of the save on your phone. Apple and Google keep their own purchase records under their own policies.</li>
<li><strong>Support emails:</strong> deleted within a year of the matter being closed.</li>
</ul>
<p>When a period ends, the information is deleted or made anonymous so that it identifies no one.</p>'''),
        ("rights", "Your rights", f'''
<p>Under Article 11 of the KVKK you can: learn whether your personal data is processed; if it is, ask for information about it; learn why it is processed and whether it is used for that purpose; know who receives it in Türkiye or abroad; have it corrected if it is incomplete or wrong; have it deleted or destroyed where the law's conditions are met; have corrections and deletions passed on to whoever received it; object to a result against you that comes solely from automated analysis; and claim compensation if unlawful processing has harmed you.</p>
<p>If you are in the EEA, the UK or Switzerland, the GDPR and similar laws also give you the right to access your information, have it corrected or deleted, restrict its processing, receive it in a portable format, object to processing based on legitimate interests and withdraw your consent at any time. If the law where you live gives you other rights (for example the LGPD in Brazil), you can use them the same way.</p>
<h3>How to apply</h3>
<ul>
<li><strong>By email:</strong> write to {mailto(to=PRIVACY_MAIL)}. So that we can find your information at Unity, include the nickname shown on your own line in the leaderboards (for example Monarch 1234), and which board you played on and roughly when.</li>
<li><strong>In writing:</strong> ask us for our postal address by email.</li>
</ul>
<p>We answer within 30 days, free of charge, in writing (by email). If we need to be sure who you are, we may ask for more information.</p>
<p><strong>Complaints.</strong> If your application is refused, you find our answer inadequate or we don't answer in time, you can complain to the <a href="https://www.kvkk.gov.tr">Personal Data Protection Board</a> in Türkiye within 30 days of learning our answer, and in any case within 60 days of your application. If you are in Europe, you can complain to the data protection authority of the country you live in.</p>'''),
        ("us", "Players in the United States", '''
<p>We don't sell your information for money. But some US state laws (such as California's CCPA) count ad partners receiving identifiers for personalised advertising as a "sale" or "sharing". In that legal sense, we may "sell" or "share" these categories of information with Unity and Google for personalised ads: identifiers (advertising ID, IP address), in-app activity (how you interact with ads) and approximate location. You can opt out in the game's Settings → Privacy options row, or in your phone's ad settings.</p>
<p>The categories of information we collect, their sources (you and your phone), purposes and retention periods are in the sections above. We collect no sensitive personal information. We do not knowingly sell or share the information of anyone under 16.</p>
<p>Your state's law may give you the right to know what information we collect, to have it corrected or deleted, to opt out of sale and sharing, and to appeal a refused request. Just email us. We won't treat you differently for using these rights.</p>'''),
        ("deleting", "Deleting your data", f'''
<p><strong>The save on your phone.</strong> If you remove the game from your phone, your progress, settings and consent choices are deleted. This does not delete your Unity player account or your lines on the leaderboards.</p>
<p><strong>Your Unity player account and leaderboard lines.</strong> Email {mailto("Monarch Rush data deletion", PRIVACY_MAIL)} with the subject line <strong>Monarch Rush data deletion</strong> and include the nickname shown on your own line in the leaderboards (for example Monarch 1234), which board it was on and roughly when you played. We find your account with these details, delete your Unity player account and your leaderboard lines within 30 days and email you when it's done. If you don't know your nickname, we may not be able to find which account is yours, so it's best to write to us before you remove the game.</p>
<p><strong>What remains.</strong> Records in Firebase Analytics and Crashlytics are tied not to your Unity account but to IDs unique to the game's copy on your phone, and they are deleted on their own after the periods above. Ad partners keep and delete what they processed for ads under their own policies; you can delete or reset your advertising ID in your phone's settings. Apple and Google keep records of your purchases under their own policies. If you wrote to us to delete your data, the emails we exchanged are deleted within a year of the matter being closed.</p>'''),
        ("children", "Children and teenagers", f'''
<p>Monarch Rush is for ages 13 and up; it is not directed at children under 13. The game asks for your year of birth the first time it needs it (before asking for a permission or before you open a chest with Taç) and acts on it; "I'd rather not say" counts as under age:</p>
<ul>
<li><strong>If you are under the age of consent (18 in Türkiye; in the EEA and the UK your country's own, between 13 and 16, for example 13 in the UK, 15 in France, 16 in Germany; 16 elsewhere):</strong> no consent is asked; analytics and personalised ads stay off and the iOS tracking prompt is not shown. In the EEA, the UK and Switzerland crash reports are not sent either. Ads are not chosen by your interests.</li>
<li><strong>Under 13:</strong> in addition, ad partners are told to treat you as a child.</li>
<li><strong>Under 18, or if you haven't given your age:</strong> you can't open chests with Taç (<a href="{u("mr-terms", "en")}">terms of use</a>).</li>
</ul>
<p>If you think a child under 13 has given us information, write to {mailto(to=PRIVACY_MAIL)} and we will delete it.</p>'''),
        ("security", "Security", '''
<p>Account, leaderboard, analytics and ad information travels between your phone and the servers over encrypted connections (HTTPS/TLS). We never see your card details. If a data breach happens, we notify the authorities and, where needed, you, as the law requires.</p>'''),
        ("changes", "Changes", '''
<p>If we change this policy, we publish the new version on this page with its new date. If a new purpose needs your consent, we ask for it again.</p>'''),
    ],
}

MR_TERMS = {
    "tr": [
        ("biz", "Biz kimiz", f'''
<p>Monarch Rush'ı Symbol Interactive adıyla bireysel bir geliştirici geliştirir ve yayımlar (Aydın, Türkiye; {mailto()}); kimliği <a href="{u("mr-privacy", "tr")}">Monarch Rush gizlilik politikasında</a> yazar. Bu koşullarda "biz" bu geliştiriciyi anlatır.</p>
<p>Oyunu App Store'dan indirdiysen Apple'ın standart <a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/">Lisanslı Uygulama Son Kullanıcı Lisans Sözleşmesi</a> da geçerlidir; oyunu kullanma lisansı konusunda bu koşullarla farklılık olursa Apple'ın sözleşmesi esas alınır. Google Play'den indirdiysen Google Play'in hizmet şartları da geçerlidir.</p>'''),
        ("yas", "Yaş", '''
<p>Monarch Rush 13 yaş ve üzeri içindir. 18 yaşından küçüksen satın alma yapmadan önce anne, baba ya da vasinden izin al.</p>'''),
        ("lisans", "Oyunu kullanma hakkın", '''
<p>Sana oyunu kendi cihazlarında, kişisel ve ticari olmayan amaçla oynaman için kişisel, devredilemez ve münhasır olmayan bir kullanım hakkı veriyoruz. Oyunun kodu, çizimleri, modelleri, animasyonları, sesleri ve metinleri bize ya da lisans verenlerimize aittir. Yasaların açıkça izin verdiği durumlar dışında oyunu kopyalayamaz, değiştiremez, tersine mühendislikle çözemez, kiralayamaz ya da satamazsın.</p>'''),
        ("ogeler", "Oyun içi öğeler", '''
<p>Oyunda Taç ve Nişan gibi oyun içi paralar, şampiyonlar, eklentiler, sandıklar ve dirilme eşyaları gibi öğeler kazanabilir ya da satın alabilirsin. Bunlar yalnızca oyunda kullanılan bir lisanstır:</p>
<ul>
<li>Gerçek para değerleri yoktur; paraya çevrilemez, satılamaz ve başka bir oyuncuya aktarılamaz.</li>
<li>Sandıklardan rastgele eklentiler çıkar. Taçla sandık açmak Belçika'da ve 18 yaşından küçük ya da yaşını söylemeyen oyunculara kapalıdır; oyunda kazandığın sandıkları herkes açabilir.</li>
<li>Oyunu dengeli tutmak için öğelerin oyundaki fiyatlarını, miktarlarını ve etkilerini değiştirebiliriz; satın aldığın bir paketin içeriğini sonradan geri alıp azaltmayız.</li>
<li>Şampiyonlar gibi kalıcı satın almalar App Store ya da Google Play hesabına bağlıdır. Aynı mağaza hesabıyla yeni bir telefonda ya da oyunu yeniden yükledikten sonra görünmezse bize yaz.</li>
<li>Diğer öğeler ve ilerlemen yalnızca telefonunda saklanır; bulut kaydı yoktur. Oyunu silersen ya da telefon değiştirirsen bunlar kaybolabilir.</li>
<li>Hileyle ya da bir hatayı kötüye kullanarak elde edilen öğeleri ve skorları düzeltebilir ya da kaldırabiliriz.</li>
</ul>'''),
        ("satin-alma", "Satın almalar ve fiyatlar", '''
<p>Satın almaları App Store ya da Google Play üzerinden yaparsın; ödemeyi, vergileri ve makbuzu mağaza yönetir ve satın alma mağazanın koşullarına da tabidir. Fiyatlar mağazada, ülkenin para birimiyle ve vergiler dahil gösterilir; ülkeden ülkeye farklı olabilir. Satın aldığın bir şey oyuna gelmezse bize yaz; satın alma tarihini ve mağazanın gönderdiği makbuzu eklemen yeterli. Mağaza bir satın almayı iade ederse, o satın almanın verdiği öğe oyundan geri alınır.</p>'''),
        ("iade", "İade ve cayma hakkı", '''
<p>Ödemeleri mağazalar aldığı için iadeyi de mağazalar yapar: App Store için <a href="https://reportaproblem.apple.com">reportaproblem.apple.com</a>, Google Play için <a href="https://support.google.com/googleplay/answer/2479637">Google Play iade sayfası</a>.</p>
<p>Türkiye'de tüketiciysen, Mesafeli Sözleşmeler Yönetmeliği'nin 15. maddesine göre elektronik ortamda anında ifa edilen hizmetlerde ve tüketiciye anında teslim edilen gayrimaddi mallarda cayma hakkı yoktur; oyun içi satın almalar ödeme onaylanınca hemen teslim edilir. Avrupa Birliği'nde ve Birleşik Krallık'ta da dijital içeriğin teslimine senin açık onayınla başlandığında cayma hakkı sona erer. Bunlar, hiç teslim edilmeyen ya da hatalı bir ürün için yasal haklarını ve mağazaların kendi iade kurallarını etkilemez.</p>'''),
        ("reklamlar", "Reklamlar", f'''
<p>Oyun ücretsizdir ve reklamlarla desteklenir. Şu an oyunda yalnızca ödüllü reklamlar vardır: bir ödül için reklam izleyip izlememek senin seçimindir. Reklamların içeriğini reklam ağları seçer; uygunsuz bir reklam görürsen bize yaz. Reklamlarla ilgili bilgiler <a href="{u("mr-privacy", "tr")}">gizlilik politikasında</a>.</p>'''),
        ("cevrimici", "Sıralama ve birlikte oyun", f'''
<p>Skorların, oyunun verdiği takma adla herkese açık sıralama tablolarında görünür. Birlikte oyunun oda kodunu yalnızca birlikte oynamak istediğin kişiyle paylaş. Bu özellikler internet bağlantısı ve Unity'nin hizmetleri ile çalışır; her zaman kesintisiz çalışacaklarını garanti edemeyiz. Hangi bilgilerin gittiği <a href="{u("mr-privacy", "tr")}">gizlilik politikasında</a>.</p>'''),
        ("adil", "Adil oyun", '''
<p>Hile yapmak, oyunu değiştiren ya da kendi kendine oynayan araçlar kullanmak, telefondaki kaydı değiştirmek, bir hatayı bilerek kötüye kullanmak ve oyunun ya da kullandığı hizmetlerin sunucularına zarar vermeye çalışmak yasaktır. Bunu görürsek ilgili skorları tablolardan kaldırabilir, öğeleri düzeltebilir ya da çevrimiçi özelliklere erişimini kapatabiliriz. Bir hata bulursan bize haber vermen bizi çok sevindirir.</p>'''),
        ("degisiklik", "Oyundaki değişiklikler ve oyunun sona ermesi", '''
<p>Oyunu güncelleyerek içerik ekleyebilir, değiştirebilir ya da kaldırabiliriz. Satın alınabilir öğeleri olan bir oyunu tamamen kapatmaya karar verirsek bunu en az 30 gün önceden bu sitede duyururuz.</p>'''),
        ("sorumluluk", "Sorumluluk", '''
<p>Oyunu özenle yapıyoruz ama her cihazda kesintisiz ve hatasız çalışacağını garanti edemeyiz. Kanunun izin verdiği ölçüde, oyunun kullanımından doğan dolaylı zararlardan sorumlu değiliz. Kastımızla ya da ağır ihmalimizle verdiğimiz zararlardan ve tüketici olarak vazgeçilemeyen haklarından doğan sorumluluğumuz saklıdır.</p>'''),
        ("hukuk", "Uygulanacak hukuk ve uyuşmazlıklar", '''
<p>Bu koşullara Türk hukuku uygulanır. Başka bir ülkede tüketiciysen o ülkenin tüketiciyi koruyan zorunlu kuralları da geçerlidir. Bir sorun olursa önce bize yaz; çoğu şeyi birlikte çözebiliriz. Türkiye'de tüketiciysen, 6502 sayılı Tüketicinin Korunması Hakkında Kanun'daki parasal sınırlar içinde tüketici hakem heyetine, bu sınırların üstünde tüketici mahkemesine başvurabilirsin.</p>'''),
        ("gizlilik", "Gizlilik", f'''
<p>Hangi bilgileri neden işlediğimiz <a href="{u("mr-privacy", "tr")}">Monarch Rush gizlilik politikasında</a>.</p>'''),
        ("degisiklikler", "Bu koşulların değişmesi", f'''
<p>Bu koşulları değiştirirsek yeni hâlini bu sayfada yeni tarihiyle yayınlarız; değişiklikler yayınlandıkları tarihten sonraki kullanım için geçerlidir. Sorular için: {mailto()}.</p>'''),
    ],
    "en": [
        ("us", "Who we are", f'''
<p>Monarch Rush is made and published as Symbol Interactive by an individual developer (Aydın, Türkiye; {mailto()}), identified in the <a href="{u("mr-privacy", "en")}">Monarch Rush privacy policy</a>. "We" in these terms means that developer.</p>
<p>If you downloaded the game from the App Store, Apple's standard <a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/">Licensed Application End User License Agreement</a> also applies; where it and these terms differ about the licence to use the game, Apple's agreement prevails. If you downloaded it from Google Play, Google Play's terms of service also apply.</p>'''),
        ("age", "Age", '''
<p>Monarch Rush is for ages 13 and up. If you are under 18, ask a parent or guardian before you buy anything.</p>'''),
        ("licence", "Your right to use the game", '''
<p>We give you a personal, non-transferable, non-exclusive right to play the game on your own devices for personal, non-commercial purposes. The game's code, art, models, animation, sound and text belong to us or our licensors. Except where the law expressly allows it, you may not copy, modify, reverse-engineer, rent or sell the game.</p>'''),
        ("items", "Virtual items", '''
<p>In the game you can earn or buy virtual currency such as Taç and Medals, and items such as champions, add-ons, chests and revive items. They are a licence to use inside the game only:</p>
<ul>
<li>They have no real-money value; they can't be cashed out, sold or transferred to another player.</li>
<li>Chests hold random add-ons. Opening chests with Taç is not available in Belgium, or to players under 18 or who haven't given their age; anyone can open the chests they earn in the game.</li>
<li>To keep the game balanced we may change their in-game prices, amounts and effects; we won't take back or reduce what a pack you bought gave you.</li>
<li>Permanent purchases such as champions belong to your App Store or Google Play account. If one doesn't appear with the same store account on a new phone or after you reinstall the game, write to us.</li>
<li>Other items and your progress are kept only on your phone; there is no cloud save. They can be lost if you delete the game or change phones.</li>
<li>We may correct or remove items and scores obtained by cheating or by exploiting a bug.</li>
</ul>'''),
        ("purchases", "Purchases and prices", '''
<p>You buy through the App Store or Google Play; the store handles payment, taxes and receipts, and the purchase is also subject to the store's terms. Prices are shown in the store, in your country's currency and including taxes; they can differ between countries. If something you bought doesn't arrive in the game, write to us with the purchase date and the receipt the store sent you. If the store refunds a purchase, the item it gave you is taken back in the game.</p>'''),
        ("refunds", "Refunds and the right of withdrawal", '''
<p>The stores take the payments, so the stores handle refunds: <a href="https://reportaproblem.apple.com">reportaproblem.apple.com</a> for the App Store, and <a href="https://support.google.com/googleplay/answer/2479637">Google Play's refund page</a> for Google Play.</p>
<p>If you are a consumer in Türkiye, under Article 15 of the Distance Contracts Regulation there is no right of withdrawal for services performed instantly online or intangible goods delivered instantly; in-game purchases are delivered as soon as the payment is confirmed. In the European Union and the UK, too, the right of withdrawal ends once delivery of digital content has begun with your express consent. None of this affects your legal rights for a product that is never delivered or is faulty, or the stores' own refund rules.</p>'''),
        ("ads", "Ads", f'''
<p>The game is free and supported by ads. At present the game has only rewarded ads: whether you watch an ad for a reward is your choice. Ad networks choose the ads' content; if you see an inappropriate ad, tell us. How ads use information is in the <a href="{u("mr-privacy", "en")}">privacy policy</a>.</p>'''),
        ("online", "Leaderboards and co-op", f'''
<p>Your scores appear on public leaderboards under the nickname the game gives you. Share a co-op room code only with the person you want to play with. These features need an internet connection and Unity's services; we can't promise they will always work without interruption. What information is sent is in the <a href="{u("mr-privacy", "en")}">privacy policy</a>.</p>'''),
        ("fair-play", "Fair play", '''
<p>Cheating, using tools that modify the game or play it for you, changing the save on your phone, knowingly exploiting a bug, and trying to harm the servers of the game or of the services it uses are not allowed. If we see this, we may remove the scores involved from the leaderboards, correct the items involved, or turn off your access to the online features. If you find a bug, telling us makes our day.</p>'''),
        ("ending", "Changes to the game and ending a game", '''
<p>We may add, change or remove content through updates. If we decide to shut down a game that has items for sale, we will announce it on this site at least 30 days in advance.</p>'''),
        ("liability", "Liability", '''
<p>We make the game with care, but we can't promise that it will run without interruption or errors on every device. To the extent the law allows, we are not liable for indirect losses from using the game. Nothing here limits our liability for harm caused intentionally or by gross negligence, or the rights you have as a consumer that cannot be waived.</p>'''),
        ("law", "Governing law and disputes", '''
<p>These terms are governed by Turkish law. If you are a consumer in another country, that country's mandatory consumer protection rules also apply. If there is a problem, write to us first; we can sort most things out together. Consumers in Türkiye can apply to the consumer arbitration committee (tüketici hakem heyeti) within the monetary limits of Consumer Protection Law No. 6502, and to the consumer courts above them.</p>'''),
        ("privacy", "Privacy", f'''
<p>What information we process and why is in the <a href="{u("mr-privacy", "en")}">Monarch Rush privacy policy</a>.</p>'''),
        ("changes", "Changes to these terms", f'''
<p>If we change these terms, we publish the new version on this page with its new date; changes apply to use after the date they are published. Questions: {mailto()}.</p>'''),
    ],
}

MR_TERMS_INTRO = {
    "tr": "<p>Bu koşullar, Symbol Interactive'in oyunu Monarch Rush'ı oynarken seninle aramızdaki kuralları anlatır. Oyunu indirerek ya da oynayarak bu koşulları kabul etmiş olursun. Kısa ve anlaşılır tutmaya çalıştık; bir sorun olursa önce bize yaz.</p>",
    "en": "<p>These terms set out the rules between you and us when you play Symbol Interactive's game Monarch Rush. By downloading or playing the game you accept them. We've tried to keep them short and clear; if there's a problem, write to us first.</p>",
}

MR_L = {"tr": {"privacy": "Monarch Rush gizlilik politikası", "terms": "Monarch Rush kullanım koşulları", "applies": "Monarch Rush'ın iOS ve Android sürümleri için geçerlidir.",
               "privacy_desc": "Monarch Rush'ın gizlilik politikası (KVKK aydınlatma metni ve GDPR bilgilendirmesi).",
               "terms_desc": "Monarch Rush'ın kullanım koşulları: oyun içi öğeler, satın almalar, iadeler."},
        "en": {"privacy": "Monarch Rush privacy policy", "terms": "Monarch Rush terms of use", "applies": "Applies to Monarch Rush on iOS and Android.",
               "privacy_desc": "Privacy policy of Monarch Rush (KVKK notice and GDPR information).",
               "terms_desc": "Terms of use of Monarch Rush: virtual items, purchases, refunds."}}

# ---------------------------------------------------------------- Snake Hunters: privacy policy
# Written 2026-11-29 against the game's main (3f966ef) and studio-core v0.24.0: com.symbolgames.privacy's PrivacyRules/ConsentPlan (who is
# asked what, where), analytics' ConsentDefaults (Firebase off until IDataCollection allows), GameEvents (the events and their fields),
# EconomyConfig (Remote Config keys), Notify/Reminders (local only), LevelPlay's three adapters, rewarded placements only (no interstitial
# is shown anywhere; interstitial_every_runs is 0). The game links /snake-hunters/gizlilik (HomeUi.PrivacyUrl); the owner asked for the page
# on 2026-11-29 ("gizlilik ekle"). Unannounced like Monarch Rush: noindex, out of the sitemap, nothing links to it. The English is
# ask.py's (Sonnet, checked), its Settings labels are the game's English to come. When the game adds an account, a cloud save, an
# interstitial or a new SDK, this page changes first. 2026-11-30: no analytics question any more; the game's own anonymous counts
# (AnonStats, Settings → Oyun verileri, opt-out) and Google Analytics only outside Türkiye/EEA/UK/CH (game docs/hukuk/2026-11-30-isimsiz-istatistik.md;
# tools ~/.cache/star-jars-tools/sh-gizlilik).

SH_UPDATED = {"tr": "12 Aralık 2026", "en": "12 December 2026"}

SH_PRIVACY_SUMMARY_TR = ("Kısaca", [
    "Oynamak için adını, e-postanı ya da telefon numaranı istemeyiz. Oynamak için hesap gerekmez; çevrimiçi özellikleri kullanmaz ve bir şey satın almazsan ilerlemen yalnızca telefonunda saklanır. Kullanırsan ilerlemenin bir kopyası, telefon değiştirince geri gelsin diye adsız oyun hesabında yedeklenir.",
    "Çevrimiçi özellikleri (arkadaşlar, düello, birlikte oyun, tablolar) kullanırsan adsız bir oyun hesabı açılır; oyuncu adın, skorların ve çevrimiçi durumun diğer oyunculara görünür. Sohbet yoktur.",
    "Oyun, hangi bölümlerin zor geldiğini adın ve kimliğin olmadan sayar; bunu Ayarlar'daki Oyun verileri anahtarıyla kapatabilirsin. Türkiye'de, Avrupa Ekonomik Alanı'nda, Birleşik Krallık'ta ve İsviçre'de Google Analytics kullanılmaz; kişiselleştirilmiş reklam yalnızca izin verirsen çalışır.",
    "İzin yaşının altındaysan (Türkiye'de 18; AEA'da ve Birleşik Krallık'ta ülkene göre 13 ile 16 arası, örneğin Birleşik Krallık'ta 13, Fransa'da 15, Almanya'da 16; diğer ülkelerde 16) izin sorulmaz; Google Analytics ve kişiselleştirilmiş reklam kapalı kalır.",
    "Satın almaları Apple ve Google yönetir; kart bilgilerini hiç görmeyiz. Bilgilerini para karşılığında satmayız."])

SH_PRIVACY_TR = [
    ("kapsam", "Bu politika neyi kapsar", f'''
<p>Bu politika, Symbol Interactive'in mobil oyunu <strong>Snake Hunters</strong>'ı (oyunun içindeki adıyla Yılan Avcıları) iOS ve Android'de, test sürümleri dahil, kapsar: hangi bilgileri neden işlediğimizi, kimlerin aldığını, ne kadar saklandığını ve haklarını anlatır. 6698 sayılı Kişisel Verilerin Korunması Kanunu (KVKK) kapsamındaki aydınlatma metnimiz ve Avrupa'daki oyuncular için GDPR'ın istediği bilgilendirme budur.</p>
<p>Star Jars Sort Deluxe'ün kendi <a href="{u("privacy", "tr")}">gizlilik politikası</a> vardır. Bu sitenin (symbolinteractive.com.tr) kendisi için o sayfadaki <a href="{u("privacy", "tr")}#site">"Bu site" bölümü</a> geçerlidir.</p>'''),
    ("sorumlu", "Veri sorumlusu ve iletişim", f'''
<p>Veri sorumlusu <strong>{CONTROLLER}</strong>'dir: Symbol Interactive adıyla oyun geliştiren bireysel geliştirici, Aydın, Türkiye.</p>
<p>Her soru ve istek için: {mailto(to=PRIVACY_MAIL)}. Yazılı başvuru yapmak istersen posta adresimizi e-postayla isteyebilirsin.</p>'''),
    ("bilgiler", "Hangi bilgileri, neden işliyoruz", '''
<p>Bilgiler oyun çalışırken, oyunun ve içindeki hizmet sağlayıcı kütüphanelerinin (SDK) yardımıyla otomatik olarak toplanır; bize e-posta yazarsan e-postayla. Hangi bilginin hangi ülkede hangi izinle işlendiği <a href="#hukuki-sebepler">hukuki sebepler</a> ve <a href="#izinler">izinler</a> bölümlerinde.</p>
<h3>Telefonundaki kayıt</h3>
<p>İlerlemen (açtığın bölümler ve yıldızların, avcıların ve seviyeleri, çantandaki eşyalar, altının, elmasların ve enerjin, görevlerin, başarımların ve giriş takvimin), ayarların ve izin tercihlerin telefonunda saklanır. Çevrimiçi özellikleri hiç kullanmaz ve bir şey satın almazsan bu kayıt telefonunda kalır, oyun onu bize ya da bir sunucuya göndermez; oyunu telefonundan kaldırırsan kayıt da silinir. Çevrimiçi özellikleri kullanırsan ya da bir şey satın alırsan aşağıdaki <strong>bulut yedeği</strong> başlar ve yalnızca aşağıda yazanlar sunucuda tutulur.</p>
<p>Teklifleri ve ödüllü reklam önerilerini sıralamak için oyun, telefonunda oyunu kaç gündür oynadığını, satın alma düzeyini (hiç, az, orta ya da çok), reklam izleme alışkanlığını ve her bölümdeki deneme ve art arda kayıp sayını da tutar. Bunlar fiyatları ve mağazadaki ürünleri değiştirmez; art arda birkaç kez kaybedersen yalnızca sonraki denemenin ilk dalgaları biraz kolaylaşır. Bu bilgiler telefondan çıkmaz; yalnızca satın alma düzeyinin adı, analitik açıksa, bölüm olaylarına eklenir.</p>
<h3>Yaş sorusu</h3>
<p>Oyun doğum yılını gerektiği ilk anda sorar: ilk reklamdan önce; Ayarlar'da bir gizlilik ayarını açmak istediğinde ya da elmasla ilk kez sandık almak istediğinde. "Söylemek istemiyorum" da diyebilirsin. Telefonunda yalnızca yaş grubun (13'ten küçük, izin yaşından küçük ya da daha büyük; izin yaşı Türkiye'de 18, AEA'da ve Birleşik Krallık'ta ülkene göre 13 ile 16 arası, diğer ülkelerde 16) ve 18 yaşında ya da daha büyük olup olmadığın saklanır. Doğum yılın saklanmaz ve hiçbir yere gönderilmez; yaş grubun da bize gelmez. Reklam ortaklarına yalnızca, reklamları buna göre seçmeleri için bir işaret gider (<a href="#cocuklar">çocuklar ve gençler</a>).</p>
<h3>Hatırlatmalar</h3>
<p>Oyun, enerjin yeniden dolduğunda ve giriş takviminin ertesi günkü ödülü hazır olduğunda seni uyarmak için telefonunda yerel hatırlatmalar planlar. Bildirim iznini ilk koşundan sonra bir kez sorar, açılışta sormaz. Hatırlatmaları telefonunun kendisi planlar ve gösterir; bunun için hiçbir bilgi telefondan çıkmaz. Telefonunun bildirim ayarlarından istediğin an kapatabilirsin.</p>
<h3 id="cevrimici">Çevrimiçi oyun</h3>
<p>Arkadaşlar, düello, birlikte oyun ve haftalık tablolar isteğe bağlıdır. Bunlardan birini ilk kez açtığında oyun, Unity Gaming Services'te (Unity Technologies) senin için adsız bir oyun hesabı açar; e-posta, telefon numarası ya da şifre istemez. İnternet yoksa hiçbir şey gönderilmez.</p>
<ul>
<li><strong>Oyun hesabı:</strong> Unity'nin verdiği rastgele bir kimlik ve telefonunda saklanan oturum anahtarı. İstersen Ayarlar → Hesap → Bulut yedeği'nden hesabını iPhone'da Game Center'a, Android'de Google Play Oyunlar'a bağlayabilirsin; böylece telefon değiştirince ilerlemen, arkadaşların ve sonuçların gelir. Bağlarsan Apple ya da Google, Unity'ye o hesabın oyuncu kimliğini ve kimliği doğrulayan imzalı bir kanıt verir; kimlik Unity'de oyun hesabına bağlanır. Game Center ya da Play Oyunlar adın yalnızca telefonunda, kartta gösterilir; e-postanı almayız, başka oyunculara bir şey göstermeyiz ve sana e-posta göndermeyiz.</li>
<li><strong>Bulut yedeği:</strong> çevrimiçi özellikleri kullandıysan ya da bir şey satın aldıysan, oyun ilerlemenin (yukarıdaki kayıt; izin tercihlerin hariç) bir kopyasını Unity Cloud Save'de oyun hesabına yazar: en çok 5 dakikada bir, bir satın almadan hemen sonra ve oyunu arka plana aldığında. Kopyanın yanında geçtiğin bölge ve kazandığın bölüm sayısı, elmasların ve avcı seviyen de durur; iki telefonun kaydı farklıysa hangisini tutacağını bunlarla seçersin. Satın alırken hesabın yoksa adsız bir hesap açılır; aldığın elmaslar böylece kaybolmaz.</li>
<li><strong>Oyuncu adı:</strong> Google Play Games ya da Game Center'daki adın varsayılan olarak alınır; dilediğin gibi değiştirebilirsin. Ad, arkadaşlarına, rakiplerine ve tablolarda diğer oyunculara görünür. Uygunsuz kelimeler süzülür; başka bir oyuncu adını bildirebilir, incelemede uygunsuz bulunan ad sıfırlanır. 13 yaşından küçüksen ya da yaşını söylemediysen adı kendin yazamazsın; hazır kelimelerden bir ad verilir ve zarla başka bir hazır ad seçebilirsin.</li>
<li><strong>Arkadaşlar:</strong> arkadaş kodun (sunucumuzun verdiği, 8 harf ve rakamdan oluşan rastgele bir kod; kodu yazan oyuncu seni bulabilsin diye oyun hesabı kimliğinle birlikte saklanır), arkadaş isteklerin ve arkadaş listen. Arkadaşların çevrimiçi olup olmadığını ve oyunda nerede olduğunu (örneğin hangi bölgede ya da düelloda) görür. Arkadaşına hazır ifade, enerji hediyesi ve düello daveti (bir oda kodu) yollayabilirsin; ifadeler ve davetler saklanmaz, yalnızca o an iletilir. <strong>Arkadaş bağlantısı:</strong> Arkadaşlar'daki bağlantını paylaşırsan, bağlantıda oyuncu kimliğin, arkadaş kodun ve sunucumuzun verdiği rastgele bir anahtar bulunur. Bağlantıyı açıp "Ekle"ye dokunan oyuncunun kimliği sunucuda senin için bekletilir ve oyunun o isteği kendiliğinden kabul eder. Oyunu olmayan biri bağlantıyı açarsa snake-hunters.web.app (Google Firebase Hosting) adresinde yalnızca arkadaş kodunu gösteren bir sayfa görür. Bu sayfa çerez, analitik ya da reklam kullanmaz.</li>
<li><strong>Hazır ifadeler ve enerji hediyeleri:</strong> gönderdiğin ifade ya da hediye, kime ve ne zaman gönderildiği. Sohbet yoktur; serbest metin gönderilemez.</li>
<li><strong>Düello:</strong> rakibin adını, avcı seviyeni ve oyun sırasında canlı skorunu, kalplerini ve kalan yılan sayını görür. Sonuç (skor, süre, koşunun tohumu, seçtiğin kartlar), hileyi denetlemek ve Versus Ligi puanını hesaplamak için saklanır.</li>
<li><strong>Birlikte avlan:</strong> ortağın adını, avcını ve koşu sırasında avcının yerini, seçtiğin kartları ve ortak skoru görür. İki telefon Unity Relay üzerinden bağlanır; bağlantı için IP adresin Relay sunucusuna gider ve koşu bitince bağlantı kapanır. Birlikte koşuların kaydı tutulmaz.</li>
<li><strong>Haftalık tablolar:</strong> adın, Versus Ligi puanın ve sonsuz moddaki en iyi skorun herkese açık tablolarda görünür.</li>
<li><strong>Birlikte oyun:</strong> oda kodu, adın ve hazır olup olmadığın ortağına görünür. Oyun sırasında hareketlerin Unity Relay (Unity Gaming Services) sunucuları üzerinden ortağına gider; Relay bunları saklamaz.</li>
<li><strong>Bildirimler:</strong> bir adı bildirirsen bildirilen ad, senin oyun hesabı kimliğin ve zaman, inceleme için saklanır.</li>
<li><strong>IP adresi:</strong> Unity'nin sunucuları bağlantıyı kurmak ve kötüye kullanımı önlemek için IP adresini işler.</li>
</ul>
<p>Bu bilgileri yalnızca çevrimiçi özellikleri sağlamak, hileyi ve kötüye kullanımı önlemek için kullanırız; reklam ya da analitik için kullanmayız.</p>
<h3>Satın almalar</h3>
<p>Oyunda bazı öğeleri (örneğin elmas, enerji paketleri ve avcılar) gerçek parayla satın alabilirsin. Ödemeyi App Store ya da Google Play alır; kart bilgilerini hiç görmeyiz. Mağazadan yalnızca satın alma makbuzunu (hangi ürün, işlem numarası, zaman) alırız; öğeyi vermek için makbuzu telefonunda doğrularız. Analitik açıksa hangi ürünü aldığın Firebase Analytics'e de gider.</p>
<p>Elmasla alınan sandıkların içeriği rastgeledir; olasılıkları oyunda sandığın üstünde yazar. Bu sandıklar yalnızca 18 yaşında ya da daha büyük olduğunu söyleyen oyunculara satılır, Belçika'da ve Brezilya'da hiç satılmaz. Koşularda, görevlerde ve reklamla kazandığın sandıklar herkese açıktır. Parayla alınan paketlerde rastgele içerik yoktur.</p>
<h3>Reklamlar</h3>
<p>Oyun, Unity LevelPlay aracılığıyla ironSource Ads, Unity Ads ve Google AdMob reklamları gösterir. Ödüllü reklamları izleyip izlememek senin seçimindir: enerji, ikinci şans, koşu sonunda altını ikiye katlamak, kartları yenilemek, günlük sandık ya da giriş takviminin ödülünü ikiye katlamak gibi bir ödül için izlediğin reklamlar. Hiç satın alma yapmamış bazı oyunculara, kazanılan birkaç bölümün ardından bir sonraki bölüme geçerken geçiş reklamı çıkabilir; satın alma yapan oyuncuya geçiş reklamı gösterilmez. Banner reklam yoktur.</p>
<p>Bu servisler reklamları seçmek, göstermek, saymak ve dolandırıcılığı önlemek için IP adresini ve ona dayanan yaklaşık konumunu, cihaz bilgilerini (model, işletim sistemi, dil gibi), reklamlarla etkileşimini ve izin verdiysen reklam kimliğini (Android'de reklam kimliği; iOS'ta IDFA, yalnızca uygulama takibine izin verirsen) işler. Bunun için reklamlar telefonunda biraz bilgi saklar ve okur; örneğin aynı reklamın art arda gösterilmemesi ve sahte gösterimlerin ayıklanması için. Reklamlar kişiselleştirilmese de bu böyledir. Kişiselleştirilmiş reklamda reklam ortakları, ilgi alanlarını tahmin etmek için bu bilgileri başka uygulama ve sitelerden gelen bilgilerle birleştirebilir; kişiselleştirilmiş reklam olmadan reklamlar ilgi alanlarına göre seçilmez. Analitik açıksa reklam gösterimlerini ve gelirini (reklam ağı, reklam türü, reklamın gösterildiği yer, tutar) Firebase Analytics'te ölçeriz.</p>
<h3>İsimsiz oyun istatistikleri</h3>
<p>Oyunun zorluğunu dengelemek için oyun, kendi sunucumuza isimsiz sayılar gönderir: her gün hangi bölümlere kaç kez başlandığı (ilk denemeler ayrıca sayılır), kaçının kazanıldığı ya da kaybedildiği, kaybedilen koşularda kaçıncı dalgaya gelindiği, bölümlerde geçen toplam süre; seçilen kart, açılan sandık, izlenen ödüllü reklam ve satın alınan ürün sayıları; reklam ağının o gün bildirdiği tahmini reklam geliri toplamı ve o gün reklam izlenip izlenmediği, satın alma yapılıp yapılmadığı. Sayılarla birlikte yalnızca günün tarihi, oyunun kurulduğu gün, oyunun sürümü ve platform (iOS ya da Android) gider. Adın, oyuncu adın, oyun hesabının kimliği, reklam kimliğin, cihaz kimliğin ve saatli zaman bilgisi bu sayılara girmez; sunucu gelen sayıları toplamlara ekler, telefon başına kayıt tutmaz. Sayıları Unity Gaming Services bizim adımıza tutar; başka biriyle paylaşılmaz ve reklam için kullanılmaz. Gönderim için Unity'nin anonim oyun hesabı oturumu kullanılır, bu kimlik sayılarla birlikte saklanmaz. İstatistikler her ülkede açıktır; Ayarlar → Oyun verileri'nden kapatabilirsin, kapatınca henüz gönderilmemiş sayılar da silinir.</p>
<h3>Google Analytics</h3>
<p>Türkiye, Avrupa Ekonomik Alanı (AEA), Birleşik Krallık ve İsviçre dışındaki ülkelerde oyunu geliştirmek için Google Firebase Analytics'i de kullanırız. Analytics; oyundaki etkileşimlerini (koşuların başlaması, bitmesi ve kaybedilmesi; hangi bölümde, kaçıncı dalgada ve kaçıncı denemede olduğun ve satın alma düzeyin; seçilen kartlar, açılan sandıklar, başarımlar, enerjinin bitmesi, izlenen reklamlar ve satın almalar), cihaz ve uygulama bilgilerini (model, işletim sistemi, uygulama sürümü, dil), oyunun bu telefondaki kopyasına özgü bir kimliği ve IP adresinden çıkarılan yaklaşık konumu (ülke ve şehir düzeyinde) işler. Analytics reklam kimliğini toplamaz. Yaşını söyleyip izin yaşının üstünde olduğun anlaşıldıktan sonra çalışır; izin yaşının altındaysan ya da yaşını söylemediysen çalışmaz. Türkiye'de, AEA'da, Birleşik Krallık'ta ve İsviçre'de Analytics hiç kullanılmaz. Ayarlar → Oyun verileri'nden kapatabilirsin; kapalıyken hiç veri toplamaz.</p>
<h3>Çökme raporları</h3>
<p>Hataları bulup düzeltmek için Firebase Crashlytics kullanırız. Oyun çöktüğünde ya da bir hata kaydettiğinde Crashlytics; hata kaydını, teşhis bilgilerini (cihaz modeli, işletim sistemi ve uygulama sürümü, bellek durumu, zaman) ve rastgele bir kurulum kimliğini alır. AEA'da, Birleşik Krallık'ta ve İsviçre'de çökme raporları yalnızca izin verirsen gönderilir.</p>
<h3>Uzaktan ayarlar</h3>
<p>Firebase Remote Config ile oyunun bazı ayarlarını (örneğin enerji ve ödül miktarlarını ve reklam sınırlarını) güncelleme yayınlamadan değiştiririz. Ayarlar herkes için aynıdır, kişiye göre seçilmez. Bunun için Firebase, oyunun bu kurulumuna özgü bir kimlik (Firebase kurulum kimliği) kullanır.</p>
<h3>İzin tercihlerin</h3>
<p>Verdiğin ya da vermediğin izinler telefonunda saklanır; böylece her açılışta yeniden sorulmaz ve reklam ortaklarına iletilebilir.</p>
<h3>Destek yazışmaları</h3>
<p>Bize e-posta yazarsan, adresini ve mesajını yalnızca cevap vermek ve isteğini yerine getirmek için kullanırız.</p>'''),
    ("hukuki-sebepler", "Hangi hukuki sebeple", table("Her amacın hukuki sebebi", ["Amaç", "KVKK", "GDPR (AEA, Birleşik Krallık, İsviçre)"], [
        ("Satın almalar", "Sözleşmenin kurulması ve ifası (m. 5/2-c)", "Sözleşme (m. 6/1-b)"),
        ("Çevrimiçi oyun: hesap, ad, bulut yedeği, arkadaşlar, düello, tablolar, birlikte oyun", "Sözleşmenin kurulması ve ifası (m. 5/2-c)", "Sözleşme (m. 6/1-b)"),
        ("Hile ve kötüye kullanımın önlenmesi, ad bildirimleri", "Meşru menfaat (m. 5/2-f)", "Meşru menfaat (m. 6/1-f)"),
        ("Destek yazışmaları ve hak başvuruları", "Sözleşmenin ifası; hukuki yükümlülük (m. 5/2-c, ç)", "Sözleşme; hukuki yükümlülük (m. 6/1-b, c)"),
        ("İsimsiz oyun istatistikleri", "Meşru menfaat (m. 5/2-f); sayılar kimseyi tanıtmaz", "Meşru menfaat (m. 6/1-f); telefondan okunan bilgi kesinlikle gerekli kitle ölçümü sayılır, Birleşik Krallık'ta PECR'nin istatistik istisnası"),
        ("Kişiselleştirilmiş reklam", "Açık rıza (m. 5/1)", "Rıza (m. 6/1-a), Google'ın rıza mesajıyla"),
        ("Reklamların gösterilmesi, sayılması, dolandırıcılığın önlenmesi", "Meşru menfaat (m. 5/2-f)", "Meşru menfaat (m. 6/1-f); telefona bilgi yazılması ve okunması rıza mesajındaki seçimine göre"),
        ("Çökme raporları", "Meşru menfaat (m. 5/2-f)", "Rıza (m. 6/1-a)"),
        ("Uzaktan ayarlar", "Meşru menfaat (m. 5/2-f)", "Meşru menfaat (m. 6/1-f)"),
        ("Yetkili makamların yasal talepleri", "Kanunlarda öngörülme; hukuki yükümlülük (m. 5/2-a, ç)", "Hukuki yükümlülük (m. 6/1-c)"),
    ]) + '''
<p>Meşru menfaatimiz, oyunu çalışır, güvenli, dengeli ve ücretsiz tutmaktır. Bu işlemeye itiraz edebilirsin.</p>
<p><strong>Diğer ülkelerde</strong> Google Analytics ve çökme raporları meşru menfaatimize dayanır; kişiselleştirilmiş reklam, telefonunun ayarlarına (iOS'ta takip izni, Android'de reklam kimliği) ve ülkenin yasasının tanıdığı vazgeçme haklarına göre çalışır. İsimsiz istatistikleri ve Google Analytics'i Ayarlar → Oyun verileri'nden kapatabilirsin.</p>
<p><strong>Zorunlu olan ve olmayan.</strong> Oyunu oynamak için hiçbir izin vermen gerekmez. İsimsiz istatistikler, Google Analytics, izin sorulan yerlerde çökme raporları, kişiselleştirilmiş reklam ve bildirimler isteğe bağlıdır; kapatman ya da reddetmen oyunu oynamanı engellemez.</p>
<p><strong>Otomatik kararlar.</strong> Hakkında hukuki ya da benzer önemde sonuç doğuran, yalnızca otomatik işlemeye dayanan bir karar vermeyiz. Telefonunda tutulan oyuncu bilgileri (<a href="#bilgiler">yukarıda</a>) yalnızca tekliflerin ve reklam önerilerinin sırasını etkiler. Kişiselleştirilmiş reklama izin verdiysen reklam ortakları ilgi alanlarını tahmin etmek için profil oluşturur.</p>'''),
    ("izinler", "İzinleri nerede ve nasıl soruyoruz", '''
<ul>
<li><strong>Türkiye:</strong> oyun kişiselleştirilmiş reklamı kendi izin penceresinde, ilk reklamdan önce sorar, açılışta sormaz. "Evet" ile "Hayır" aynı büyüklüktedir; izin vermezsen kapalı kalır. Analitik için izin sorulmaz: Google Analytics kullanılmaz, isimsiz istatistikler için izin gerekmez.</li>
<li><strong>AEA, Birleşik Krallık ve İsviçre:</strong> Analitik için izin sorulmaz: Google Analytics kullanılmaz, isimsiz istatistikler için izin gerekmez. Çökme raporları yalnızca Ayarlar'dan açarsan gönderilir. İlk reklamdan önce oyunun kısa bir penceresi, ardından Google'ın rıza mesajı gelir; reklam ortaklarını ve reklam kişiselleştirmesini bu mesaj sorar. Reklamlar yalnız orada kabul edersen kişiselleştirilir. Google'ın mesajı gösterilemezse ya da kabul etmezsen reklamlar kişiselleştirilmez; ödül için reklam izlemeye yine devam edebilirsin. Oyunun kısa penceresinde "Şimdi değil" dersen o reklam gösterilmez ve pencere bir sonraki reklamda yeniden gelir.</li>
<li><strong>ABD'nin gizlilik yasası olan eyaletleri:</strong> Google'ın eyalet mesajıyla ya da oyunun Ayarlar'ındaki "Verimi satma, paylaşma" anahtarıyla, bilgilerinin kişiselleştirilmiş reklam için kullanılmasını (yasanın deyişiyle "satılmasını" ya da "paylaşılmasını") reddedebilirsin.</li>
<li><strong>iOS:</strong> reklam kimliği (IDFA) yalnızca Apple'ın uygulama takibi sorusuna izin verirsen kullanılır. Bu soru, oyunun tek düğmeli kısa bir açıklamasından sonra ve yalnızca reklamların kişiselleştirilebildiği durumda gelir; yaşın küçükse hiç sorulmaz.</li>
<li><strong>İzin yaşının altındakiler</strong> (Türkiye'de 18; AEA'da ve Birleşik Krallık'ta ülkeye göre 13–16; diğer ülkelerde 16): izin sorulmaz; Google Analytics ve kişiselleştirilmiş reklam kapalı kalır.</li>
</ul>
<p>Seçimini istediğin an Ayarlar'dan değiştirebilirsin. <strong>Oyun verileri</strong> anahtarı her ülkede isimsiz istatistikleri, Türkiye, AEA, Birleşik Krallık ve İsviçre dışında Google Analytics'i de açar ve kapatır; Türkiye'de <strong>Kişiye özel reklam</strong>, AEA'da, Birleşik Krallık'ta ve İsviçre'de <strong>Çökme raporları</strong>, ABD'de <strong>Verimi satma, paylaşma</strong> anahtarı da vardır. Google'ın mesajı yeniden açılabildiğinde <strong>Reklam gizlilik seçenekleri</strong> düğmesi çıkar; <strong>Gizlilik</strong> düğmesi bu politikayı açar. Yaşını henüz söylemediysen bir ayarı açmadan önce doğum yılın sorulur; izin yaşının altındaysan bu ayarlar açılmaz. Her ülkede telefonunun ayarlarını da kullanabilirsin: iOS'ta Ayarlar → Gizlilik ve Güvenlik → Takip'ten oyunun takip iznini kapatabilir, Android'de telefon ayarlarının reklamlar bölümünden reklam kimliğini silebilir ya da sıfırlayabilirsin. İznini geri alman, o ana kadar yapılan işlemeyi etkilemez.</p>'''),
    ("alicilar", "Kimler alır", '''
<p>Bilgilerini kimseye para karşılığında satmayız. Yukarıdaki işler için bilgiler şu şirketlere gider:</p>
<ul>
<li><strong>Google</strong> (Google LLC ve bağlı şirketleri). Firebase Crashlytics, Remote Config ve Analytics'te Google, bilgileri bizim adımıza ve talimatımızla işleyen <strong>veri işleyendir</strong>. AdMob'da, Google Play'de ve Google Play Games'te Google, bilgileri kendi amaçları için de kullanan ayrı bir <strong>veri sorumlusudur</strong>. <a href="https://policies.google.com/privacy">Google Gizlilik Politikası</a>, <a href="https://firebase.google.com/support/privacy">Firebase'de gizlilik</a>, <a href="https://policies.google.com/technologies/partner-sites">Google'ın, hizmetlerini kullanan uygulamalardan gelen bilgileri nasıl kullandığı</a>.</li>
<li><strong>Unity</strong> (Unity Technologies ve bağlı şirketleri; ironSource bir Unity şirketidir): reklamlar için LevelPlay, Unity Ads ve ironSource Ads; Unity reklam verilerinin ayrı bir veri sorumlusudur. Çevrimiçi oyun ve isimsiz oyun istatistikleri için Unity Gaming Services (oyun hesabı, arkadaşlar, odalar ve eşleşme, Relay, tablolar, sunucu kodu); Unity burada bizim adımıza işleyen <strong>veri işleyendir</strong>. <a href="https://unity.com/legal/game-player-and-app-user-privacy-policy">Unity'nin oyuncu ve uygulama kullanıcısı gizlilik politikası</a>.</li>
<li><strong>Apple</strong> (Apple Inc. ve bağlı şirketleri): App Store, satın almalar, Game Center ve Apple ile giriş; Apple ayrı bir veri sorumlusudur. <a href="https://www.apple.com/legal/privacy/">Apple Gizlilik Politikası</a>.</li>
<li><strong>Yöncü Bilişim Çözümleri</strong> (Türkiye): bize yazdığın e-postaları barındıran posta hizmeti. Bizim adımıza işleyen <strong>veri işleyendir</strong>.</li>
</ul>
<p><strong>Diğer oyuncular.</strong> Çevrimiçi özellikleri kullanırsan diğer oyuncular oyuncu adını, skorlarını, Versus Ligi puanını ve düellodaki canlı durumunu görür; arkadaşların ayrıca çevrimiçi durumunu görür. Sohbet yoktur.</p>
<p>Bir yasa ya da yetkili bir makamın kararı gerektirirse bilgileri yetkili kurum ve kuruluşlarla da paylaşırız.</p>'''),
    ("yurt-disi", "Yurt dışına aktarım", '''
<p>Bilgilerin Türkiye dışında işlenir: isimsiz oyun istatistikleri, analitik, çökme raporları, uzaktan ayarlar, reklam ve çevrimiçi oyun verileri Google'ın ve Unity'nin başta Amerika Birleşik Devletleri olmak üzere çeşitli ülkelerdeki sunucularında. Bu aktarımlar yukarıda yazılan amaçlarla ve yalnızca yukarıdaki şirketlere yapılır. Türkiye'den yurt dışına aktarım KVKK'nın 9. maddesine tabidir.</p>
<p>AEA'daki, Birleşik Krallık'taki ve İsviçre'deki oyuncular için ABD'ye aktarımlar, alıcı sertifikalıysa (Google gibi) AB-ABD Veri Gizliliği Çerçevesi'ne ve onun Birleşik Krallık ve İsviçre uzantılarına, değilse (Unity gibi) Avrupa Komisyonu'nun standart sözleşme hükümlerine dayanır. Bu güvencelerin bir kopyasını bize yazarak isteyebilirsin.</p>'''),
    ("saklama", "Ne kadar saklıyoruz", '''
<ul>
<li><strong>Telefonundaki kayıt, yaş grubun ve izin tercihlerin:</strong> telefonunda, oyunu kaldırana kadar.</li>
<li><strong>İsimsiz oyun istatistikleri:</strong> gönderilemeyen günler telefonunda en çok 14 gün bekler; sunucuda yalnızca toplam sayılar kalır ve en geç 25 ay sonra silinir.</li>
<li><strong>Google Analytics:</strong> olay verileri en geç 14 ay sonra silinir. Bunlardan üretilen, kimseyi tanıtmayan toplu sayılar (örneğin günlük oyuncu sayısı) daha uzun kalabilir.</li>
<li><strong>Çökme raporları:</strong> 90 gün.</li>
<li><strong>Oyun hesabı, oyuncu adı, bulut yedeği ve arkadaş listesi:</strong> Ayarlar'dan silene ya da bize yazıp silinmesini isteyene kadar; 24 ay hiç oturum açmazsan kendiliğinden silinir.</li>
<li><strong>Düello sonuçları:</strong> 90 gün; hile şüphesiyle ayrılan sonuçlar (düello ya da Sonsuz skoru) da 90 gün.</li>
<li><strong>Enerji hediyeleri:</strong> bir arkadaşının yolladığı hediye, oyununu açıp alana kadar sunucuda bekler (kimden geldiği ve ne zaman yollandığı); alınınca ya da en geç 7 gün sonra silinir. Günde bir hediye sınırı için yolladığın gün bir gün tutulur.</li>
<li><strong>Arkadaş bağlantısı:</strong> bağlantı anahtarı, çevrimiçi verilerini silene kadar saklanır (silince eski bağlantılar çalışmaz). Bağlantıyla gelen bir oyuncunun kimliği, oyunun onu alana kadar bekler; alınınca ya da en geç 7 gün sonra silinir.</li>
<li><strong>Haftalık tablolar:</strong> Versus Ligi ve Sonsuz tabloları her pazartesi sıfırlanır; eski haftalar saklanmaz.</li>
<li><strong>Ad bildirimleri:</strong> inceleme bittikten sonra en geç 90 gün.</li>
<li><strong>Birlikte oyun:</strong> Relay oyun trafiğini saklamaz; oda bilgisi oyun bitince silinir.</li>
<li><strong>Firebase kurulum kimliği:</strong> 270 gün kullanılmazsa Firebase tarafından silinir.</li>
<li><strong>Reklam ortakları:</strong> kendi politikalarındaki sürelerle (bağlantılar yukarıda).</li>
<li><strong>Satın almalar:</strong> aldığın öğeler telefonundaki kaydın parçası olarak saklanır. Apple ve Google kendi satın alma kayıtlarını kendi politikalarına göre tutar.</li>
<li><strong>Destek yazışmaları:</strong> iş bittikten sonra en geç bir yıl içinde silinir.</li>
</ul>
<p>Süre dolunca bilgiler silinir ya da kimseyi tanıtmayacak biçimde anonim hâle getirilir.</p>'''),
    ("haklar", "Hakların", f'''
<p>KVKK'nın 11. maddesine göre şu hakların var: kişisel verilerinin işlenip işlenmediğini öğrenme; işlendiyse bilgi isteme; işleme amacını ve amaca uygun kullanılıp kullanılmadığını öğrenme; yurt içinde ya da yurt dışında kimlere aktarıldığını bilme; eksik ya da yanlışsa düzeltilmesini isteme; kanundaki şartlar varsa silinmesini ya da yok edilmesini isteme; düzeltme ve silme işlemlerinin bilgilerin aktarıldığı kişilere bildirilmesini isteme; yalnızca otomatik sistemlerle yapılan bir analizin aleyhine bir sonuç doğurmasına itiraz etme ve kanuna aykırı işleme yüzünden zarara uğradıysan zararının giderilmesini isteme.</p>
<p>AEA'da, Birleşik Krallık'ta ya da İsviçre'deysen GDPR ve benzeri yasalara göre bilgilerine erişme, düzeltilmesini ya da silinmesini isteme, işlemenin kısıtlanmasını isteme, bilgilerini taşınabilir bir biçimde alma, meşru menfaate dayanan işlemeye itiraz etme ve verdiğin rızayı istediğin an geri alma hakların da var. Yaşadığın ülkenin yasası sana başka haklar da tanıyorsa (örneğin Brezilya'da LGPD), onları da aynı yoldan kullanabilirsin.</p>
<h3>Nasıl başvurursun</h3>
<ul>
<li><strong>E-postayla:</strong> {mailto(to=PRIVACY_MAIL)} adresine yaz.</li>
<li><strong>Yazılı olarak:</strong> posta adresimizi e-postayla isteyebilirsin.</li>
</ul>
<p>Başvurunu en geç 30 gün içinde, ücretsiz ve yazılı olarak (e-postayla) cevaplarız. Kimliğinden emin olmamız gerekirse ek bilgi isteyebiliriz. Çevrimiçi özellikleri kullanmadıysan Firebase'deki ve reklam ortaklarındaki kayıtlar adınla ya da e-postanla değil, yalnızca telefonundaki kuruluma özgü kimliklerle tutulur; bu kayıtları sana bağlayamazsak sana bunu açıklarız. Çevrimiçi hesabın için başvururken oyundaki arkadaş kodunu yazman yeterli.</p>
<p><strong>Şikâyet.</strong> Başvurun reddedilirse, cevabımızı yetersiz bulursan ya da süresinde cevap vermezsek, cevabı öğrendiğin tarihten itibaren 30 gün ve her hâlde başvuru tarihinden itibaren 60 gün içinde <a href="https://www.kvkk.gov.tr">Kişisel Verileri Koruma Kurulu</a>'na şikâyette bulunabilirsin. Avrupa'daysan yaşadığın ülkenin veri koruma otoritesine şikâyette bulunabilirsin.</p>'''),
    ("abd", "ABD'deki oyuncular", '''
<p>Bilgilerini para karşılığında satmayız. Ancak ABD'nin bazı eyalet yasaları (Kaliforniya'nın CCPA'sı gibi), reklam ortaklarının kişiselleştirilmiş reklam için tanımlayıcıları almasını "satış" ya da "paylaşım" sayar. Bu yasal anlamda, kişiselleştirilmiş reklam için Unity'ye ve Google'a şu kategorilerdeki bilgileri "satmış" ya da "paylaşmış" sayılabiliriz: tanımlayıcılar (reklam kimliği, IP adresi), uygulama içi etkinlik (reklamlarla etkileşim) ve yaklaşık konum. Bunu oyunun Ayarlar'ındaki "Verimi satma, paylaşma" anahtarından, Google'ın mesajından ya da telefonunun reklam ayarlarından reddedebilirsin.</p>
<p>Topladığımız bilgi kategorileri, kaynakları (sen ve telefonun), amaçları ve saklama süreleri yukarıdaki bölümlerde. Hassas kişisel bilgi toplamayız. 16 yaşından küçüklerin bilgilerini bilerek satmaz ya da paylaşmayız.</p>
<p>Eyaletinin yasası sana hangi bilgileri topladığımızı öğrenme, düzeltilmesini ya da silinmesini isteme, satışı ve paylaşımı reddetme ve reddedilen bir talebe itiraz etme hakları verebilir. Bunun için bize e-postayla yazman yeterli. Bu haklarını kullandığın için sana farklı davranmayız.</p>'''),
    ("silme", "Verilerini silmek", f'''
<p><strong>Çevrimiçi veriler.</strong> Oyunda Ayarlar → Hesap → Çevrimiçi verilerimi sil'e dokun ve onayla: oyun hesabın, adın, bulut yedeğin, Game Center ya da Play Oyunlar bağlantın, arkadaş kodun, arkadaş listen, seni bekleyen enerji hediyeleri ve düello sonuçların silinir, tablolardaki satırların kalkar ve arkadaşlarının listesinden çıkarsın. Telefonundaki ilerlemen kalır. Bize yazarak da silinmesini isteyebilirsin.</p>
<p><strong>Telefonundaki kayıt.</strong> Oyunu telefonundan kaldırırsan ilerlemen, ayarların, yaş grubun, izin tercihlerin ve planlanmış hatırlatmalar silinir.</p>
<p><strong>İsimsiz istatistikler.</strong> Kimseye bağlı olmadıkları için tek tek silinemezler. Ayarlar → Oyun verileri'ni kapatınca telefonunda bekleyen sayılar silinir ve yenisi gönderilmez.</p>
<p><strong>Kalanlar.</strong> Firebase Analytics ve Crashlytics kayıtları adına değil, oyunun telefondaki kopyasına özgü kimliklere bağlıdır ve yukarıdaki sürelerle kendiliğinden silinir. Reklam ortakları reklam için işledikleri bilgileri kendi politikalarına göre saklar ve siler; telefonunun ayarlarından reklam kimliğini silebilir ya da sıfırlayabilirsin. Apple ve Google satın alma kayıtlarını kendi politikalarına göre tutar. Bir sorun ya da istek için {mailto("Snake Hunters veri silme", PRIVACY_MAIL)} adresine yazabilirsin; yazışmamız iş bittikten sonra en geç bir yıl içinde silinir.</p>'''),
    ("cocuklar", "Çocuklar ve gençler", f'''
<p>Snake Hunters 13 yaş ve üzeri içindir; 13 yaşından küçük çocuklara yönelik değildir. Oyun doğum yılını gerektiği ilk anda (ilk reklamdan ya da bir gizlilik ayarını açmadan önce) sorar ve buna göre davranır; "Söylemek istemiyorum" diyen küçük sayılır:</p>
<ul>
<li><strong>İzin yaşının altındaysan (Türkiye'de 18; AEA'da ve Birleşik Krallık'ta ülkene göre 13 ile 16 arası, örneğin Birleşik Krallık'ta 13, Fransa'da 15, Almanya'da 16; diğer ülkelerde 16):</strong> izin sorulmaz; Google Analytics ve kişiselleştirilmiş reklam kapalı kalır, iOS'ta takip sorusu gösterilmez. AEA'da, Birleşik Krallık'ta ve İsviçre'de çökme raporları da gönderilmez. Reklamlar ilgi alanlarına göre seçilmez.</li>
<li><strong>13 yaşından küçüksen:</strong> bunlara ek olarak reklam ortaklarına seni çocuk olarak işlemeleri bildirilir.</li>
<li><strong>Çevrimiçi oyunda:</strong> 13 yaşından küçüksen ya da yaşını söylemediysen oyuncu adını kendin yazamazsın, hazır kelimelerden bir ad verilir; sohbet zaten yoktur.</li>
</ul>
<p>13 yaşından küçük bir çocuğun bilgilerinin bize ulaştığını düşünüyorsan {mailto(to=PRIVACY_MAIL)} adresine yaz; bilgileri sileriz.</p>'''),
    ("guvenlik", "Güvenlik", '''
<p>Analitik, çökme raporu, reklam ve çevrimiçi oyun bilgileri telefonunla sunucular arasında şifreli bağlantıyla (HTTPS/TLS; birlikte oyun trafiği Relay'de DTLS) gider. Kart bilgilerini hiç görmeyiz. Bir veri ihlali olursa yasaların istediği şekilde Kurul'a ve gerekirse sana haber veririz.</p>'''),
    ("degisiklikler", "Değişiklikler", '''
<p>Bu politikayı değiştirirsek güncel hâlini bu sayfada, yeni tarihiyle yayınlarız. Yeni bir amaç izin gerektiriyorsa iznini yeniden sorarız.</p>'''),
]

SH_PRIVACY_SUMMARY_EN = ("In short", [
    "We do not ask for your name, email address or phone number in order to play. You do not need an account to play; if you don't use the online features and don't buy anything, your progress is stored only on your phone. If you do, a copy of your progress is backed up in your anonymous game account so it comes back when you change phone.",
    "If you use the online features (friends, duels, co-op play, leaderboards), an anonymous game account is created; your player name, scores and online status are visible to other players. There is no chat.",
    "The game counts which chapters you find hard, without your name or ID; you can turn this off with the Game data switch in Settings. In Türkiye, the European Economic Area, the UK and Switzerland, Google Analytics is not used; personalised ads run only if you allow them.",
    "If you are under the age of consent (18 in Türkiye; in the EEA and the UK your country's own, between 13 and 16, for example 13 in the UK, 15 in France, 16 in Germany; 16 elsewhere), you are not asked for consent; Google Analytics and personalised ads stay off.",
    "Apple and Google handle purchases; we never see your card details. We don't sell your information for money."])

SH_PRIVACY_EN_1 = [
    ("scope", "What this policy covers", f'''
<p>This policy covers Symbol Interactive's mobile game <strong>Snake Hunters</strong> (called Yılan Avcıları inside the game) on iOS and Android, test versions included: what information it processes and why, who receives it, how long it is kept and what your rights are. It is our privacy notice under Türkiye's Personal Data Protection Law No. 6698 (KVKK) and the information the GDPR requires for players in Europe.</p>
<p>Star Jars Sort Deluxe has its own <a href="{u("privacy", "en")}">privacy policy</a>. For this website (symbolinteractive.com.tr) itself, the <a href="{u("privacy", "en")}#site">"This website" section</a> of that page applies.</p>'''),
    ("controller", "Data controller and contact", f'''
<p>The data controller is <strong>{CONTROLLER}</strong>, an individual developer making games as Symbol Interactive, Aydın, Türkiye.</p>
<p>For any question or request: {mailto(to=PRIVACY_MAIL)}. If you want to apply in writing by post, ask us for our postal address by email.</p>'''),
    ("information", "What information we process, and why", '''
<p>Information is collected automatically while the game runs, through the game and the service providers' libraries (SDKs) inside it; and by email if you write to us. Which information is processed where and on what basis is in <a href="#legal-bases">legal bases</a> and <a href="#consent">consent</a>.</p>
<h3>Your save on your phone</h3>
<p>Your progress (the chapters you've unlocked and your stars, your hunters and their levels, the items in your bag, your gold, gems and energy, your quests, achievements and login calendar), your settings and your consent choices are kept on your phone. If you never use the online features and never buy anything, this save stays on your phone and the game does not send it to us or to a server; if you remove the game from your phone, the save is deleted too. If you use the online features or buy something, the <strong>cloud backup</strong> below starts, and only the data described below is stored on a server.</p>
<p>To rank offers and rewarded-ad suggestions, the game also keeps on your phone how many days you have been playing, your spending level (none, low, medium or high), your habit of watching ads, and the number of attempts and consecutive losses in each chapter. These do not change prices or the products in the store; if you lose several times in a row, only the first waves of the next attempt become a little easier. This information does not leave your phone; only the name of your spending level is added to chapter events if analytics is on.</p>
<h3>Age question</h3>
<p>The game asks for your year of birth the first time it needs it: before the first ad; when you want to turn on a privacy setting in Settings; or the first time you want to buy a chest with gems. You can also say "Rather not say". Only your age group (under 13, under the age of consent, or older; the age of consent is 18 in Türkiye, your country's own between 13 and 16 in the EEA and the UK, and 16 elsewhere) and whether you are 18 or over are kept on your phone. Your year of birth is never saved or sent anywhere, and your age group doesn't reach us either. Ad partners receive only a signal, so that they choose ads accordingly (<a href="#children">children and teenagers</a>).</p>
<h3>Reminders</h3>
<p>The game schedules local reminders on your phone to alert you when your energy has refilled and when the next day's reward in your login calendar is ready. It asks for notification permission once, after your first run, not at launch. Your phone itself schedules and shows the reminders; no information leaves your phone for this. You can turn them off at any time in your phone's notification settings.</p>
<h3 id="cevrimici">Online play</h3>
<p>Friends, duels, co-op play and weekly leaderboards are optional. When you switch on any of these for the first time, the game creates an anonymous game account for you on Unity Gaming Services (Unity Technologies). It does not ask for an email address, phone number or password. If you have no internet connection, nothing is sent.</p>
<ul>
<li><strong>Game account:</strong> a random ID issued by Unity and a session key stored on your phone. If you wish, you can link your account to Game Center on iPhone or Google Play Games on Android in Settings → Account → Cloud backup, so that your progress, friends and results come with you when you change phone. If you do link it, Apple or Google gives Unity that account's player ID and a signed proof of it; the ID is connected to your game account at Unity. Your Game Center or Play Games name is only shown on your phone, on the card; we do not receive your email address, we show nothing to other players and we do not send you emails.</li>
<li><strong>Cloud backup:</strong> if you have used the online features or bought something, the game writes a copy of your progress (the save above, without your consent choices) to your game account in Unity Cloud Save: at most every 5 minutes, right after a purchase and when you put the game in the background. Next to the copy are the number of regions you've cleared and chapters you've won, your gems and your hunter level; when two phones' saves differ, you choose which one to keep by these. If you have no account when you buy something, an anonymous one is opened, so the gems you bought are not lost.</li>
<li><strong>Player name:</strong> by default, your name is taken from Google Play Games or Game Center; you can change it to whatever you like. Your name is visible to your friends, your opponents and, on the leaderboards, to other players. Inappropriate words are filtered out; another player can report a name, and a name found to be inappropriate on review is reset. If you are under 13 or have not told us your age, you cannot type your own name; you are given a name made up of preset words, and the dice picks another preset name.</li>
<li><strong>Friends:</strong> your friend code (a random code of 8 letters and digits issued by our server; it is stored with your game account ID so that a player who types it can find you), your friend requests and your friends list. Your friends can see whether you are online and where you are in the game (for example, which region or duel you are in). You can send a friend a preset emote, an energy gift, and a duel invitation (a room code); emotes and invitations are not stored, they are only delivered at that moment. <strong>Friend link:</strong> if you share your link from Friends, it carries your player ID, your friend code and a random key issued by our server. When a player opens it and taps "Add", their ID waits on the server for you, and your game accepts that request by itself. Someone without the game who opens the link sees, at snake-hunters.web.app (Google Firebase Hosting), a page that shows only your friend code; the page uses no cookies, analytics or ads.</li>
<li><strong>Preset phrases and energy gifts:</strong> the phrase or gift you send, to whom it was sent and when. There is no chat; free text cannot be sent.</li>
<li><strong>Duels:</strong> your opponent sees your name, your hunter level and, during play, your live score, your hearts and the number of snakes you have left. The result (score, time, the run's seed and the cards you chose) is stored to check for cheating and to calculate your Versus League points.</li>
<li><strong>Hunt together:</strong> your partner sees your name, your hunter, your hunter's location during the run, the cards you choose, and the shared score. The two phones connect through Unity Relay; your IP address goes to the Relay server for the connection, and the connection closes when the run ends. Co-op runs are not recorded.</li>
<li><strong>Weekly leaderboards:</strong> your name, your Versus League points and your best score in endless mode are shown on public leaderboards.</li>
<li><strong>Co-op play:</strong> the room code, your name and whether you are ready are visible to your partner. During play, your moves are sent to your partner via Unity Relay (Unity Gaming Services) servers; Relay does not store them.</li>
<li><strong>Reports:</strong> if you report a name, the reported name, your game account ID and the time are stored for review.</li>
<li><strong>IP address:</strong> Unity's servers process your IP address to establish the connection and to prevent abuse.</li>
</ul>
<p>We use this information only to provide the online features and to prevent cheating and abuse; we do not use it for advertising or analytics.</p>
<h3>Purchases</h3>
<p>You can buy some items in the game (gems, energy packs and hunters, for example) with real money. The App Store or Google Play takes the payment; we never see your card details. From the store we receive only the purchase receipt (which product, the transaction ID, the time), which we check on your phone to give you the item. If analytics is on, which product you bought also goes to Firebase Analytics.</p>
<p>What a chest bought with gems holds is random; its odds are shown on the chest in the game. These chests are sold only to players who say they are 18 or over, and never in Belgium or Brazil. Chests you earn in runs, quests and from ads are open to everyone. Packs bought with money hold nothing random.</p>
<h3>Ads</h3>
<p>The game shows ads from ironSource Ads, Unity Ads and Google AdMob through Unity LevelPlay. Whether to watch rewarded ads is your choice: ads you watch for a reward, such as energy, a second chance, doubling the gold at the end of a run, refreshing the cards, the daily chest or doubling the login calendar's reward. Some players who have never made a purchase may see an interstitial ad when moving on to the next chapter after winning a few chapters; players who have made a purchase are not shown interstitial ads. There are no banner ads.</p>
<p>To choose, show and count ads and to prevent fraud, these services process your IP address and the approximate location it suggests, device information (such as model, operating system and language), how you interact with ads and, if you allow it, your advertising ID (the advertising ID on Android; the IDFA on iOS, only if you allow app tracking). For this, ads store and read a little information on your phone, for example so the same ad isn't shown again and again and fake impressions are filtered out; this happens even when ads aren't personalised. For personalised ads, ad partners may combine this with information from other apps and websites to guess your interests; without personalisation, ads are not chosen by your interests. If analytics is on, we measure ad impressions and revenue (ad network, ad format, where the ad was shown, amount) in Firebase Analytics.</p>
<h3>Anonymous game statistics</h3>
<p>To balance the game's difficulty, the game sends anonymous numbers to our own server: how many times each chapter is started each day (first attempts are counted separately), how many are won or lost, which wave you reached in lost runs, the total time spent in chapters; the numbers of cards picked, chests opened, rewarded ads watched and items purchased; the total estimated ad revenue reported by the ad network for that day, and whether any ads were watched or any purchases were made that day. Only the date of the day, the day the game was installed, the game version and the platform (iOS or Android) are sent along with the numbers. Your name, your player name, your game account ID, your advertising ID, your device ID and time-of-day information are not part of these numbers; the server adds the incoming numbers to totals and keeps no record per phone. Unity Gaming Services stores the numbers on our behalf; they are not shared with anyone else and are not used for advertising. Unity's anonymous game account session is used for sending; this ID is not stored with the numbers. The statistics are on in every country; you can turn them off in Settings → Game data, and when you do, numbers not yet sent are also deleted.</p>
<h3>Google Analytics</h3>
<p>In countries other than Türkiye, the European Economic Area (EEA), the UK and Switzerland, we also use Google Firebase Analytics to improve the game. Analytics processes how you interact with the game (runs started, finished and lost; which chapter, which wave and which attempt you are on, and your spending level; cards picked, chests opened, achievements, energy running out, ads watched and purchases), device and app information (model, operating system, app version, language), an ID unique to the game's copy on this phone, and the approximate location derived from your IP address (country and city level). Analytics does not collect the advertising ID. It runs once you have given your age and it is clear that you are over the age of consent; if you are under the age of consent or haven't given your age, it doesn't run. In Türkiye, the EEA, the UK and Switzerland, Analytics is never used. You can turn it off in Settings → Game data; when it is off, it collects no data.</p>
<h3>Crash reports</h3>
<p>To find and fix bugs we use Firebase Crashlytics. When the game crashes or logs an error, Crashlytics receives the error log, diagnostic information (device model, operating system and app version, memory state, time) and a random installation ID. In the EEA, the UK and Switzerland, crash reports are sent only if you allow it.</p>
<h3>Remote settings</h3>
<p>With Firebase Remote Config we change some of the game's settings (for example energy and reward amounts and ad limits) without releasing an update. The settings are the same for everyone, not chosen per person. For this, Firebase uses an ID unique to this installation of the game (the Firebase installation ID).</p>
<h3>Your consent choices</h3>
<p>The permissions you give or refuse are stored on your phone, so that you aren't asked at every launch and so that they can be passed on to ad partners.</p>
<h3>Support emails</h3>
<p>If you write to us, we use your address and message only to answer you and carry out your request.</p>'''),
]

SH_PRIVACY_EN_2 = [
    ("legal-bases", "Legal bases", table("The legal basis for each purpose", ["Purpose", "KVKK", "GDPR (EEA, UK, Switzerland)"], [
        ("Purchases", "Entering into and performing a contract (Art. 5(2)(c))", "Contract (Art. 6(1)(b))"),
        ("Online play: account, name, cloud backup, friends, duels, leaderboards, co-op play", "Entering into and performing a contract (Art. 5(2)(c))", "Contract (Art. 6(1)(b))"),
        ("Preventing cheating and abuse, name reports", "Legitimate interests (Art. 5(2)(f))", "Legitimate interests (Art. 6(1)(f))"),
        ("Support emails and rights requests", "Performing a contract; legal obligation (Art. 5(2)(c), (ç))", "Contract; legal obligation (Art. 6(1)(b), (c))"),
        ("Anonymous game statistics", "Legitimate interests (Art. 5(2)(f)); the numbers identify no one", "Legitimate interests (Art. 6(1)(f)); information read from the phone counts as strictly necessary audience measurement, and in the UK falls under PECR's statistics exemption"),
        ("Personalised ads", "Explicit consent (Art. 5(1))", "Consent (Art. 6(1)(a)), through Google's consent message"),
        ("Showing and counting ads, preventing fraud", "Legitimate interests (Art. 5(2)(f))", "Legitimate interests (Art. 6(1)(f)); storing and reading information on the phone follows your choice in the consent message"),
        ("Crash reports", "Legitimate interests (Art. 5(2)(f))", "Consent (Art. 6(1)(a))"),
        ("Remote settings", "Legitimate interests (Art. 5(2)(f))", "Legitimate interests (Art. 6(1)(f))"),
        ("Lawful requests from authorities", "Required by law; legal obligation (Art. 5(2)(a), (ç))", "Legal obligation (Art. 6(1)(c))"),
    ]) + '''
<p>Our legitimate interest is keeping the game working, safe, balanced and free to play. You can object to this processing.</p>
<p><strong>In other countries</strong> Google Analytics and crash reports rely on our legitimate interests; personalised ads follow your phone's settings (app tracking on iOS, the advertising ID on Android) and the opt-out rights your country's law gives you. You can turn off the anonymous statistics and Google Analytics in Settings → Game data.</p>
<p><strong>What is required and what is not.</strong> You don't need to give any permission to play the game. Anonymous statistics, Google Analytics, crash reports where we ask, personalised ads and notifications are optional; turning them off or refusing them doesn't stop you playing.</p>
<p><strong>Automated decisions.</strong> We make no decision based solely on automated processing that has legal or similarly significant effects on you. The player information kept on your phone (<a href="#information">above</a>) only affects the order of offers and ad suggestions. If you allow personalised ads, ad partners build a profile to guess your interests.</p>'''),
    ("consent", "Where and how we ask for consent", '''
<ul>
<li><strong>Türkiye:</strong> the game asks about personalised ads on its own consent card, before the first ad, and not at launch. "Yes" and "No" are the same size; if you don't allow it, it stays off. No consent is asked for analytics: Google Analytics is not used, and no consent is needed for the anonymous statistics.</li>
<li><strong>EEA, UK and Switzerland:</strong> No consent is asked for analytics: Google Analytics is not used, and no consent is needed for the anonymous statistics. Crash reports are sent only if you turn them on in Settings. Before the first ad, a short card from the game comes first, followed by Google's consent message; that message asks about ad partners and ad personalisation. Ads are personalised only if you agree there. If Google's message can't be shown, or you don't agree, ads are not personalised, and you can still watch an ad for a reward. If you say "Not now" on the game's short card, that ad is not shown and the card comes back at the next ad.</li>
<li><strong>US states with privacy laws:</strong> through Google's state message or the "Don't sell or share my data" switch in the game's Settings, you can opt out of your information being used for personalised ads (a "sale" or "sharing" in those laws' words).</li>
<li><strong>iOS:</strong> the advertising ID (IDFA) is used only if you allow app tracking when Apple's prompt asks. The prompt comes after a short one-button explanation from the game, and only when ads can be personalised; if you are under age, it is never shown.</li>
<li><strong>Under the age of consent</strong> (18 in Türkiye; 13–16 by country in the EEA and the UK; 16 elsewhere): no consent is asked; Google Analytics and personalised ads stay off.</li>
</ul>
<p>You can change your choice at any time in Settings. The <strong>Game data</strong> switch turns the anonymous statistics on and off in every country, and outside Türkiye, the EEA, the UK and Switzerland it also turns Google Analytics on and off; in Türkiye there is also <strong>Personalised ads</strong>, in the EEA, the UK and Switzerland <strong>Crash reports</strong>, and in the US the <strong>Don't sell or share my data</strong> switch. When Google's message can be reopened, an <strong>Ad privacy options</strong> button appears; the <strong>Privacy</strong> button opens this policy. If you haven't given your age yet, your year of birth is asked before you turn a setting on; if you are under the age of consent, these settings can't be turned on. Everywhere, you can also use your phone's settings: on iOS, turn off tracking for the game in Settings → Privacy &amp; Security → Tracking; on Android, delete or reset your advertising ID in the ads section of your phone's settings. Withdrawing consent does not affect processing that took place before.</p>'''),
    ("recipients", "Who receives it", '''
<p>We don't sell your information to anyone for money. For the purposes above, information goes to these companies:</p>
<ul>
<li><strong>Google</strong> (Google LLC and its affiliates). For Firebase Crashlytics, Remote Config and Analytics, Google is our <strong>processor</strong>, acting on our behalf and instructions. For AdMob, Google Play and Google Play Games, Google is a separate <strong>controller</strong> that also uses information for its own purposes. <a href="https://policies.google.com/privacy">Google Privacy Policy</a>, <a href="https://firebase.google.com/support/privacy">Privacy and security in Firebase</a>, <a href="https://policies.google.com/technologies/partner-sites">How Google uses information from sites or apps that use its services</a>.</li>
<li><strong>Unity</strong> (Unity Technologies and its affiliates; ironSource is a Unity company): LevelPlay, Unity Ads and ironSource Ads for advertising; Unity is a separate controller of ad data. Unity Gaming Services for online play and anonymous game statistics (game account, friends, rooms and matchmaking, Relay, leaderboards, server code); here Unity is our <strong>processor</strong>, acting on our behalf. <a href="https://unity.com/legal/game-player-and-app-user-privacy-policy">Unity Game Player and App User Privacy Policy</a>.</li>
<li><strong>Apple</strong> (Apple Inc. and its affiliates): the App Store, purchases, Game Center and Sign in with Apple; Apple is a separate controller. <a href="https://www.apple.com/legal/privacy/">Apple Privacy Policy</a>.</li>
<li><strong>Yöncü Bilişim Çözümleri</strong> (Türkiye): the mail service that hosts the emails you send us. It is our <strong>processor</strong>, acting on our behalf.</li>
</ul>
<p><strong>Other players.</strong> If you use the online features, other players can see your player name, your scores, your Versus League rating and your live status in a duel; your friends can also see your online status. There is no chat.</p>
<p>If a law or a decision of a competent authority requires it, we also share information with the competent authorities.</p>'''),
    ("transfers", "Transfers abroad", '''
<p>Your information is processed outside Türkiye: anonymous game statistics, analytics, crash reports, remote settings, ad data and online-play data on the servers of Google and Unity, in several countries, mainly the United States. These transfers are made for the purposes above and only to the companies above. Transfers from Türkiye are subject to Article 9 of the KVKK.</p>
<p>For players in the EEA, the UK and Switzerland, transfers to the United States rely on the EU-US Data Privacy Framework and its UK and Swiss extensions where the recipient is certified (such as Google), and otherwise on the European Commission's standard contractual clauses (such as Unity). You can ask us for a copy of these safeguards.</p>'''),
]

SH_PRIVACY_EN_3 = [
    ("retention", "How long we keep it", '''
<ul>
<li><strong>Your save on your phone, your age group and your consent choices:</strong> on your phone, until you remove the game.</li>
<li><strong>Anonymous game statistics:</strong> days that can't be sent wait on your phone for up to 14 days; on the server only the totals remain, and they are deleted after 25 months at the latest.</li>
<li><strong>Google Analytics:</strong> event data is deleted after 14 months at the latest. Aggregate figures made from it that identify no one (daily player counts, for example) may be kept longer.</li>
<li><strong>Crash reports:</strong> 90 days.</li>
<li><strong>Game account, player name, cloud backup and friends list:</strong> until you delete them in Settings or write to us and ask us to delete them; they are deleted automatically if you do not sign in for 24 months.</li>
<li><strong>Duel results:</strong> 90 days; results set aside on suspicion of cheating (a duel or Endless score) are also kept for 90 days.</li>
<li><strong>Energy gifts:</strong> an energy gift sent by a friend waits on the server until you open your game and collect it (who it came from and when it was sent); it is deleted once collected or after 7 days at the latest. For the one-gift-per-day limit, the day you sent a gift is kept for one day.</li>
<li><strong>Friend link:</strong> the link key is kept until you delete your online data (old links then stop working). The ID of a player who came by your link waits until your game collects it; it is deleted once collected or after 7 days at the latest.</li>
<li><strong>Weekly leaderboards:</strong> the Versus League and Endless leaderboards are reset every Monday; past weeks are not stored.</li>
<li><strong>Name reports:</strong> for no more than 90 days after the review has been completed.</li>
<li><strong>Co-op play:</strong> Relay does not store game traffic; room information is deleted when the game ends.</li>
<li><strong>Firebase installation ID:</strong> deleted by Firebase after 270 days without use.</li>
<li><strong>Ad partners:</strong> for the periods in their own policies (linked above).</li>
<li><strong>Purchases:</strong> the items you bought are kept as part of the save on your phone. Apple and Google keep their own purchase records under their own policies.</li>
<li><strong>Support emails:</strong> deleted within a year of the matter being closed.</li>
</ul>
<p>When a period ends, the information is deleted or made anonymous so that it identifies no one.</p>'''),
    ("rights", "Your rights", f'''
<p>Under Article 11 of the KVKK you can: learn whether your personal data is processed; if it is, ask for information about it; learn why it is processed and whether it is used for that purpose; know who receives it in Türkiye or abroad; have it corrected if it is incomplete or wrong; have it deleted or destroyed where the law's conditions are met; have corrections and deletions passed on to whoever received it; object to a result against you that comes solely from automated analysis; and claim compensation if unlawful processing has harmed you.</p>
<p>If you are in the EEA, the UK or Switzerland, the GDPR and similar laws also give you the right to access your information, have it corrected or deleted, restrict its processing, receive it in a portable format, object to processing based on legitimate interests and withdraw your consent at any time. If the law where you live gives you other rights (for example the LGPD in Brazil), you can use them the same way.</p>
<h3>How to apply</h3>
<ul>
<li><strong>By email:</strong> write to {mailto(to=PRIVACY_MAIL)}.</li>
<li><strong>In writing:</strong> ask us for our postal address by email.</li>
</ul>
<p>We answer within 30 days, free of charge, in writing (by email). If we need to be sure who you are, we may ask for more information. If you have not used the online features, the records held in Firebase and by our advertising partners are kept under identifiers specific to the installation on your phone, not under your name or email address; if we cannot link these records to you, we will tell you so. When making a request about your online account, it is enough to give your in-game friend code.</p>
<p><strong>Complaints.</strong> If your application is refused, you find our answer inadequate or we don't answer in time, you can complain to the <a href="https://www.kvkk.gov.tr">Personal Data Protection Board</a> in Türkiye within 30 days of learning our answer, and in any case within 60 days of your application. If you are in Europe, you can complain to the data protection authority of the country you live in.</p>'''),
    ("us", "Players in the United States", '''
<p>We don't sell your information for money. But some US state laws (such as California's CCPA) count ad partners receiving identifiers for personalised advertising as a "sale" or "sharing". In that legal sense, we may "sell" or "share" these categories of information with Unity and Google for personalised ads: identifiers (advertising ID, IP address), in-app activity (how you interact with ads) and approximate location. You can opt out with the "Don't sell or share my data" switch in the game's Settings, in Google's message, or in your phone's ad settings.</p>
<p>The categories of information we collect, their sources (you and your phone), purposes and retention periods are in the sections above. We collect no sensitive personal information. We do not knowingly sell or share the information of anyone under 16.</p>
<p>Your state's law may give you the right to know what information we collect, to have it corrected or deleted, to opt out of sale and sharing, and to appeal a refused request. Just email us. We won't treat you differently for using these rights.</p>'''),
    ("deleting", "Deleting your data", f'''
<p><strong>Online data.</strong> In the game, tap Settings → Account → Delete my online data and confirm: your game account, your name, your cloud backup, your Game Center or Play Games link, your friend code, friend list, energy gifts waiting for you, and duel results are deleted, your entries on the leaderboards are removed and you disappear from your friends' lists. Your progress on your phone remains. You can also ask us to delete it by writing to us.</p>
<p><strong>The save on your phone.</strong> If you remove the game from your phone, your progress, settings, age group, consent choices and scheduled reminders are deleted.</p>
<p><strong>Anonymous statistics.</strong> Because they are not linked to anyone, they cannot be deleted one by one. When you turn off Settings → Game data, the numbers waiting on your phone are deleted and no new ones are sent.</p>
<p><strong>What remains.</strong> Records in Firebase Analytics and Crashlytics are tied not to your name but to IDs unique to the game's copy on your phone, and they are deleted on their own after the periods above. Ad partners keep and delete what they processed for ads under their own policies; you can delete or reset your advertising ID in your phone's settings. Apple and Google keep records of your purchases under their own policies. For a problem or request you can write to {mailto("Snake Hunters data deletion", PRIVACY_MAIL)}; the emails we exchange are deleted within a year of the matter being closed.</p>'''),
    ("children", "Children and teenagers", f'''
<p>Snake Hunters is for ages 13 and up; it is not directed at children under 13. The game asks for your year of birth the first time it needs it (before the first ad or before you turn on a privacy setting) and acts on it; "Rather not say" counts as under age:</p>
<ul>
<li><strong>If you are under the age of consent (18 in Türkiye; in the EEA and the UK your country's own, between 13 and 16, for example 13 in the UK, 15 in France, 16 in Germany; 16 elsewhere):</strong> no consent is asked; Google Analytics and personalised ads stay off and the iOS tracking prompt is not shown. In the EEA, the UK and Switzerland crash reports are not sent either. Ads are not chosen by your interests.</li>
<li><strong>Under 13:</strong> in addition, ad partners are told to treat you as a child.</li>
<li><strong>In online play:</strong> if you are under 13 or have not told us your age, you cannot type your own player name; a name made up of preset words is assigned to you; there is no chat in any case.</li>
</ul>
<p>If you think a child under 13 has given us information, write to {mailto(to=PRIVACY_MAIL)} and we will delete it.</p>'''),
    ("security", "Security", '''
<p>Analytics, crash report, advertising and online play information travels between your phone and the servers over an encrypted connection (HTTPS/TLS; co-op play traffic uses DTLS in Relay). We never see your card details. If a data breach happens, we notify the Board and, where needed, you, as the law requires.</p>'''),
    ("changes", "Changes", '''
<p>If we change this policy, we publish the new version on this page with its new date. If a new purpose needs your consent, we ask for it again.</p>'''),
]

SH_PRIVACY_SUMMARY = {"tr": SH_PRIVACY_SUMMARY_TR, "en": SH_PRIVACY_SUMMARY_EN}
SH_PRIVACY = {"tr": SH_PRIVACY_TR, "en": SH_PRIVACY_EN_1 + SH_PRIVACY_EN_2 + SH_PRIVACY_EN_3}

SH_L = {"tr": {"privacy": "Snake Hunters gizlilik politikası", "applies": "Snake Hunters'ın (Yılan Avcıları) iOS ve Android sürümleri için geçerlidir.",
               "privacy_desc": "Snake Hunters'ın gizlilik politikası (KVKK aydınlatma metni ve GDPR bilgilendirmesi)."},
        "en": {"privacy": "Snake Hunters privacy policy", "applies": "Applies to Snake Hunters on iOS and Android.",
               "privacy_desc": "Privacy policy of Snake Hunters (KVKK notice and GDPR information)."}}

# Snake Hunters' own support page (2026-12-11, release audit): the game's Settings → Destek opens it (HomeUi.SupportUrl). The studio's
# /destek.html speaks of Star Jars' cloud save; this one tells what Snake Hunters really has (progress on the phone, the online account,
# reports and blocks). Unannounced: noindex like its privacy page. When the game gets a cloud save, "İlerlemem" changes first.
SH_SUPPORT = {
    "tr": f"""<h1>Snake Hunters destek</h1>
<p class="lede">Bir sorun mu var, bir önerin mi? {mailto("Snake Hunters")} adresine yaz.</p>
<p>Telefonunun modelini, oyunun Ayarlar ekranının altında yazan sürüm numarasını ve ne olduğunu kısaca anlatırsan daha çabuk yardım edebiliriz.</p>
<h2>İlerlemem nerede saklanıyor?</h2>
<p>Telefonunda. Oyunu silersen ilerlemen de silinir. Arkadaşlar, düello ve tablolar için oyun senin adına adsız bir çevrimiçi hesap açar; bu hesapta ilerlemen değil, oyuncu adın, arkadaş listen ve skorların durur.</p>
<h2>Satın aldığım bir şey görünmüyor</h2>
<p>Kalıcı satın almalar, aynı App Store ya da Google Play hesabıyla Ayarlar'daki <strong>Satın alımları geri yükle</strong>'ye dokununca geri gelir. Elmas gibi harcanan alımlar gelmediyse bize yaz; satın alma tarihini ve mağazanın gönderdiği makbuzu eklemen yeterli.</p>
<h2>Para iadesi</h2>
<p>Ödemeleri mağazalar alır, iadeyi de onlar yapar: App Store için <a href="https://reportaproblem.apple.com">reportaproblem.apple.com</a>, Google Play için <a href="https://support.google.com/googleplay/answer/2479637">Google Play iade sayfası</a>.</p>
<h2>Bir oyuncuyu bildirmek ya da engellemek istiyorum</h2>
<p>Tablolarda bir oyuncunun adına ya da Arkadaşlar'da yüzüne dokun: <strong>Adı uygunsuz</strong>, <strong>Hile yapıyor</strong> ya da <strong>Engelle</strong>'yi seç. Düelloda ya da birlikte oyunda karşılaştığın son üç oyuncu Ayarlar → Hesap → <strong>Son karşılaştıkların</strong>'da durur. Engellediğin oyuncuyu bir daha rastgele düelloda karşına çıkarmayız, adını da göstermeyiz. Üç farklı oyuncu aynı adı bildirirse o ad kendiliğinden hazır bir kelime adına döner. Acil ya da ağır bir durum için bize oyuncunun adı ve saatiyle yaz.</p>
<h2>Reklam ve gizlilik tercihlerimi değiştirmek istiyorum</h2>
<p>İzin sorulan ülkelerde Ayarlar'daki <strong>Reklam gizlilik seçenekleri</strong> ve Ayarlar'daki gizlilik satırlarından seçimini istediğin an değiştirebilirsin. Ayrıntılar <a href="{u("sh-privacy", "tr")}">Snake Hunters gizlilik politikasında</a>.</p>
<h2>Çevrimiçi verilerimi silmek istiyorum</h2>
<p>Ayarlar → Hesap → <strong>Çevrimiçi verilerimi sil</strong>: oyun hesabın, adın, arkadaş listen ve gönderdiğin bildirimler silinir; telefondaki ilerlemen kalır. Oyunu açamıyorsan bize yaz. Neyin silinip neyin kaldığı <a href="{u("sh-privacy", "tr")}#silme">gizlilik politikasında</a>.</p>
<h2>Bir hata buldum ya da bir önerim var</h2>
<p>Çok iyi! {mailto("Snake Hunters")} adresine yaz; ekran görüntüsü eklersen daha da iyi.</p>""",
    "en": f"""<h1>Snake Hunters support</h1>
<p class="lede">Something wrong, or an idea to share? Write to {mailto("Snake Hunters")}.</p>
<p>Telling us your phone model, the version number at the bottom of the game's Settings and what happened helps us help you sooner.</p>
<h2>Where is my progress saved?</h2>
<p>On your phone. Deleting the game deletes your progress. For friends, duels and the leaderboards the game opens an anonymous online account for you; it holds your player name, your friends list and your scores, not your progress.</p>
<h2>Something I bought is missing</h2>
<p>Permanent purchases come back when you tap <strong>Restore purchases</strong> in Settings with the same App Store or Google Play account. If something you spend, such as gems, did not arrive, write to us with the purchase date and the receipt the store sent you.</p>
<h2>Refunds</h2>
<p>The stores take the payments and handle refunds: <a href="https://reportaproblem.apple.com">reportaproblem.apple.com</a> for the App Store, and <a href="https://support.google.com/googleplay/answer/2479637">Google Play's refund page</a> for Google Play.</p>
<h2>I want to report or block a player</h2>
<p>Tap a player's name on the leaderboards, or their face in Friends, and choose <strong>Offensive name</strong>, <strong>Cheating</strong> or <strong>Block</strong>. The last three players you met in a duel or co-op are in Settings → Account → <strong>Players you met lately</strong>. A blocked player is never matched with you in a random duel again, and their name is hidden. When three different players report the same name, it turns into a ready-made word name by itself. For anything urgent or serious, write to us with the player's name and the time.</p>
<h2>Changing my ad and privacy choices</h2>
<p>In countries where the game asks for consent, <strong>Ad privacy options</strong> and the privacy rows in Settings let you change your choice at any time. The details are in the <a href="{u("sh-privacy", "en")}">Snake Hunters privacy policy</a>.</p>
<h2>Deleting my online data</h2>
<p>Settings → Account → <strong>Delete my online data</strong>: your game account, your name, your friends list and the reports you sent are deleted; your progress on the phone stays. If you can't open the game, write to us. What is deleted and what remains is in the <a href="{u("sh-privacy", "en")}#deleting">privacy policy</a>.</p>
<h2>I found a bug, or I have an idea</h2>
<p>Great! Write to {mailto("Snake Hunters")}; a screenshot helps a lot.</p>""",
}
SH_SUPPORT_T = {"tr": ("Snake Hunters destek", "Snake Hunters (Yılan Avcıları) için destek: satın almalar, iade, oyuncu bildirme ve engelleme, çevrimiçi verileri silme."),
                "en": ("Snake Hunters support", "Support for Snake Hunters: purchases, refunds, reporting and blocking players, deleting online data.")}

# Launch day: set "live" to True, run build.py, push. /starjars and the demo's end screen (via /demo/stores.js) then show the store links.
# The demo itself (demo/starjars.html) is built by ~/.cache/star-jars-tools/ads/playable2/build_web.py and only reads this.
STORES = {"live": False, "ios": "https://apps.apple.com/app/id6830266206", "android": "https://play.google.com/store/apps/details?id=com.symbolinteractive.starjars"}

# The wrapped box on the shelf. On the day a game is announced, set this, run build.py, push: the wrapping comes off and the line under Star Jars names it.
# This repo is public, so a name goes here only once it is announced. Shape: {"name": "...", "tr": "bir cümle", "en": "one line", "url": "/... or https://...", "steam": "https://store.steampowered.com/app/..."}; url and steam are optional.
NEXT_GAME = None
NEXT_SOON = {"tr": "Sıradaki kutu", "en": "The next box"}
NEXT_STEAM = {"tr": "Steam’de istek listene ekle", "en": "Wishlist it on Steam"}

# ---------------------------------------------------------------- the game's own box

STARJARS = {
    "tr": {"title": "Star Jars Sort Deluxe · Yıldız Kavanozu", "desc": "Star Jars Sort Deluxe (Yıldız Kavanozu): yıldızları ayır, takımyıldızlarını yak. Symbol Interactive’in sakin bulmaca oyunu.",
           "alt": "Yıldız Kavanozu", "lede": "Gece göğünün altında sakin bir renk sıralama bulmacası. Yıldızları sırala, kavanozları mühürle, gerçek takımyıldızlarını yak.",
           "burst": ("Yakında!", "Çıktı!"), "say": "Bir yıldız daha!", "notes": ["Süre yok, acele yok", "İnternetsiz oynanır"], "by": "Bir Symbol Interactive oyunu", "jar": "Yıldızlarla dolu cam kavanozlar",
           "code": f"{GAME['levels']} SEVİYE · {GAME['languages']} DİL"},
    "en": {"title": "Star Jars Sort Deluxe", "desc": "Star Jars Sort Deluxe: sort the stars, light up the constellations. A calm puzzle game by Symbol Interactive.",
           "alt": "A calm sorting puzzle", "lede": "A calm colour sort puzzle under the night sky. Sort stars, seal jars and light up real constellations.",
           "burst": ("Coming<br>soon!", "Out<br>now!"), "say": "One more star!", "notes": ["No timers, no rush", "Plays offline"], "by": "A Symbol Interactive game", "jar": "Glass jars full of stars",
           "code": f"{GAME['levels']} LEVELS · {GAME['languages']} LANGUAGES"},
}


def starjars_page(lang):
    t, c = STARJARS[lang], C[lang]
    other = u("starjars", "en" if lang == "tr" else "tr")
    notes = "".join(f'<span class="note">{n}</span>' for n in t["notes"])
    ld = {"@context": "https://schema.org", "@type": "MobileApplication", "name": "Star Jars Sort Deluxe", "operatingSystem": "iOS, Android", "applicationCategory": "GameApplication",
          "description": t["desc"], "url": SITE + u("starjars", lang), "image": SITE + "/img/sj/icon.jpg", "author": {"@type": "Organization", "name": "Symbol Interactive", "url": SITE + "/"},
          "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}}
    inside = f'<img class="inside" src="/img/sj/jar.png" width="512" height="512" alt="{t["jar"]}">'
    say = c["say"]
    c_say = blister(lang, inside, ' style="color:#111"').replace(say, t["say"])
    html = f'''{head(lang, t["title"], t["desc"], "starjars", favicon="/img/starjars-icon.svg", theme="#2A1A78", og=f"/img/og-starjars-{lang}.jpg", ld=ld)}
<body>
<a class="skip" href="#title">{T[lang]["skip"]}</a>
{float_bar(lang, "starjars", other, "yellow", "sj")}
<main id="main">
<section class="peg" aria-labelledby="title">
  <div class="pack">
    <div class="hook" aria-hidden="true"></div>
    <div class="tab sjt" aria-hidden="true"><div class="slot"></div></div>
    <div class="card sjc">
      {hero_bar(lang, "starjars", other, "yellow")}
      <div class="front">
        <div>
          <span class="label">{t["alt"]}</span>
          <h1 id="title" tabindex="-1">Star Jars</h1>
          <div class="subt">Sort Deluxe</div>
          <p class="lede">{t["lede"]}</p>
          <div class="actions"><a class="btn gold" href="#dene">{PLAY_ICON}{c["play_web"]}</a>{store_buttons(lang)}</div>
          <div class="badges"><span class="age" aria-label="{c["age"]}">13+</span>{notes}<a class="maker-stamp" href="{u("home", lang)}">{zar()}{t["by"]}</a></div>
        </div>
        <div class="blisterwrap">
          <div class="burst" aria-hidden="true"><span>{t["burst"][live_i(lang)]}</span></div>
          {c_say}
        </div>
      </div>
      <div class="code" aria-hidden="true"><i></i><span>{t["code"]}</span></div>
    </div>
  </div>
</section>
{demo_block(lang, gold=True)}
{film(lang, dark=True)}
{parts(lang, night=True)}
{learn(lang)}
{more_links(lang)}
</main>
{demo_dialog(lang)}
{footer(lang, other)}
<script src="/site.js" defer></script>
</body>
</html>
'''
    write(PAGES["starjars"][lang], html)


NOT_FOUND = f'''<div class="empty">
{zar("asleep")}
<div>
<h1>Bu kutu boş</h1>
<p class="lede">Adres yanlış yazılmış ya da sayfa taşınmış olabilir.</p>
<div class="actions"><a class="btn" href="/">Ana sayfaya dön</a><a class="btn line" href="/destek.html">Destek</a></div>
<div lang="en" class="lang-block">
<h2>This box is empty</h2>
<p>The address may be mistyped, or the page may have moved.</p>
<div class="actions"><a class="btn" href="/en/">Go to the home page</a><a class="btn line" href="/en/support.html">Support</a></div>
</div>
</div>
</div>'''

# ---------------------------------------------------------------- the game's guides. Their words and numbers come from the game (data/game.json), so the site never says something the game doesn't.

def label_tile(src, alt=""):
    return f'<div class="gpic"><img src="{src}" width="560" height="560" alt="{alt}" loading="lazy"></div>'


def pagehead(label, title, lede, art="", chips=(), night=False):
    links = ""
    if chips:
        links = '<ul class="chips">' + "".join(f'<li><a href="{href}">{text}</a></li>' for href, text in chips) + "</ul>"
    pic = f'<img class="headart" src="{art}" width="560" height="560" alt="" loading="lazy">' if art else ""
    return f'<section class="pagehead{" night" if night else ""}"><div><span class="label">{label}</span><h1>{title}</h1><p class="lede">{lede}</p>{links}</div>{pic}</section>'


def try_strip(lang):
    """Every guide ends the same way: go and play it."""
    c = C[lang]
    return (f'<section class="trystrip"><div><h2>{TRY_STRIP[lang][0]}</h2><p>{TRY_STRIP[lang][1]}</p></div>'
            f'<div class="actions"><a class="btn" href="{u("starjars", lang)}#dene">{PLAY_ICON}{c["play_web"]}</a><a class="btn line" href="{u("starjars", lang)}">{c["game_page"]}</a></div></section>')


TRY_STRIP = {"tr": ("Okumak yetmez", "İki bölümü şimdi tarayıcında oyna. İndirme yok, hesap yok."), "en": ("Reading isn’t enough", "Play two boards in your browser now. No download, no account.")}

# ---- what's new

NEWS = {
    "tr": {"title": "Yenilikler", "desc": "Star Jars Sort Deluxe’e eklenen takımyıldızları, uzay bölümleri ve özellikler. En yenisi en üstte.", "lede": "Star Jars yayına hazırlanırken oyuna neler eklendi? En yenisi en üstte.", "version": "Sürüm"},
    "en": {"title": "What’s new", "desc": "The constellations, space chapters and features added to Star Jars Sort Deluxe, newest first.", "lede": "What has been added to Star Jars as it gets ready for release? Newest first.", "version": "Version"},
}
# A line that names something the guides explain links to it.
NEWS_LINKS = {"whatsnew.053.cygnus": "sky:cygnus", "whatsnew.054.cancer": "sky:cancer", "whatsnew.055.aquila": "sky:aquila", "whatsnew.057.lyra": "sky:lyra", "whatsnew.andromeda.chapter": "sky:andromeda",
              "whatsnew.054.space": "guide#uzay", "whatsnew.055.space": "guide#uzay", "whatsnew.057.space": "guide#uzay", "whatsnew.andromeda.space": "guide#uzay", "whatsnew.6i.space": "guide#uzay",
              "whatsnew.bossrules.new": "guide#bolum-kavanozlari"}


def news_body(lang):
    n = NEWS[lang]
    batches = ""
    for batch in GAMEDATA["news"]:
        lines = ""
        for line in batch["lines"]:
            text = esc(line[lang])
            target = NEWS_LINKS.get(line["key"])
            if target:
                key, _, anchor = target.partition("#")
                text = f'<a href="{u(key, lang)}{"#" + anchor if anchor else ""}">{text}</a>'
            lines += f"<li>{text}</li>"
        batches += f'<li class="batch"><h2><small>{n["version"]}</small>{batch["version"]}</h2><ul>{lines}</ul></li>'
    return f'{pagehead("Star Jars Sort Deluxe", n["title"], n["lede"], "/img/guide/comet.webp")}<section class="newslist"><ol>{batches}</ol></section>{try_strip(lang)}'


# ---- the jars and the rules

GUIDE = {
    "tr": {"title": "Kavanoz ve kural rehberi", "seo": "Star Jars kavanoz ve kural rehberi", "desc": "Star Jars Sort Deluxe’teki her kavanoz, yıldız türü, bölüm kavanozu ve uzay bölümü kuralı, tek sayfada.", "label": "Kutudan çıkan kılavuz",
           "lede": "Star Jars’ta karşına çıkacak her kavanoz, her yıldız ve her kural, oyunun kendi sözleriyle.",
           "basic_h": "Temel kural", "basic": [("pour", "Dök", "Bir kavanoza, sonra başka birine dokun. En üstteki aynı renk yıldızlar oraya geçer. Hedef ya boş olmalı ya da en üstünde aynı renk bulunmalı."),
                                                ("sort", "Ayır", "Her rengin kendi şekli var. Bir kavanozda tek renk kalana kadar sırala. Takılırsan hamleni geri alabilir ya da ipucu isteyebilirsin."),
                                                ("seal", "Mühürle", "Tek renkle dolan kavanoz mühürlenir. Her kavanoz mühürlü ya da boş kalınca seviye biter ve takımyıldızının bir yıldızı yanar.")],
           "jars_h": "Kavanozlar", "jars_p": "Yeni bir kavanoz ilk çıktığında oyun onu sana tanıtır. Hepsi burada bir arada.",
           "stars_h": "Yıldızlar ve kurallar", "stars_p": "Bazı yıldızlar ve seviyeler ek bir kuralla gelir.",
           "boss_h": "Bölüm kavanozları", "boss_p": "Her takımyıldızı, ona özel çizilmiş büyük bir kavanozla biter. Bazılarının kendi kuralı vardır.",
           "space_h": "Uzay bölümleri", "space_p": "Haritada ilerledikçe açılan özel bölümler. Her biri gerçek bir gök cismini anlatır ve kendi kuralıyla gelir.", "real": "Gerçekte"},
    "en": {"title": "Jar and rule guide", "seo": "Star Jars jar and rule guide", "desc": "Every jar, star type, chapter jar and space chapter rule in Star Jars Sort Deluxe, on one page.", "label": "The leaflet in the box",
           "lede": "Every jar, every star and every rule you’ll meet in Star Jars, in the game’s own words.",
           "basic_h": "The basic rule", "basic": [("pour", "Pour", "Tap a jar, then another. The matching stars on top move across. The target must be empty or have the same colour on top."),
                                                  ("sort", "Sort", "Every colour has its own shape. Sort until a jar holds a single colour. If you get stuck, undo a move or ask for a hint."),
                                                  ("seal", "Seal", "A jar full of one colour seals. When every jar is sealed or empty, the level ends and a star of the constellation lights up.")],
           "jars_h": "Jars", "jars_p": "The game introduces each new jar the first time it appears. Here they all are together.",
           "stars_h": "Stars and rules", "stars_p": "Some stars and levels come with an extra rule.",
           "boss_h": "Chapter jars", "boss_p": "Every constellation ends with a big jar drawn just for it. Some have a rule of their own.",
           "space_h": "Space chapters", "space_p": "Special chapters that open as you travel the map. Each tells of a real object in the sky and brings its own rule.", "real": "In reality"},
}


def guide_cards(lang, items):
    return "".join(f'<article class="gcard">{label_tile("/img/guide/" + i["key"] + ".webp")}<h3>{esc(i["title"][lang])}</h3><p>{esc(i["line"][lang])}</p></article>' for i in items)


def guide_body(lang):
    g, d = GUIDE[lang], GAMEDATA["guide"]
    chips = [("#temel", g["basic_h"]), ("#kavanozlar", g["jars_h"]), ("#yildizlar", g["stars_h"]), ("#bolum-kavanozlari", g["boss_h"]), ("#uzay", g["space_h"])]
    steps = "".join(f'<li>{label_tile("/img/guide/" + key + ".webp")}<div>{pip_die(i + 1)}<h3>{h}</h3><p>{p}</p></div></li>' for i, (key, h, p) in enumerate(g["basic"]))
    space = "".join(f'<article class="scard"><img src="/img/guide/{i["key"]}.webp" width="560" height="560" alt="" loading="lazy"><div><span class="label">{esc(i["object"][lang])}</span><h3>{esc(i["title"][lang])}</h3>'
                    f'<p class="rule">{esc(i["line"][lang])}</p><p><b>{g["real"]}:</b> {esc(i["fact"][lang])}</p></div></article>' for i in d["space"])
    return f'''{pagehead(g["label"], g["title"], g["lede"], "/img/guide/ice.webp", chips)}
<section class="gsec" id="temel" aria-labelledby="temel-h"><h2 id="temel-h">{g["basic_h"]}</h2><ol class="gsteps">{steps}</ol></section>
<section class="gsec cream" id="kavanozlar" aria-labelledby="jars-h"><h2 id="jars-h">{g["jars_h"]}</h2><p class="intro">{g["jars_p"]}</p><div class="gcards">{guide_cards(lang, d["jars"])}</div></section>
<section class="gsec" id="yildizlar" aria-labelledby="stars-h"><h2 id="stars-h">{g["stars_h"]}</h2><p class="intro">{g["stars_p"]}</p><div class="gcards">{guide_cards(lang, d["stars"])}</div></section>
<section class="gsec gold" id="bolum-kavanozlari" aria-labelledby="boss-h"><h2 id="boss-h">{g["boss_h"]}</h2><p class="intro">{g["boss_p"]}</p><div class="gcards">{guide_cards(lang, d["bosses"])}</div></section>
<section class="gsec night" id="uzay" aria-labelledby="space-h"><h2 id="space-h">{g["space_h"]}</h2><p class="intro">{g["space_p"]}</p><div class="scards">{space}</div></section>
{try_strip(lang)}'''


# ---- the sky

SKYT = {
    "tr": {"title": "Gökyüzü rehberi", "seo": "Gökyüzü rehberi: takımyıldızları nasıl bulunur?", "label": "Star Jars · Gökyüzü rehberi",
           "desc": "Star Jars’taki gerçek takımyıldızları: nasıl bulunur, en iyi ne zaman görünür, hangi efsaneyi anlatır. Her yıldızın uzaklığı, rengi ve adının anlamı.",
           "lede": "Oyundaki her takımyıldızı gökyüzünde gerçekten var. Nasıl bulunur, en iyi ne zaman görünür, hangi efsaneyi anlatır? Her yıldızın uzaklığı, rengi ve adının anlamı da burada.",
           "regions": {"north": "Kuzey göğü", "equator": "Gök ekvatoru", "zodiac": "Burç kuşağı"}, "months": ["Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran", "Temmuz", "Ağustos", "Eylül", "Ekim", "Kasım", "Aralık"],
           "cal_h": "Bu ay hangisi?", "cal_p": "Her takımyıldızının akşam 21.00 sularında en iyi göründüğü ay.", "now": "bu ay", "best_short": "En iyi: {0}",
           "best": "En iyi {0} akşamları, 21.00 sularında", "rank": "88 takımyıldızı arasında büyüklükte {0}.", "brightest": "En parlak yıldızı {0} ({1} kadir)", "count": "Bu rehberde {0} yıldız",
           "find": "Gökyüzünde bul", "legend": "Efsane", "sign": "Burç", "stars": "Yıldızları", "stars_p": "Kadir, yıldızın bize ne kadar parlak göründüğünü söyler: sayı küçüldükçe yıldız parlar.",
           "type": "Tür", "distance": "Uzaklık", "ly": "yaklaşık {0} ışık yılı", "mag": "Parlaklık", "mag_v": "{0} kadir", "name_m": "Adı", "map": "{0} takımyıldızının haritası", "all": "Tüm takımyıldızları", "crumb": "Yol",
           "prev": "Önceki", "next": "Sonraki",
           "note": "Haritadaki çizimler oyundaki hâliyledir, gökyüzündeki yerleri birebir göstermez.",
           "src": "Kaynaklar: takımyıldızı alanları Uluslararası Astronomi Birliği (IAU) sınırlarına göre; yıldız değerleri Hipparcos ve Gaia ölçümlerine dayanan Wikipedia maddelerinden; Güneş’in tarihleri EarthSky’dan. Uzaklıklar yuvarlanmıştır.",
           "seo_one": "{0} takımyıldızı: nasıl bulunur, yıldızları ve efsanesi", "desc_one": "{0} Nasıl bulunur, en iyi ne zaman görünür, yıldızları ve efsanesi."},
    "en": {"title": "Sky guide", "seo": "Sky guide: how to find the constellations", "label": "Star Jars · Sky guide",
           "desc": "The real constellations in Star Jars: how to find them, when they are best seen and the legends they tell. Every star’s distance, colour and the meaning of its name.",
           "lede": "Every constellation in the game is really up there. How do you find it, when is it best seen, what legend does it tell? Every star’s distance, colour and the meaning of its name are here too.",
           "regions": {"north": "Northern sky", "equator": "Celestial equator", "zodiac": "Zodiac"}, "months": ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"],
           "cal_h": "Which one this month?", "cal_p": "The month each constellation is best seen, around 9 p.m.", "now": "this month", "best_short": "Best in {0}",
           "best": "Best in {0}, around 9 p.m.", "rank": "No. {0} of the 88 constellations by area", "brightest": "Brightest star {0} (magnitude {1})", "count": "{0} stars in this guide",
           "find": "Find it in the sky", "legend": "Legend", "sign": "Sign", "stars": "Its stars", "stars_p": "Magnitude says how bright a star looks from here: the smaller the number, the brighter the star.",
           "type": "Type", "distance": "Distance", "ly": "about {0} light years", "mag": "Brightness", "mag_v": "magnitude {0}", "name_m": "Name", "map": "Map of the constellation {0}", "all": "All constellations", "crumb": "Path",
           "prev": "Previous", "next": "Next",
           "note": "The drawings on these maps are the game’s, and don’t show exact positions in the sky.",
           "src": "Sources: constellation areas follow the International Astronomical Union (IAU) boundaries; star values come from Wikipedia’s articles, based on Hipparcos and Gaia; the Sun’s dates come from EarthSky. Distances are rounded.",
           "seo_one": "The constellation {0}: how to find it, its stars and legend", "desc_one": "{0} How to find it, when it is best seen, its stars and its legend."},
}


def num(lang, value, digits=2):
    text = f"{value:,.{digits}f}"
    return text.translate(str.maketrans(",.", ".,")) if lang == "tr" else text


def star_xy(s):
    return 90 + s["x"] * 820, 90 + (1 - s["y"]) * 820


def star_r(s):
    return max(8, 24 - s["mag"] * 4)


def label_spots(c, size=34):
    """Where each star's name goes: the side that covers the fewest other names, stars and lines. Brightest stars choose first."""
    stars, taken, spots = c["stars"], [], {}
    points = [star_xy(s) for s in stars]
    segments = [(points[a], points[b]) for a, b in c["lines"]]

    def hits(box):
        x0, y0, x1, y1 = box
        cost = 1000 if x0 < 4 or x1 > 996 or y0 < 4 or y1 > 996 else 0
        cost += sum(100 for a0, b0, a1, b1 in taken if x0 < a1 and a0 < x1 and y0 < b1 and b0 < y1)
        cost += sum(60 for s, (px, py) in zip(stars, points) if x0 - star_r(s) < px < x1 + star_r(s) and y0 - star_r(s) < py < y1 + star_r(s))
        for (ax, ay), (bx, by) in segments:
            cost += 8 * sum(1 for i in range(21) if x0 < ax + (bx - ax) * i / 20 < x1 and y0 < ay + (by - ay) * i / 20 < y1)
        return cost

    for i in sorted(range(len(stars)), key=lambda n: stars[n]["mag"]):
        x, y = points[i]
        r, w = star_r(stars[i]) + 11, len(stars[i]["name"]) * size * .5
        options = [("start", x + r, y + size * .34, (x + r, y - size / 2, x + r + w, y + size / 2)), ("end", x - r, y + size * .34, (x - r - w, y - size / 2, x - r, y + size / 2)),
                   ("middle", x, y - r - 6, (x - w / 2, y - r - size, x + w / 2, y - r)), ("middle", x, y + r + size * .8, (x - w / 2, y + r, x + w / 2, y + r + size))]
        best = min(options, key=lambda o: hits(o[3]))
        taken.append(best[3])
        spots[i] = best[:3]
    return spots


def sky_map(c, lang=None):
    """The constellation as the game draws it. With a language: a real map with names that link to the star cards. Without: a small picture."""
    stars = c["stars"]
    lines = "".join('<line x1="{:.0f}" y1="{:.0f}" x2="{:.0f}" y2="{:.0f}"/>'.format(*star_xy(stars[a]), *star_xy(stars[b])) for a, b in c["lines"])
    if lang is None:
        dots = "".join('<circle class="halo c-{}" cx="{:.0f}" cy="{:.0f}" r="{:.0f}"/><circle class="c-{}" cx="{:.0f}" cy="{:.0f}" r="{:.0f}"/>'.format(s["colour"], *star_xy(s), star_r(s) * 2.6, s["colour"], *star_xy(s), star_r(s) * 1.5) for s in stars)
        return f'<svg class="skymap mini" viewBox="0 0 1000 1000" aria-hidden="true" focusable="false">{lines}{dots}</svg>'
    spots = label_spots(c)
    dots = ""
    for i, s in enumerate(stars):
        x, y = star_xy(s)
        anchor, tx, ty = spots[i]
        dots += (f'<a href="#{s["slug"]}"><circle class="halo c-{s["colour"]}" cx="{x:.0f}" cy="{y:.0f}" r="{star_r(s) * 2.1:.0f}"/><circle class="c-{s["colour"]}" cx="{x:.0f}" cy="{y:.0f}" r="{star_r(s):.0f}"/>'
                 f'<text x="{tx:.0f}" y="{ty:.0f}" text-anchor="{anchor}">{esc(s["name"])}</text></a>')
    title = SKYT[lang]["map"].format(esc(c["name"][lang]))
    return f'<svg class="skymap" viewBox="0 0 1000 1000" role="group" aria-label="{title}">{lines}{dots}</svg>'


def sky_index_body(lang):
    t = SKYT[lang]
    groups = ""
    for region in ("north", "equator", "zodiac"):
        cards = ""
        for c in (x for x in SKY if x["region"] == region):
            cards += (f'<a class="skycard" href="{u("sky:" + c["id"], lang)}">{sky_map(c)}<span class="name">{esc(c["name"][lang])}</span><span class="latin" lang="la">{esc(c["latin"])}</span>'
                      f'<span class="when">{t["best_short"].format(t["months"][c["month"] - 1])}</span></a>')
        groups += f'<h2 id="{region}-h">{t["regions"][region]}</h2><div class="chartgrid">{cards}</div>'
    months = ""
    for m in range(1, 13):
        links = "".join(f'<a href="{u("sky:" + c["id"], lang)}">{esc(c["name"][lang])}</a>' for c in SKY if c["month"] == m)
        months += f'<li data-month="{m}"><h3 data-now="{t["now"]}">{t["months"][m - 1]}</h3>{links}</li>'
    orion = next(c for c in SKY if c["id"] == "orion")
    return f'''<section class="skyhero"><div><span class="label">{t["label"]}</span><h1>{t["title"]}</h1><p class="lede">{t["lede"]}</p></div>{sky_map(orion)}</section>
<section class="chart" aria-label="{t["title"]}">{groups}</section>
<section class="gsec cream" id="takvim" aria-labelledby="cal-h"><h2 id="cal-h">{t["cal_h"]}</h2><p class="intro">{t["cal_p"]}</p><ol class="months">{months}</ol></section>
{try_strip(lang)}
<section class="skysrc"><p>{t["note"]} {t["src"]}</p></section>'''


def sky_page_body(lang, i):
    t, c = SKYT[lang], SKY[i]
    name = esc(c["name"][lang])
    month = t["months"][c["month"] - 1]
    # The brightest star's number is the one on its own card, so a page never shows two values for one star.
    spec = "".join(f"<span>{x}</span>" for x in (t["best"].format(month), t["rank"].format(c["rank"]), t["brightest"].format(esc(c["brightest"]), num(lang, next(s for s in c["stars"] if s["name"] == c["brightest"])["mag"])), t["count"].format(len(c["stars"]))))
    texts = f'<article><h2>{t["find"]}</h2><p>{esc(c["find"][lang])}</p></article><article><h2>{t["legend"]}</h2><p>{esc(c["legend"][lang])}</p></article>'
    if c["sign"]:
        texts += f'<article><h2>{t["sign"]}</h2><p>{esc(c["sign"][lang])}. {esc(c["sun"][lang])}</p></article>'
    cards = ""
    for s in c["stars"]:
        kind = GAMEDATA["starTypes"]["colour"][s["colour"]][lang] + " " + GAMEDATA["starTypes"]["size"][s["size"]][lang]
        cards += (f'<article class="starcard" id="{s["slug"]}"><span class="orb c-{s["colour"]}" aria-hidden="true"></span><h3>{esc(s["name"])}</h3><p class="bayer">{esc(s["greek"][lang])}{s["sup"]} {esc(s["genitive"])}</p>'
                  f'<dl><dt>{t["type"]}</dt><dd>{kind}</dd><dt>{t["distance"]}</dt><dd>{t["ly"].format(num(lang, s["ly"], 0))}</dd><dt>{t["mag"]}</dt><dd>{t["mag_v"].format(num(lang, s["mag"]))}</dd><dt>{t["name_m"]}</dt><dd>{esc(s["meaning"][lang])}</dd></dl>'
                  f'<p>{esc(s["note"][lang])}</p></article>')
    before, after = SKY[i - 1], SKY[(i + 1) % len(SKY)]
    latin = f'<p class="latin" lang="la">{esc(c["latin"])}</p>' if c["latin"] != c["name"][lang] else ""
    return f'''<nav class="crumbs" aria-label="{t["crumb"]}"><a href="{u("sky", lang)}">{t["title"]}</a><span aria-hidden="true">›</span><span aria-current="page">{name}</span></nav>
<section class="skyhero one"><div><span class="label">{t["regions"][c["region"]]}</span><h1>{name}</h1>{latin}<p class="lede">{esc(c["fact"][lang])}</p><div class="skyspec">{spec}</div></div>
<div class="mapwrap">{sky_map(c, lang)}<p class="mapnote">{t["note"]}</p></div></section>
<section class="skytext">{texts}</section>
<section class="gsec cream" id="yildizlari" aria-labelledby="sl-h"><h2 id="sl-h">{t["stars"]}</h2><p class="intro">{t["stars_p"]}</p><div class="starcards">{cards}</div></section>
{try_strip(lang)}
<nav class="skynav" aria-label="{t["all"]}"><a href="{u("sky:" + before["id"], lang)}"><small>{t["prev"]}</small>{esc(before["name"][lang])}</a><a href="{u("sky", lang)}"><small>{t["title"]}</small>{t["all"]}</a><a href="{u("sky:" + after["id"], lang)}"><small>{t["next"]}</small>{esc(after["name"][lang])}</a></nav>
<section class="skysrc"><p>{t["src"]}</p></section>'''


def sky_ld(lang, title, desc, key):
    return {"@context": "https://schema.org", "@type": "Article", "headline": title, "description": desc, "inLanguage": lang, "url": SITE + u(key, lang), "image": f"{SITE}/img/og-starjars-{lang}.jpg",
            "author": {"@type": "Organization", "name": "Symbol Interactive", "url": SITE + "/"}, "publisher": {"@type": "Organization", "name": "Symbol Interactive", "logo": {"@type": "ImageObject", "url": SITE + "/img/apple-touch-icon.png"}}}


# ---- the making of. Told without dates. Only what the game's changelog and design notes show to be true.

MAKING = {
    "tr": {"title": "Yapım hikâyesi", "seo": "Star Jars’ın yapım hikâyesi", "desc": "Star Jars Sort Deluxe nasıl yapıldı: kurallardan kodla çizilen görsellere, gerçek takımyıldızlarından 13 dile.", "label": "Star Jars Sort Deluxe",
           "lede": "Star Jars tek bir soruyla başladı: renkli yıldızları sıralarken gerçek bir gökyüzünü yakmak nasıl olurdu? Kutunun içine neyin nasıl girdiğini burada anlatıyoruz.",
           "steps": [("Önce kurallar", "İlk sürümde tek bir çizim yoktu. Hamle kuralları, geri alma ve seviyeleri çözmeyi deneyen bir çözücü vardı. Çözücüden geçmeyen seviye oyuna girmez; bu kural bugün de geçerli.", "art:pour", ""),
                     ("Çizimler koddan çıktı", "Yıldızları, kavanozları, mühürleri kodla çiziyoruz. Bir ayrıntıyı değiştirmek için birkaç satırı düzeltip bütün çizimleri yeniden üretmek yetiyor. Bu yüzden oyunda hazır görsel paketi yok.", "art:vessel", ""),
                     ("Her rengin kendi şekli", "Bu oyunun özü renkleri ayırmak, ama herkes renkleri aynı görmüyor. O yüzden her rengin bir şekli de var: yıldız, küre, kalp, damla, elmas, hilal, üçgen, gezegen, kristal.", "strip:shapes", ""),
                     ("Bulmaca gökyüzüne bağlandı", "Baştan beri aklımızdaki fark buydu: sıraladığın yıldızlar gerçek olacaktı. Ana ekran bir haritaya dönüştü, her seviye gerçek bir takımyıldızının bir yıldızını yakar oldu. Kartlardaki uzaklık ve parlaklık değerlerini kaynaklarıyla karşılaştırdık.", "shot:card", "sky"),
                     ("Her bölüme yeni bir fikir", "Aynı bulmacayı yüzlerce kez çözdürmek istemedik. Buzlu kavanoz, etiket, renk kilidi, saatli yıldız, ters kavanoz: yol boyunca yeni kurallar geldi. Bölümler o takımyıldızına özel bir kavanozla bitiyor, uzay bölümleri de kendi kuralını getiriyor.", "shot:boss", "guide"),
                     ("13 dil", "Oyun Türkçe başladı, sonra İngilizce geldi, ardından Arapça dahil 13 dile çıktı. Çevrilen yalnızca düğmeler değil, yıldız kartları da her dilde.", "langs", ""),
                     ("Şimdi", "Oyun test sürümlerinde, mağazalara hazırlanıyor. Bu sayfayı son güncellediğimizde {version} sürümündeydi. Yayından sonra da yeni bölümler eklemeyi sürdüreceğiz.", "zar", "news")],
           "more": {"sky": "Gökyüzü rehberine git", "guide": "Kavanoz ve kural rehberine git", "news": "Yeniliklere bak"}, "alts": {"card": "Oyundaki bir yıldız kartı", "boss": "Bir takımyıldızına özel bölüm kavanozu"}},
    "en": {"title": "The making of", "seo": "The making of Star Jars", "desc": "How Star Jars Sort Deluxe was made: from the rules to art drawn in code, from real constellations to 13 languages.", "label": "Star Jars Sort Deluxe",
           "lede": "Star Jars began with one question: what if sorting colourful stars lit up a real sky? Here is what went into the box, and how.",
           "steps": [("Rules first", "The first version had no drawings at all. It had the rules of a move, undo, and a solver that tries to solve the levels. A level the solver can’t get through doesn’t go in the game, and that still holds today.", "art:pour", ""),
                     ("Art out of code", "We draw the stars, jars and seals in code. To change a detail we fix a few lines and make every drawing again. That’s why there are no ready-made art packs in the game.", "art:vessel", ""),
                     ("A shape for every colour", "The heart of this game is telling colours apart, but not everyone sees them the same. So every colour has a shape too: star, orb, heart, drop, diamond, crescent, triangle, planet, crystal.", "strip:shapes", ""),
                     ("The puzzle met the sky", "This was the difference we wanted from the start: the stars you sort would be real. The home screen became a map, and every level came to light a star of a real constellation. We checked the distances and brightness on the cards against their sources.", "shot:card", "sky"),
                     ("A new idea in every chapter", "We didn’t want you solving the same puzzle hundreds of times. Icy jars, labels, colour locks, clock stars, upside-down jars: new rules arrived along the way. Chapters end with a jar drawn for their constellation, and space chapters bring rules of their own.", "shot:boss", "guide"),
                     ("13 languages", "The game began in Turkish, then came English, then 13 languages including Arabic. Not just the buttons: the star cards are in every language too.", "langs", ""),
                     ("Now", "The game is in test versions, getting ready for the stores. When we last updated this page it was at version {version}. We’ll keep adding new chapters after release.", "zar", "news")],
           "more": {"sky": "Go to the sky guide", "guide": "Go to the jar and rule guide", "news": "See what’s new"}, "alts": {"card": "A star card in the game", "boss": "A chapter jar drawn for one constellation"}},
}


def making_body(lang):
    m = MAKING[lang]
    rows = ""
    for i, (title, text, media_key, more) in enumerate(m["steps"]):
        kind, _, name = media_key.partition(":")
        if kind == "art":
            pic = f'<div class="smed panel"><img src="/img/guide/{name}.webp" width="560" height="560" alt="" loading="lazy"></div>'
        elif kind == "strip":
            pic = f'<div class="smed panel strip"><img src="/img/guide/{name}.webp" width="1944" height="216" alt="" loading="lazy"></div>'
        elif kind == "shot":
            pic = f'<div class="smed phone"><img src="/img/sj/{lang}-{name}.jpg" width="560" height="1213" alt="{m["alts"][name]}" loading="lazy"></div>'
        elif kind == "langs":
            names = "".join(f'<li lang="{code}"{" dir=" + chr(34) + "rtl" + chr(34) if code == "ar" else ""}>{n}</li>' for code, n in LANGS)
            pic = f'<div class="smed panel"><ul class="langs big">{names}</ul></div>'
        else:
            pic = f'<div class="smed zarbox">{zar()}</div>'
        link = f'<p class="more-link"><a href="{u(more, lang)}">{m["more"][more]}</a></p>' if more else ""
        version = GAMEDATA["gameVersion"].removesuffix(".0")
        rows += f'<li><div class="stx"><b class="let" aria-hidden="true">{i + 1}</b><h2>{title}</h2><p>{text.format(version=version)}</p>{link}</div>{pic}</li>'
    return f'{pagehead(m["label"], m["title"], m["lede"], "/img/guide/seal.webp")}<ol class="story">{rows}</ol>{try_strip(lang)}'


LEARN = {
    "tr": ("Oyunu yakından tanı", [("guide", "Kavanoz ve kural rehberi", "Her kavanoz, her yıldız, her kural.", "ice"), ("sky", "Gökyüzü rehberi", f"{GAME['constellations']} takımyıldızı ve {GAME['stars']} yıldız: nasıl bulunur, ne anlatır.", "saturn"),
                                   ("news", "Yenilikler", "Oyuna son eklenenler.", "comet"), ("makingof", "Yapım hikâyesi", "Kutuya ne girdi, nasıl girdi.", "pour")]),
    "en": ("Get to know the game", [("guide", "Jar and rule guide", "Every jar, every star, every rule.", "ice"), ("sky", "Sky guide", f"{GAME['constellations']} constellations and {GAME['stars']} stars: how to find them, what they tell.", "saturn"),
                                    ("news", "What’s new", "The latest additions to the game.", "comet"), ("makingof", "The making of", "What went into the box, and how.", "pour")]),
}


def learn(lang):
    title, items = LEARN[lang]
    cards = "".join(f'<a class="learncard" href="{u(k, lang)}"><img src="/img/guide/{art}.webp" width="560" height="560" alt="" loading="lazy"><span><b>{h}</b>{p}</span></a>' for k, h, p, art in items)
    return f'<section class="learn" aria-labelledby="learn-h"><h2 id="learn-h">{title}</h2><div class="learngrid">{cards}</div></section>'


# ---------------------------------------------------------------- write everything

L = {"tr": {"privacy": "Gizlilik politikası", "terms": "Kullanım koşulları", "delete": "Hesap silme", "updated": "Son güncelleme",
            "applies": "Star Jars Sort Deluxe 1.0.0 ve sonraki sürümler için geçerlidir.", "game": "Oyun: Star Jars Sort Deluxe (Yıldız Kavanozu). Geliştirici: Symbol Interactive."},
     "en": {"privacy": "Privacy policy", "terms": "Terms of use", "delete": "Deleting your account", "updated": "Last updated",
            "applies": "Applies to Star Jars Sort Deluxe 1.0.0 and later.", "game": "Game: Star Jars Sort Deluxe. Developer: Symbol Interactive."}}

TERMS_INTRO = {
    "tr": "<p>Bu koşullar, Symbol Interactive'in oyunlarını (şu an Star Jars Sort Deluxe) oynarken seninle aramızdaki kuralları anlatır. Oyunu indirerek ya da oynayarak bu koşulları kabul etmiş olursun. Kısa ve anlaşılır tutmaya çalıştık; bir sorun olursa önce bize yaz.</p>",
    "en": "<p>These terms set out the rules between you and us when you play Symbol Interactive's games (currently Star Jars Sort Deluxe). By downloading or playing a game you accept them. We've tried to keep them short and clear; if there's a problem, write to us first.</p>",
}

for lang in ("tr", "en"):
    l = L[lang]
    tag = " · Symbol Interactive"
    home_page(lang)
    page(lang, "games", {"tr": "Oyunlar", "en": "Games"}[lang] + tag, {"tr": "Symbol Interactive’in oyunları: Star Jars Sort Deluxe ve geliştirilenler.",
                                                                      "en": "Games by Symbol Interactive: Star Jars Sort Deluxe and more in development."}[lang], games_body(lang), plain=True, script=True)
    page(lang, "about", {"tr": "Hakkımızda", "en": "About"}[lang] + tag, {"tr": "Symbol Interactive’in vizyonu, nasıl çalıştığı ve kim olduğu.",
                                                                        "en": "Symbol Interactive's vision, how we work, and who we are."}[lang], about_body(lang), plain=True, script=True)
    page(lang, "press", PRESS[lang]["h1"] + tag, {"tr": "Symbol Interactive basın kiti: logolar, ekran görüntüleri, tanıtım videosu ve oyun bilgileri.",
                                                  "en": "Symbol Interactive press kit: logos, screenshots, the trailer and game facts."}[lang], press_body(lang))
    page(lang, "support", {"tr": "Destek", "en": "Support"}[lang] + tag, {"tr": "Symbol Interactive oyunları için destek.", "en": "Support for Symbol Interactive games."}[lang],
         f'<div class="doc single"><article class="prose">{SUPPORT[lang]}</article></div>')
    page(lang, "privacy", l["privacy"] + tag, {"tr": "Symbol Interactive oyunlarının gizlilik politikası (KVKK aydınlatma metni ve GDPR bilgilendirmesi).",
                                               "en": "Privacy policy of Symbol Interactive games (KVKK notice and GDPR information)."}[lang],
         doc(lang, l["privacy"], [f'{l["updated"]}: {UPDATED[lang]}', l["applies"]], "", PRIVACY[lang], summary=PRIVACY_SUMMARY[lang]))
    page(lang, "terms", l["terms"] + tag, {"tr": "Symbol Interactive oyunlarının kullanım koşulları: oyun içi öğeler, satın almalar, iadeler.",
                                           "en": "Terms of use of Symbol Interactive games: virtual items, purchases, refunds."}[lang],
         doc(lang, l["terms"], [f'{l["updated"]}: {UPDATED[lang]}'], TERMS_INTRO[lang], TERMS[lang]))
    page(lang, "delete", l["delete"] + tag, {"tr": "Star Jars Sort Deluxe hesabını ve bulut kaydını silme: adımlar, silinen ve kalan veriler, süreler.",
                                             "en": "Delete your Star Jars Sort Deluxe account and cloud save: steps, what is deleted and kept, and how long it takes."}[lang],
         doc(lang, {"tr": "Hesap silme", "en": "Deleting your account"}[lang], [l["game"], f'{l["updated"]}: {UPDATED[lang]}'], DELETE_INTRO[lang], DELETE[lang]))
    m = MR_L[lang]
    page(lang, "mr-privacy", m["privacy"] + tag, m["privacy_desc"],
         doc(lang, m["privacy"], [f'{l["updated"]}: {MR_UPDATED[lang]}', m["applies"]], "", MR_PRIVACY[lang], summary=MR_PRIVACY_SUMMARY[lang]))
    page(lang, "mr-terms", m["terms"] + tag, m["terms_desc"],
         doc(lang, m["terms"], [f'{l["updated"]}: {MR_UPDATED[lang]}', m["applies"]], MR_TERMS_INTRO[lang], MR_TERMS[lang]))
    sh = SH_L[lang]
    page(lang, "sh-privacy", sh["privacy"] + tag, sh["privacy_desc"],
         doc(lang, sh["privacy"], [f'{l["updated"]}: {SH_UPDATED[lang]}', sh["applies"]], "", SH_PRIVACY[lang], summary=SH_PRIVACY_SUMMARY[lang]))
    page(lang, "sh-support", SH_SUPPORT_T[lang][0] + tag, SH_SUPPORT_T[lang][1], f'<div class="doc single"><article class="prose">{SH_SUPPORT[lang]}</article></div>')
    starjars_page(lang)
    page(lang, "news", NEWS[lang]["title"] + " · Star Jars", NEWS[lang]["desc"], news_body(lang), plain=True, og=f"/img/og-starjars-{lang}.jpg")
    page(lang, "guide", GUIDE[lang]["seo"], GUIDE[lang]["desc"], guide_body(lang), plain=True, og=f"/img/og-starjars-{lang}.jpg")
    page(lang, "makingof", MAKING[lang]["seo"] + tag, MAKING[lang]["desc"], making_body(lang), plain=True, script=True, og=f"/img/og-starjars-{lang}.jpg")
    page(lang, "sky", SKYT[lang]["seo"], SKYT[lang]["desc"], sky_index_body(lang), plain=True, script=True, og=f"/img/og-starjars-{lang}.jpg", ld=sky_ld(lang, SKYT[lang]["seo"], SKYT[lang]["desc"], "sky"))
    for i, one in enumerate(SKY):
        one_key = f"sky:{one['id']}"
        one_title = SKYT[lang]["seo_one"].format(esc(one["name"][lang]))
        one_desc = SKYT[lang]["desc_one"].format(esc(one["fact"][lang]))
        page(lang, one_key, one_title, one_desc, sky_page_body(lang, i), plain=True, og=f"/img/og-starjars-{lang}.jpg", ld=sky_ld(lang, one_title, one_desc, one_key))
write("demo/stores.js", "window.SJ_STORES=" + json.dumps(STORES) + ";\n")

# The App Store's support URL (the user, 2026-11-03): /support, English first and Turkish below, on one page.
page("en", "support", "Support · Symbol Interactive", "Support for Symbol Interactive games, in English and Turkish.",
     f'<div class="doc single"><article class="prose">{SUPPORT["en"]}<div class="lang-block" lang="tr">'
     + SUPPORT["tr"].replace("<h1>Destek</h1>", '<h2 style="font-size:clamp(1.8rem,4vw,2.4rem)">Destek (Türkçe)</h2>', 1) + "</div></article></div>",
     own_path="/support.html", other_href=u("support", "tr"))
# Plan 6h: where a shared star code lands. One page for every language: English unless the browser says Turkish.
FRIEND_LINK = {
    "tr": ("Yıldız Kodu", "Bir arkadaşın seni Star Jars'ta arkadaş olmaya çağırıyor.", "Kopyala", "Kopyalandı", "Oyunda Arkadaşlar → Arkadaş ekle'ye dokun, kodu yapıştır.", "Bu bağlantıda geçerli bir kod yok. Arkadaşından kodunu yeniden iste.", "Yakında App Store ve Google Play'de."),
    "en": ("Star code", "A friend is inviting you to be friends in Star Jars.", "Copy", "Copied", "In the game, tap Friends → Add friend and paste the code.", "This link has no valid code. Ask your friend to send it again.", "Coming soon to the App Store and Google Play."),
}
page("tr", None, "Yıldız Kodu · Star Jars", "Star Jars'ta arkadaş olmak için Yıldız Kodu. A star code to be friends in Star Jars.", f'''<div class="doc single"><article class="prose" id="friend" style="text-align:center">
<h1 id="f-title">{FRIEND_LINK["tr"][0]}</h1>
<p id="f-line">{FRIEND_LINK["tr"][1]}</p>
<p id="f-code" style="font-size:clamp(2rem,9vw,3.2rem);font-weight:700;letter-spacing:.04em;margin:.6em 0;overflow-wrap:anywhere"></p>
<p><button id="f-copy" type="button" style="font:inherit;padding:.7em 1.6em;border-radius:999px;border:0;background:var(--ink);color:var(--paper);cursor:pointer">{FRIEND_LINK["tr"][2]}</button></p>
<p id="f-how">{FRIEND_LINK["tr"][4]}</p>
<p id="f-stores">{FRIEND_LINK["tr"][6]}</p>
</article></div>
<script src="/demo/stores.js"></script>
<script>
(function () {{
  var words = {json.dumps(FRIEND_LINK, ensure_ascii=False)};
  var lang = (navigator.language || "en").toLowerCase().indexOf("tr") === 0 ? "tr" : "en";
  var t = words[lang];
  document.documentElement.lang = lang;
  var by = function (id) {{ return document.getElementById(id); }};
  by("f-title").textContent = t[0];
  by("f-line").textContent = t[1];
  by("f-how").textContent = t[4];
  var code = (new URLSearchParams(location.search).get("k") || "").toUpperCase();
  var copy = by("f-copy");
  if (/^[A-Z]{{2,8}}-[0-9]{{6}}$/.test(code)) {{
    by("f-code").textContent = code;
    copy.textContent = t[2];
    copy.addEventListener("click", function () {{
      navigator.clipboard.writeText(code).then(function () {{ copy.textContent = t[3]; }});
    }});
  }} else {{
    by("f-line").textContent = t[5];
    by("f-how").hidden = true;
    copy.hidden = true;
  }}
  var stores = by("f-stores");
  var s = window.SJ_STORES || {{}};
  if (s.live) {{
    stores.textContent = "";
    [["App Store", s.ios], ["Google Play", s.android]].forEach(function (store, i) {{
      var a = document.createElement("a");
      a.href = store[1];
      a.textContent = store[0];
      if (i) stores.appendChild(document.createTextNode(" · "));
      stores.appendChild(a);
    }});
  }} else {{
    stores.textContent = t[6];
  }}
}})();
</script>''', own_path="/arkadas.html", other_href="/en/")
page("tr", None, "Sayfa yok · Symbol Interactive", "Sayfa bulunamadı. This page doesn't exist.", NOT_FOUND, own_path="/404.html", other_href="/en/")

# Files made from Zar and the jar.
(ROOT / "img" / "logo-ink.svg").write_text(logo_file("#111")[0], encoding="utf-8")
(ROOT / "img" / "logo-yellow.svg").write_text(logo_file("#F4B90B")[0], encoding="utf-8")
(ROOT / "img" / "logo-white.svg").write_text(logo_file("#fff")[0], encoding="utf-8")
(ROOT / "favicon.svg").write_text(
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1000"><rect width="1000" height="1000" rx="220" fill="#F4B90B"/>'
    f'<g transform="translate(58 26) scale(.9)">{zar_mask("z")}<rect x="120" y="70" width="790" height="900" fill="#111" mask="url(#z)"/></g></svg>\n', encoding="utf-8")
(ROOT / "img" / "starjars-icon.svg").write_text(jar_icon(), encoding="utf-8")

# Search engines: every page and its twin.
urls = ""
for key, paths in PAGES.items():
    if key in NOINDEX:
        continue
    for lang in paths:
        alts = "".join(f'<xhtml:link rel="alternate" hreflang="{a}" href="{SITE}{u(key, a)}"/>' for a in paths)
        urls += f"<url><loc>{SITE}{u(key, lang)}</loc>{alts}</url>\n"
write("sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n{urls}</urlset>\n')
write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")

# Guards: no review notes, every page has its twin, and the two hand-kept files are untouched by this script.
pages = [*ROOT.glob("*.html"), *ROOT.glob("en/*.html"), *ROOT.glob("gokyuzu/*.html"), *ROOT.glob("en/sky/*.html"),
         *ROOT.glob("monarch-rush/*/index.html"), *ROOT.glob("en/monarch-rush/*/index.html"),
         *ROOT.glob("snake-hunters/*/index.html"), *ROOT.glob("en/snake-hunters/*/index.html")]
assert not any("REVIEW" in p.read_text(encoding="utf-8") for p in pages), "a REVIEW note is left in a page"
for key, paths in PAGES.items():
    for lang, path in paths.items():
        assert (ROOT / path).exists(), path
print(f"built {len(pages)} pages")

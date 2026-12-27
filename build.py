#!/usr/bin/env python3
"""Builds the static Rigo site (English pages as name.html, Turkish as name-tr.html, all in one folder).
Edit the text below, then run:  python3 build.py
No dependencies. All files are flat (no subfolders) so they can be uploaded to GitHub in one go."""
import html, os, re

ROOT = os.path.dirname(os.path.abspath(__file__))
DEV = "Halil Altıkanat"
MAIL = {"support": "support@rigosmart.com", "info": "info@rigosmart.com", "business": "business@rigosmart.com",
        "marketing": "marketing@rigosmart.com"}
ml = lambda k: f'<a href="mailto:{MAIL[k]}">{MAIL[k]}</a>'
YEAR = "2026"
VERSION = "0.9.9"
SHOTS = "0.9.8"   # version the 8K pictures were taken with
REPO = "https://github.com/rigosmart/www.rigosmart.com"
REL = REPO + "/releases/latest"
DL = REL + "/download/"
PDFS = [("English", "Rigo.Smart.Sound.Engineer.-.Manual.-.English.pdf"), ("Türkçe", "Rigo.Smart.Sound.Engineer.-.Manual.-.Turkce.pdf"),
        ("Español", "Rigo.Smart.Sound.Engineer.-.Manual.-.Espanol.pdf"), ("中文", "Rigo.Smart.Sound.Engineer.-.Manual.-.Chinese.pdf")]
pdf_links = lambda: " · ".join(f'<a href="{DL}{f}">{n}</a>' for n, f in PDFS)
PLAY_TEST = "https://play.google.com/apps/internaltest/4700717307950098555"
CHANNEL = "https://www.youtube.com/@RIGOSMART"
LINKEDIN = "https://www.linkedin.com/company/rigosmart/"
SITE = "https://www.rigosmart.com"   # canonical address (https + www); used for canonical, hreflang, sitemap
UPDATED = "2026-12-27"               # lastmod date written into sitemap.xml

# One description per page (Google shows it under the title in search results).
DESC = {
 "index":    {"en": "Rigo Smart Console controls digital mixing consoles from Mac, Windows, iPhone, iPad and Android: delay tower alignment, feedback suppression, automix, line check and Smart StageMix.",
              "tr": "Rigo Smart Console, dijital mikser konsollarını Mac, Windows, iPhone, iPad ve Android'den yönetir: delay kulesi hizalama, feedback kesme, otomiks, line check ve Smart StageMix."},
 "features": {"en": "Rigo features for live sound: delay tower alignment, automatic feedback notches, gate, compressor and EQ per channel, automix, line check, system health and remote control from a phone.",
              "tr": "Canlı ses için Rigo özellikleri: delay kulesi hizalama, otomatik feedback notch, kanal başına gate, kompresör ve EQ, otomiks, line check, sistem sağlığı ve telefondan uzaktan kontrol."},
 "consoles": {"en": "More than 150 mixer models in Rigo: Behringer, Midas, Yamaha, Allen & Heath, DiGiCo, Soundcraft Ui, PreSonus, Mackie, MOTU, RME, RCF, Roland, Lawo, HM Audio and Waves LV1.",
              "tr": "Rigo'da 150'den fazla mikser modeli: Behringer, Midas, Yamaha, Allen & Heath, DiGiCo, Soundcraft Ui, PreSonus, Mackie, MOTU, RME, RCF, Roland, Lawo, HM Audio ve Waves LV1."},
 "download": {"en": "Download Rigo Smart Console for macOS and Windows (installer or portable), get the Android app on Google Play, and Rigo for iPhone, iPad and Mac from the App Store. PDF manuals included.",
              "tr": "Rigo Smart Console'u macOS ve Windows (kurulum ya da taşınabilir) için indirin, Android uygulamasını Google Play'den, iPhone, iPad ve Mac sürümünü App Store'dan alın. PDF kılavuzlar dahil."},
 "videos":   {"en": "Rigo Smart Console overview videos in English, Turkish and Chinese: smart mixer control, delay alignment and automix for live sound.",
              "tr": "İngilizce, Türkçe ve Çince Rigo Smart Console tanıtım videoları: canlı ses için akıllı mikser kontrolü, delay hizalama ve otomiks."},
 "manual":   {"en": "Rigo user manual: connect a digital console, align delay towers, suppress feedback, run automix and line check, and control the mix from a phone or tablet.",
              "tr": "Rigo kullanım kılavuzu: dijital konsolu bağlama, delay kulelerini hizalama, feedback kesme, otomiks ve line check, telefon ya da tabletten miks kontrolü."},
 "support":  {"en": "Rigo Smart Console support: answers to common questions about consoles, networks and demo mode, and how to reach us about a console or a feature.",
              "tr": "Rigo Smart Console destek: konsollar, ağ ve demo modu hakkında sık sorulan sorular, bir konsol ya da özellik için bize nasıl ulaşılır."},
 "privacy":  {"en": "Rigo Smart Console privacy policy: no user accounts, no analytics tools, what stays on your device and how Google AdMob ads work in the free Android version.",
              "tr": "Rigo Smart Console gizlilik politikası: kullanıcı hesabı ve analiz aracı yok; cihazınızda kalan veriler ve ücretsiz Android sürümündeki Google AdMob reklamları."},
 "terms":    {"en": "Terms of use for Rigo Smart Console, the live sound console control software for Mac, Windows and Android.",
              "tr": "Mac, Windows ve Android için canlı ses konsol kontrol yazılımı Rigo Smart Console'un kullanım şartları."},
}

def page_url(L, key):
    """Absolute canonical URL of a page. The English home page is the site root."""
    if key == "index" and L == "en":
        return SITE + "/"
    return f"{SITE}/{key}.html" if L == "en" else f"{SITE}/{key}-tr.html"

def seo_head(L, key, title):
    """Canonical, hreflang, Open Graph and structured data shared by every page (terms pages too)."""
    d = html.escape(DESC.get(key, DESC["index"])[L])
    t = html.escape(title)
    en_u, tr_u = page_url("en", key), page_url("tr", key)
    out = [f'<meta name="description" content="{d}">',
           '<meta name="robots" content="index,follow">',
           f'<link rel="canonical" href="{page_url(L, key)}">',
           f'<link rel="alternate" hreflang="en" href="{en_u}">',
           f'<link rel="alternate" hreflang="tr" href="{tr_u}">',
           f'<link rel="alternate" hreflang="x-default" href="{en_u}">',
           '<meta property="og:type" content="website">',
           '<meta property="og:site_name" content="Rigo Smart Console">',
           f'<meta property="og:title" content="{t}">',
           f'<meta property="og:description" content="{d}">',
           f'<meta property="og:url" content="{page_url(L, key)}">',
           f'<meta property="og:image" content="{SITE}/og-rigo.jpg">',
           f'<meta property="og:locale" content="{"en_US" if L == "en" else "tr_TR"}">',
           '<meta name="twitter:card" content="summary_large_image">']
    if key == "index":
        import json
        ld = {"@context": "https://schema.org", "@type": "SoftwareApplication",
              "name": "Rigo Smart Console", "url": page_url(L, key),
              "applicationCategory": "MultimediaApplication",
              "operatingSystem": "macOS, Windows, Android",
              "description": DESC["index"][L], "image": f"{SITE}/og-rigo.jpg",
              "inLanguage": L, "softwareVersion": VERSION,
              "author": {"@type": "Person", "name": DEV, "jobTitle": "Developer"},
              "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}}
        out.append('<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>')
    return "\n".join(out)

NAV = [("index", {"en": "Overview", "tr": "Genel bakış"}),
       ("features", {"en": "Features", "tr": "Özellikler"}),
       ("consoles", {"en": "Consoles", "tr": "Konsollar"}),
       ("videos", {"en": "Videos", "tr": "Videolar"}),
       ("manual", {"en": "Manual", "tr": "Kılavuz"}),
       ("support", {"en": "Support", "tr": "Destek"})]

# Animated logo mark: the ring draws in, the waveform traces, then the waveform breathes slowly.
def mark(cls="logo"):
    return (f'<svg class="{cls}" viewBox="0 0 100 100" aria-hidden="true">'
            '<circle class="lg-disc" cx="50" cy="50" r="47"/>'
            '<circle class="lg-ring" cx="50" cy="50" r="38" pathLength="100"/>'
            '<g class="lg-wave"><path pathLength="100" d="M22 52 C27 52 28 47 31 49 C33 51 34 58 36 55 C38 51 38 40 41 44 '
            'C43 48 43 66 46 60 C48 54 47 18 50 30 C53 44 52 78 55 66 C57 58 57 42 60 46 C62 50 62 60 64 56 '
            'C66 52 67 47 70 50 C72 52 74 52 78 52"/></g></svg>')

WORD = '<span class="word">r<span class="i">ı</span>go</span>'
def brand(L):
    return f'<a class="brand" href="{fn(L, "index")}" aria-label="Rigo">{mark()}<span class="bt">{WORD}<small>Smart Console</small></span></a>'

# (YouTube id, language, title as published on the channel)
VIDEOS = [
    ("7unQU3vfgyI", "en", "Rigo Smart Console – Live Sound Software: Mixer Control, Delay Alignment & Feedback Killer"),
]
LANGNAME = {"en": {"en": "English", "tr": "Turkish", "zh": "Chinese"},
            "tr": {"en": "İngilizce", "tr": "Türkçe", "zh": "Çince"}}

def video(vid, title, lang=None):
    t = html.escape(title)
    tag = f'<span class="vlang">{lang}</span>' if lang else ""
    return (f'<figure class="video"><div class="vframe"><iframe src="https://www.youtube-nocookie.com/embed/{vid}?rel=0" '
            f'title="{t}" loading="lazy" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture; fullscreen" '
            f'referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe></div>'
            f'<figcaption>{tag}{t}</figcaption></figure>')

def png_size(path):
    """Width and height of a PNG or JPEG file."""
    with open(path, "rb") as f:
        d = f.read(65536 if not path.endswith(".png") else 32)
    if d[:8] == b"\x89PNG\r\n\x1a\n":
        return int.from_bytes(d[16:20], "big"), int.from_bytes(d[20:24], "big")
    with open(path, "rb") as f:
        d = f.read()
    i = 2
    while i < len(d):
        if d[i] != 0xFF:
            i += 1
            continue
        m = d[i + 1]
        if m in (0xC0, 0xC1, 0xC2):
            return int.from_bytes(d[i + 7:i + 9], "big"), int.from_bytes(d[i + 5:i + 7], "big")
        i += 2 + int.from_bytes(d[i + 2:i + 4], "big")
    return 1600, 1000

# Screenshots sit next to the pages (flat, like every other file): ui-NAME-8k.png (desktop, 7680 x 4800) or NAME-3x.png (phone, native 3x), plus NAME-<width>.webp copies for the page.
IMGDIR = ROOT
def original(name):
    for suf in ("-8k.png", "-3x.png", "-4x.png", "-2x.png"):
        if os.path.exists(os.path.join(IMGDIR, "ui-" + name + suf)):
            return "ui-" + name + suf
    raise FileNotFoundError(name)

def webps(name):
    out = []
    for f in os.listdir(IMGDIR):
        m = re.fullmatch(re.escape("ui-" + name) + r"-(\d+)\.webp", f)
        if m:
            out.append(int(m.group(1)))
    return sorted(out)

def pic(name, alt, title, sizes="(max-width:1020px) 100vw, 62vw", lazy=True):
    """A screenshot that opens in the viewer; one more click there shows the full-size original."""
    o = original(name)
    w, h = png_size(os.path.join(ROOT, o))
    ws = webps(name)
    mid = f"ui-{name}-{ws[-1]}.webp" if ws else o
    small = f"ui-{name}-{ws[len(ws) // 2]}.webp" if ws else o
    srcset = ", ".join(f"ui-{name}-{x}.webp {x}w" for x in ws)
    ld = ' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"'
    t = html.escape(title)
    res = f"{w} × {h} px"
    return (f'<a class="shotbox" href="{o}" data-full="{o}" data-mid="{mid}" data-title="{t}" data-res="{res}">'
            f'<img src="{small}" srcset="{srcset}" sizes="{sizes}" alt="{html.escape(alt)}" width="{w}" height="{h}"{ld}></a>')

def shot(name, alt, title, lazy=True, sizes="(max-width:1020px) 100vw, 62vw"):
    """A desktop screenshot inside an app window frame."""
    w, h = png_size(os.path.join(ROOT, original(name)))
    tag = "8K" if w >= 7680 else f"{w}px"
    return (f'<figure class="win"><div class="wbar"><i></i><i></i><i></i><span>Rigo Smart Console</span></div>'
            f'<div style="position:relative">{pic(name, alt, title, sizes, lazy)}<span class="k8">{tag} · {w} × {h}</span></div></figure>')

def phone(name, alt, cap):
    return (f'<figure class="phone rv"><div class="pframe">{pic(name, alt, cap, "(max-width:640px) 44vw, 230px")}</div>'
            f'<figcaption>{cap}</figcaption></figure>')

CONSOLES = [
    # (console, connection, Rigo functions EN, TR)
    ("Behringer X32 family, Midas M32 family", "Ethernet · OSC", "Mixer, EQ and dynamics, sends, effects, delay, scenes, meters", "Mikser, EQ ve dinamik, send'ler, efektler, delay, sahneler, metreler"),
    ("Behringer WING, WING Compact, WING Rack", "Ethernet · OSC", "Mixer, EQ and dynamics, sends, effects, delay, meters", "Mikser, EQ ve dinamik, send'ler, efektler, delay, metreler"),
    ("Behringer X Air, Midas MR", "Ethernet / Wi-Fi · OSC", "Mixer, EQ and dynamics, sends, effects, meters", "Mikser, EQ ve dinamik, send'ler, efektler, metreler"),
    ("Yamaha CL, QL, TF, DM3, DM5 *, DM7, Rivage PM", "Ethernet", "Mixer, sends, scenes, meters; Rigo asks the desk which other functions it offers", "Mikser, send'ler, sahneler, metreler; Rigo konsola başka hangi işlevleri sunduğunu sorar"),
    ("Allen & Heath dLive, Avantis, SQ, SQ+ *, Qu, Qu-xD *, GLD *, CQ *, iLive *", "Ethernet", "Mixer, sends and the functions the maker opens to the network", "Mikser, send'ler ve üreticinin ağa açtığı işlevler"),
    ("Allen & Heath AHM-16, AHM-32, AHM-64 *", "Ethernet", "Levels, mutes, zone sends, preamps, presets; no meters", "Seviyeler, mute, zone send'leri, preamp, preset; metre yok"),
    ("DiGiCo SD, Quantum and S series", "Ethernet · OSC", "Mixer, sends and snapshots; no meters", "Mikser, send'ler ve snapshot; metre yok"),
    ("Soundcraft Ui12, Ui16, Ui24R", "Ethernet / Wi-Fi", "Mixer, EQ and dynamics, sends, effects, meters", "Mikser, EQ ve dinamik, send'ler, efektler, metreler"),
    ("PreSonus StudioLive III and SE *", "Ethernet", "Mixer, EQ and dynamics, sends", "Mikser, EQ ve dinamik, send'ler"),
    ("Mackie DL16S, DL32S, DL32R, DL16SE, DL32SE *", "Ethernet / Wi-Fi", "Channels and sends; output faders are read only", "Kanallar ve send'ler; çıkış faderleri yalnızca okunur"),
    ("MOTU AVB interfaces (14 models) *", "Ethernet", "Mixer, EQ and dynamics, sends; no meters", "Mikser, EQ ve dinamik, send'ler; metre yok"),
    ("RME with TotalMix FX 2.1 or later *", "Network · Global OSC", "Mixer, sends, meters", "Mikser, send'ler, metreler"),
    ("RCF M 18, M 20X *", "Wi-Fi / Ethernet", "Mixer, EQ and dynamics, sends, meters", "Mikser, EQ ve dinamik, send'ler, metreler"),
    ("Roland M-5000, M-200i and M series *", "Ethernet / RS-232C", "Functions in the maker's document", "Üreticinin belgesindeki işlevler"),
    ("Lawo mc² series *", "Ethernet · Ember+", "Mixer functions the desk publishes", "Konsolun yayımladığı mikser işlevleri"),
    ("HM Audio DM16, DM32, DM64 Pro", "Ethernet / Wi-Fi", "Faders, mutes, solo and meters; other functions are taught on your desk", "Fader, mute, solo ve metreler; diğer işlevler sizin masanızda öğretilir"),
    ("Waves LV1, SuperRack", "Ethernet", "LV1: mixer and sends. SuperRack: navigation and snapshots", "LV1: mikser ve send'ler. SuperRack: gezinme ve snapshot"),
    ("Midas HD96-24 *", "Ethernet", "Faders, mutes, VCA, mute groups, input meters; names are read, no EQ and no sends", "Fader, mute, VCA, mute grubu, giriş metreleri; isimler okunur, EQ ve send yok"),
    ("Duonn Axios 24, 24E, 16E *", "Ethernet / Wi-Fi", "Mixer, EQ and dynamics, sends, output delay, scenes, meters", "Mikser, EQ ve dinamik, send'ler, çıkış delay, sahneler, metreler"),
    ("Smart Console", "Ethernet / Wi-Fi", "Searches the network and connects to the desk it recognises", "Ağı tarar ve tanıdığı masaya bağlanır"),
]

def tr_names(c):
    for a, b in [('X32 family', 'X32 ailesi'), ('M32 family', 'M32 ailesi'), ('AVB interfaces (14 models)', 'AVB ses kartları (14 model)'), ('RME with TotalMix FX 2.1 or later', 'RME, TotalMix FX 2.1 ve üstü ile'), ('Quantum and S series', 'Quantum ve S serisi'), ('StudioLive III and SE', 'StudioLive III ve SE'), ('M-200i and M series', 'M-200i ve M serisi')]:
        c = c.replace(a, b)
    return c

T = {
 "en": {"title": "Rigo Smart Console · Live sound console control",
        "desc": "Rigo Smart Console controls digital mixing consoles from Mac, Windows, iPhone, iPad and Android: delay tower alignment, feedback suppression, automix, line check and Smart StageMix.",
        "foot_dev": f"Developed by {DEV}."},
 "tr": {"title": "Rigo Smart Console · Canlı ses konsol kontrolü",
        "desc": "Rigo Smart Console, dijital mikser konsollarını Mac, Windows, iPhone, iPad ve Android'den yönetir: delay kulesi hizalama, feedback kesme, otomiks, line check ve Smart StageMix.",
        "foot_dev": f"Geliştiren: {DEV}."},
}

DOWNLOADS = [
  # key, file, size, EN name, EN note, TR name, TR note
  ("mac", "Rigo.zip", "5.7 MB", "macOS", "Unzip, drag Rigo to Applications and open it. Rigo is signed and checked by Apple.",
   "macOS", "Zip'i açın, Rigo'yu Uygulamalar'a sürükleyip açın. Rigo, Apple tarafından imzalı ve denetlenmiştir."),
  ("win", "Rigo-Setup.exe", "38.8 MB", "Windows installer", "Double-click and Rigo opens when setup is done. Everything it needs is included.",
   "Windows kurulum", "Çift tıklayın; kurulum bitince Rigo açılır. Gereken her şey içindedir."),
  ("winp", "Rigo-Portable.zip", "38.7 MB", "Windows portable", "No installation and no admin rights. Unzip and start Rigo.exe.",
   "Windows taşınabilir", "Kurulum ve yönetici hakkı gerekmez. Zip'i açıp Rigo.exe'yi çalıştırın."),
  ("apk", "Google Play", "", "Android app", "For Android phones and tablets. Join the Google Play test and install Rigo. Enter the address Rigo shows on a computer to open that Rigo too.",
   "Android uygulaması", "Android telefon ve tabletler için. Google Play testine katılın ve Rigo'yu kurun. Bilgisayardaki Rigo'nun gösterdiği adresi girerek onu da açabilirsiniz."),
]

def download_cards(L):
    en = L == "en"
    out = []
    for key, f, size, ne, xe, nt, xt in DOWNLOADS:
        name, note = (ne, xe) if en else (nt, xt)
        href = PLAY_TEST if key == "apk" else DL + f
        label = ("Get it on Google Play" if en else "Google Play'den al") if key == "apk" else ("Download" if en else "İndir")
        out.append(f'<div class="dl"><p class="kicker">{name}</p><h3>{f}</h3><p>{note}</p>'
                   f'<p class="dlrow"><a class="btn" href="{href}">{label}</a><span class="small">{size}</span></p></div>')
    ios = ('<div class="dl"><p class="kicker">iPhone · iPad · Mac</p><h3>App Store</h3><p>' +
           ('Rigo as an app for iPhone, iPad and Mac. It controls the console straight from the device, with Apple In-App Purchase for the paid consoles. Submitted to Apple and in review; the link appears here once Apple approves it.' if en else
            "iPhone, iPad ve Mac için uygulama olarak Rigo. Konsolu doğrudan cihazdan yönetir; ücretli konsollar Apple Uygulama İçi Satın Alma ile alınır. Apple'a gönderildi ve incelemede; Apple onaylayınca bağlantı burada olacak.") +
           '</p><p class="dlrow"><span class="btn ghost soon">' + ('Coming soon' if en else 'Yakında') + '</span></p></div>')
    web = ('<div class="dl"><p class="kicker">' + ('Any phone or tablet' if en else 'Her telefon ve tablet') + '</p><h3>' + ('Browser' if en else 'Tarayıcı') + '</h3><p>' +
           ('No installation. Press iPad · Android in Rigo on the computer and scan the QR code on the same Wi-Fi. The whole of Rigo opens in the browser, protected by a PIN. On iPhone and iPad: Share, Add to Home Screen.' if en else
            "Kurulum yok. Bilgisayardaki Rigo'da iPad · Android'e basın ve aynı Wi-Fi'da QR kodu okutun. PIN korumalı tüm Rigo tarayıcıda açılır. iPhone ve iPad'de: Paylaş, Ana Ekrana Ekle.") + '</p></div>')
    return '<div class="dlgrid">' + "".join(out) + ios + web + "</div>"

BUY = {"en": [("Free in every edition", "Behringer X32, X Air and WING, Midas M32 and MR, with every Rigo tool."),
              ("Mac and Windows download", "Open the other console families with a Rigo Pro licence key: in Rigo press i, then Buy."),
              ("Android", "Rigo Pro is bought in the app through Google Play."),
              ("App Store", "On iPhone, iPad and Mac buy console families one by one, or open all of them with a monthly or yearly subscription, through Apple.")],
       "tr": [("Her sürümde ücretsiz", "Behringer X32, X Air ve WING, Midas M32 ve MR, Rigo'nun tüm araçlarıyla."),
              ("Mac ve Windows indirmesi", "Diğer konsol ailelerini Rigo Pro lisans anahtarıyla açın: Rigo'da i, sonra Buy."),
              ("Android", "Rigo Pro uygulama içinde Google Play üzerinden alınır."),
              ("App Store", "iPhone, iPad ve Mac'te konsol ailelerini tek tek alın ya da aylık veya yıllık abonelikle hepsini açın; ödeme Apple üzerinden.")]}

def buy(L):
    return '<div class="grid4">' + "".join(f'<div class="card"><h3>{h}</h3><p>{t}</p></div>' for h, t in BUY[L]) + "</div>"

TECH = {"en": [("Runs on", "macOS and Windows 64-bit (download); iPhone, iPad and Mac (App Store, in review); Android phones and tablets (Google Play test)"),
               ("Remote control", "Any phone or tablet on the same Wi-Fi opens Rigo from a computer in the browser, with a PIN; musicians open their own monitor mix by QR code"),
               ("Console connection", "Ethernet or Wi-Fi access point; OSC over UDP where the console uses it"),
               ("Measurement input", "Built-in microphone of the device or a USB audio interface"),
               ("Write mode", "Changes reach the console only while Write is on. Exception: musicians can set their own monitor mix unless you lock it"),
               ("Manuals", "PDF in English, Turkish, Spanish and Chinese")],
        "tr": [("Çalıştığı yerler", "macOS ve Windows 64 bit (indirme); iPhone, iPad ve Mac (App Store, incelemede); Android telefon ve tabletler (Google Play testi)"),
               ("Uzaktan kontrol", "Aynı Wi-Fi'daki her telefon ve tablet, bilgisayardaki Rigo'yu PIN ile tarayıcıda açar; müzisyenler kendi monitör miksini QR kodla açar"),
               ("Konsol bağlantısı", "Ethernet veya Wi-Fi erişim noktası; konsol kullanıyorsa UDP üzerinden OSC"),
               ("Ölçüm girişi", "Cihazın dahili mikrofonu veya USB ses kartı"),
               ("Write modu", "Değişiklikler yalnızca Write açıkken konsola gider. İstisna: siz kilitlemedikçe müzisyen kendi monitör miksini ayarlayabilir"),
               ("Kılavuzlar", "İngilizce, Türkçe, İspanyolca ve Çince PDF")]}

def tech(L):
    rows = "".join(f'<tr><td style="width:32%">{a}</td><td>{b}</td></tr>' for a, b in TECH[L])
    return f'<table class="spec">{rows}</table>'

# ---------------------------------------------------------------- what Rigo does, grouped the way a show runs
# Each item: (image, alt, EN title, EN text, EN points, TR title, TR text, TR points). Every sentence describes a panel of Rigo 0.9.1.
CHAPTERS = [
 ("prep", {"en": "Before the show", "tr": "Şovdan önce"},
  {"en": "Start from a ready input list", "tr": "Hazır bir input listesiyle başlayın"},
  {"en": "Load a preset for the job, keep the rider and patch with the show, and see every connection of the desk in one place.",
   "tr": "İşe uygun bir preset yükleyin, rider ve patch'i şovla birlikte saklayın, masanın tüm bağlantılarını tek yerde görün."},
  [("presets", "Rigo presets: input lists for live music, studio, TV, radio, theatre, conference, worship and orchestra",
    "Presets for real jobs",
    "Choose the kind of work, from studio recording, television and streaming to live music, theatre, conference, worship and orchestra, then pick a full input list such as Rock band, Jazz quartet, Turkish music ensemble or Festival stage, 32 ch. Each line brings its mic, stand, +48V, gain, low cut and a starting point for EQ, gate and compressor, along with colours, DCAs, mute groups and bus names.",
    ["See what will change before anything is sent", "+48V is switched only after you confirm it", "Faders, mutes and routing are never part of a preset", "Every step can be undone"],
    "Gerçek işler için presetler",
    "İşin türünü seçin: stüdyo kaydı, televizyon ve yayın, canlı müzik, tiyatro, konferans, ibadet ya da orkestra. Ardından Rock band, Caz kuarteti, Türk müziği topluluğu veya 32 kanallı festival sahnesi gibi hazır bir input listesi alın. Her satır mikrofonunu, standını, +48V'sini, gain'ini, low cut'ını ve EQ, gate, kompresör için başlangıç ayarını; renkleri, DCA'ları, mute gruplarını ve bus isimlerini getirir.",
    ["Gönderilmeden önce neyin değişeceğini görün", "+48V yalnızca siz onaylayınca açılır", "Fader, mute ve yönlendirme presete hiç girmez", "Her adım geri alınabilir"]),
   ("show-rider", "Rigo Show, Rider and Patch window",
    "Show, rider and patch together",
    "Save the console and its input list as a show with notes. Before you load one, Rigo shows what it would change on the desk, so a show from yesterday never surprises you. The rider and the patch sit in the same window.",
    ["Show files with notes", "Compare before you apply", "Rider input list and patch side by side"],
    "Şov, rider ve patch bir arada",
    "Konsolu ve input listesini notlarıyla birlikte şov olarak kaydedin. Bir şovu yüklemeden önce Rigo masada neyi değiştireceğini gösterir; dünkü şov sizi şaşırtmaz. Rider ve patch aynı pencerededir.",
    ["Notlu şov dosyaları", "Uygulamadan önce karşılaştırın", "Rider input listesi ve patch yan yana"]),
   ("io-patch", "Rigo I/O patch with all console connections",
    "Every connection of the desk",
    "Mic and line inputs, AES50 A and B, the card slot (USB, Dante or MADI), aux, Ultranet, AES/EBU, the USB recorder and the clock. Open one to set its blocks: AES50 outputs to stage boxes, card and local outputs, and the source, tap point and polarity of every XLR output. Yamaha Rio, Tio and RSio stage boxes show gain, +48V and HPF straight from the box.",
    ["Inputs and outputs in one list", "Source, tap and polarity per output", "Stage box gain, +48V and HPF"],
    "Masanın tüm bağlantıları",
    "Mikrofon ve line girişleri, AES50 A ve B, kart yuvası (USB, Dante veya MADI), aux, Ultranet, AES/EBU, USB kayıt ve clock. Birini açıp bloklarını ayarlayın: stage box'lara giden AES50 çıkışları, kart ve yerel çıkışlar, her XLR çıkışının kaynağı, alım noktası ve polaritesi. Yamaha Rio, Tio ve RSio stage box'larında gain, +48V ve HPF doğrudan kutudan okunur.",
    ["Girişler ve çıkışlar tek listede", "Çıkış başına kaynak, alım noktası ve polarite", "Stage box gain, +48V ve HPF"])]),
 ("check", {"en": "Line check and monitors", "tr": "Line check ve monitörler"},
  {"en": "Every line and every wedge, checked", "tr": "Her hat ve her monitör kontrol altında"},
  {"en": "Check every input and ring out every monitor from one screen before the doors open.",
   "tr": "Kapılar açılmadan önce her girişi kontrol edin ve her monitörü tek ekrandan ring-out yapın."},
  [("line-check", "Rigo line check with trim suggestions",
    "Line check in minutes",
    "Give signal to each microphone in turn. Rigo marks the live channel, holds the peak, flags weak or clipping signals and suggests a trim for every input. Apply all suggestions with one button and filter for the channels that still wait or have a problem.",
    ["Peak hold per channel", "Weak and clip warnings", "One button applies every suggested trim"],
    "Dakikalar içinde line check",
    "Her mikrofona sırayla sinyal verin. Rigo canlı kanalı işaretler, tepe değeri tutar, zayıf veya clip olan sinyali bildirir ve her giriş için trim önerir. Tüm önerileri tek tuşla uygulayın; bekleyen veya sorunlu kanalları süzün.",
    ["Kanal başına tepe tutma", "Zayıf sinyal ve clip uyarısı", "Önerilen tüm trim'ler tek tuşla"]),
   ("ring-out", "Rigo monitor ring-out",
    "Monitor ring-out",
    "Pick a wedge, an in-ear mix or a matrix. Rigo raises it step by step and writes a notch only when a tone is proven to be feedback, then leaves the safety margin you set. Step size, the most notches and the highest level are yours to choose.",
    ["Works per bus and per matrix", "A notch only for proven feedback", "Safety margin below the feedback point"],
    "Monitör ring-out",
    "Bir wedge, in-ear miksi ya da matrix seçin. Rigo onu adım adım yükseltir, bir ton feedback olduğu kanıtlanınca notch yazar ve belirlediğiniz güvenlik payını bırakır. Adım büyüklüğü, en fazla notch sayısı ve en yüksek seviye sizin seçiminiz.",
    ["Bus ve matrix bazında çalışır", "Yalnızca kanıtlanmış feedback'e notch", "Feedback noktasının altında güvenlik payı"])]),
 ("tune", {"en": "System tuning", "tr": "Sistem ayarı"},
  {"en": "Towers in time, no laser needed", "tr": "Kuleler zamanında, lazer gerekmez"},
  {"en": "Measure with a microphone, set every output by distance or by ear, and let Rigo look over the whole system before the show.",
   "tr": "Mikrofonla ölçün, her çıkışı mesafeye ya da kulağa göre ayarlayın, şovdan önce Rigo tüm sisteme baksın."},
  [("measure", "Rigo measurement: devices, calibration, tower alignment and tuning EQ",
    "Measurement with a microphone",
    "Connect a measurement mic through a USB interface or use the built-in one. Rigo calibrates the latency of the system and of a wireless link, so a wireless mic can be your measurement mic. Towers can be aligned without a reference signal or from two arrivals, and a tuning EQ page follows.",
    ["Wireless latency calibration", "Distance reference for absolute values", "Tower alignment without a reference"],
    "Mikrofonla ölçüm",
    "Ölçüm mikrofonunu USB ses kartıyla bağlayın ya da dahili mikrofonu kullanın. Rigo sistemin ve kablosuz hattın gecikmesini kalibre eder; böylece kablosuz mikrofon ölçüm mikrofonunuz olabilir. Kuleler referans sinyali olmadan ya da iki varıştan hizalanır; ardından tuning EQ sayfası gelir.",
    ["Kablosuz gecikme kalibrasyonu", "Mutlak değer için mesafe referansı", "Referanssız kule hizalama"]),
   ("delay", "Rigo output delay page with pink noise per output",
    "Every output, measured or set by hand",
    "Each output keeps its own delay. Type milliseconds, nudge by 0.1, 1 or 10 ms, work in metres or feet with the air temperature, send pink noise to a single output, measure with the mic or move several outputs together.",
    ["ms, m and ft with temperature", "Pink noise under every output", "Measure with mic, move together, zero"],
    "Her çıkış: ölçerek ya da elle",
    "Her çıkışın kendi gecikmesi vardır. Milisaniye yazın, 0,1, 1 veya 10 ms adımlarla oynatın, hava sıcaklığıyla metre ya da feet olarak çalışın, tek bir çıkışa pink noise gönderin, mikrofonla ölçün ya da birden fazla çıkışı birlikte kaydırın.",
    ["Sıcaklıkla ms, m ve ft", "Her çıkışın altında pink noise", "Mikrofonla ölç, birlikte kaydır, sıfırla"]),
   ("diagnose", "Rigo system health with a drawing of the console",
    "System health at a glance",
    "Diagnose reads the whole console and scores it out of 100. A muted matrix that feeds a tower, several towers sharing one delay and other set-up mistakes are listed as critical, warning or info, many with a one-tap fix such as Unmute Matrix 2. A drawing of your console shows the layer it is checking.",
    ["Health score out of 100", "Critical, warning and info", "One-tap fixes"],
    "Sistem sağlığı tek bakışta",
    "Diagnose tüm konsolu okur ve 100 üzerinden puan verir. Kuleyi besleyen mute bir matrix, aynı gecikmeyi paylaşan kuleler ve diğer kurulum hataları kritik, uyarı ve bilgi olarak listelenir; çoğu Matrix 2'nin sesini aç gibi tek dokunuşla düzelir. Konsolunuzun çizimi kontrol edilen katmanı gösterir.",
    ["100 üzerinden sağlık puanı", "Kritik, uyarı ve bilgi", "Tek dokunuşla düzeltme"])]),
 ("mix", {"en": "During the show", "tr": "Şov sırasında"},
  {"en": "Mix faster than on the desk itself", "tr": "Masanın kendisinden hızlı miksleyin"},
  {"en": "Channel processing with a smart starting point, the effects as hardware, sends for many channels at once, and the stage as a picture.",
   "tr": "Akıllı başlangıç noktasıyla kanal işleme, donanım görünümünde efektler, birçok kanala aynı anda send ve resim olarak sahne."},
  [("channel-x32", "Rigo channel editor with preamp, gate, compressor and EQ",
    "Every channel, with a smart starting point",
    "Open a channel to see its preamp, gate, compressor, four-band EQ and insert, each with a live curve. Rigo Smart suggests a starting EQ and compression for the instrument on that channel and applies it with one button, and Smart gain measures the input for four seconds before it sets the trim.",
    ["HPF, gate, compressor, EQ and insert", "Rigo Smart EQ + Comp per instrument", "Sends, +48V and channel delay on the same page"],
    "Her kanal, akıllı bir başlangıçla",
    "Bir kanalı açın: preamp, gate, kompresör, dört bantlı EQ ve insert canlı eğrileriyle karşınızda. Rigo Smart, o kanaldaki enstrüman için başlangıç EQ ve kompresyon önerir ve tek tuşla uygular; Smart gain trim'i ayarlamadan önce girişi dört saniye ölçer.",
    ["HPF, gate, kompresör, EQ ve insert", "Enstrüman başına Rigo Smart EQ + Comp", "Send, +48V ve kanal delay aynı sayfada"]),
   ("fx-rack", "Rigo FX rack with a hall reverb drawn as hardware",
    "The FX rack, drawn as hardware",
    "Eight effect slots with the console's own effects as real-looking units: knobs, a live picture of the reverb tail and a VU meter. Below them sit talkback A and B, monitor and solo, mute groups and DCA assignment, the parts of the desk you usually dig for.",
    ["Eight FX slots with live displays", "Talkback, monitor and solo", "Mute groups and DCA assign"],
    "Donanım gibi çizilmiş FX rack",
    "Konsolun kendi efektleriyle sekiz efekt yuvası, gerçek cihaz görünümünde: düğmeler, reverb kuyruğunun canlı resmi ve VU metre. Altında talkback A ve B, monitör ve solo, mute grupları ve DCA ataması; masada genelde aradığınız bölümler.",
    ["Canlı ekranlı sekiz FX yuvası", "Talkback, monitör ve solo", "Mute grupları ve DCA ataması"]),
   ("group-send", "Rigo group send for many channels at once",
    "Group send",
    "Select any channels and send them to a bus in one move, pre or post fader, on or off, at the level you set. Copy a whole mix from one bus to another when a second wedge needs the same start.",
    ["Many channels to one bus", "Pre or post, on or off", "Copy a mix"],
    "Grup send",
    "İstediğiniz kanalları seçin ve tek hamlede bir bus'a gönderin: pre ya da post fader, açık ya da kapalı, belirlediğiniz seviyede. İkinci bir wedge aynı başlangıcı istediğinde bütün bir miksi başka bus'a kopyalayın.",
    ["Birçok kanal tek bus'a", "Pre ya da post, açık ya da kapalı", "Miks kopyalama"]),
   ("console-groups", "Rigo console groups with channels of several consoles on one fader",
    "Console groups",
    "Put channels of several consoles on one fader, an X32 next to a WING or a Yamaha. The group fader moves them together and keeps their distance, and MUTE silences them all. Copy a channel's EQ, filter, gate, compressor and pan to a channel of another console, or change an input gain and let Rigo move thresholds, sends and fader the other way.",
    ["One fader across several consoles", "Channel copy between makers", "New gain, same sound"],
    "Konsol grupları",
    "Birden fazla konsolun kanallarını tek fader'a koyun; bir X32'nin yanında bir WING ya da bir Yamaha. Grup fader'ı hepsini birlikte hareket ettirir ve aralarındaki farkı korur; MUTE hepsini susturur. Bir kanalın EQ, filtre, gate, kompresör ve pan ayarlarını başka bir konsolun kanalına kopyalayın ya da giriş gain'ini değiştirin; Rigo eşikleri, send'leri ve fader'ı ters yönde kaydırır.",
    ["Birden fazla konsola tek fader", "Markalar arası kanal kopyalama", "Yeni gain, aynı ses"]),
   ("stage-mix", "Rigo Smart StageMix with instruments on the stage",
    "Smart StageMix",
    "Every channel appears as its instrument at its place on stage. The ring shows the live level and the number the fader. Tap an instrument to open its channel, drag it to where it really stands, and move drums, guitars, keys or vocals with one group fader.",
    ["Instruments drawn where they stand", "Group faders for whole sections", "Tap to open the channel"],
    "Smart StageMix",
    "Her kanal, enstrümanının çizimiyle sahnedeki yerinde görünür. Halka canlı seviyeyi, rakam fader'ı gösterir. Kanalını açmak için enstrümana dokunun, gerçek yerine sürükleyin; davulu, gitarları, klavyeleri ya da vokalleri tek grup fader'ıyla yönetin.",
    ["Enstrümanlar durdukları yerde", "Bölümler için grup fader", "Dokun, kanal açılsın"]),
   ("automix", "Rigo automix for speech microphones",
    "Automix for speech",
    "The microphone of the person speaking opens and the others go down by themselves, using the console's own meters and faders. Set priority, link two channels, choose a fast, normal or smooth response and limit the deepest reduction.",
    ["Gain sharing on the console's own faders", "Priority and linked pairs", "Fast, normal or smooth"],
    "Konuşma için otomiks",
    "Konuşan kişinin mikrofonu açılır, diğerleri kendiliğinden kısılır; konsolun kendi metreleri ve fader'ları kullanılır. Öncelik verin, iki kanalı bağlayın, hızlı, normal ya da yumuşak tepki seçin ve en derin kısmayı sınırlayın.",
    ["Konsolun kendi fader'larıyla kazanç paylaşımı", "Öncelik ve bağlı çiftler", "Hızlı, normal ya da yumuşak"]),
   ("record-daw", "Rigo DAW multitrack recording page",
    "Multitrack recording in your DAW",
    "Rigo names and arms the tracks in Ableton Live or REAPER from the console's channel names and runs record, play, stop, tempo and markers. The audio itself travels through the console's own USB, Dante or AVB card.",
    ["Ableton Live, REAPER or any OSC DAW", "Tracks named from the console", "Record, play, stop and markers"],
    "DAW'da çok kanallı kayıt",
    "Rigo, Ableton Live ya da REAPER'daki kanalları konsolun kanal isimleriyle adlandırır, kayda hazırlar; kayıt, çalma, durdurma, tempo ve marker'ı yönetir. Sesin kendisi konsolun USB, Dante ya da AVB kartından gider.",
    ["Ableton Live, REAPER ya da OSC destekli DAW", "Kanallar konsoldan adlandırılır", "Kayıt, çalma, durdurma ve marker"]),
   ("x32-pro", "Rigo X32 Pro page with deep console settings",
    "The deep settings, without menus",
    "Stereo links, bus and matrix links, the mono and centre bus, solo and monitor preferences, talkback routing, scene safe, the recorder, RTA, user keys, P16 and DP48. Everything stays read-only until you turn write mode on.",
    ["Links, solo and talkback", "Scene safe, recorder and RTA", "P16 and DP48 personal mixers"],
    "Menüsüz derin ayarlar",
    "Stereo link'ler, bus ve matrix link'leri, mono ve center bus, solo ve monitör tercihleri, talkback yönlendirmesi, scene safe, kayıt cihazı, RTA, user key'ler, P16 ve DP48. Yazma modu açılana kadar hepsi yalnızca okunur.",
    ["Link'ler, solo ve talkback", "Scene safe, kayıt ve RTA", "P16 ve DP48 kişisel mikserler"])]),
 ("anywhere", {"en": "Anywhere in the room", "tr": "Salonun her yerinden"},
  {"en": "Walk the room. Hand out the monitors.", "tr": "Salonu dolaşın. Monitörleri dağıtın."},
  {"en": "The computer stays at front of house. You, the musicians and the crew join from phones and tablets on the same Wi-Fi.",
   "tr": "Bilgisayar FOH'ta kalır. Siz, müzisyenler ve ekip aynı Wi-Fi'daki telefon ve tabletlerden katılırsınız."},
  [("devices", "Rigo devices page with QR code, roles and MIDI",
    "Devices and roles",
    "Show a QR code and a PIN, and choose what the next device may do: full access, monitor only or view only. Rigo checks the console link every few seconds, connects MIDI controllers such as Mackie Control surfaces, saves battery on tablets and keeps what it learned about each console model in a file you can export.",
    ["Full access, monitor or view only", "MIDI controllers and Mackie Control", "Connection check and battery saver"],
    "Cihazlar ve roller",
    "Bir QR kod ve PIN gösterin, sıradaki cihazın ne yapabileceğini seçin: tam erişim, yalnızca monitör ya da yalnızca izleme. Rigo konsol bağlantısını birkaç saniyede bir kontrol eder, Mackie Control gibi MIDI kontrolcülere bağlanır, tablette pil tasarrufu yapar ve her konsol modeli için öğrendiklerini dışa aktarılabilen bir dosyada saklar.",
    ["Tam erişim, monitör ya da izleme", "MIDI kontrolcüler ve Mackie Control", "Bağlantı kontrolü ve pil tasarrufu"]),
   ("monitor-mix", "Rigo monitor mix page with a QR code per bus",
    "Monitor mix on the musicians' phones",
    "Each musician scans the code of their own bus and sets only their own mix from a phone browser: the channels they need, their own level, reverb and delay. Stereo in-ear pairs are supported, and the engineer can lock a mix at any time.",
    ["One QR code per monitor bus", "No app needed on the musician's phone", "The engineer can lock it"],
    "Müzisyenin telefonunda monitör miksi",
    "Her müzisyen kendi bus'ının kodunu okutur ve telefon tarayıcısından yalnızca kendi miksini ayarlar: ihtiyaç duyduğu kanallar, kendi sesi, reverb ve delay. Stereo in-ear çiftleri desteklenir; mühendis bir miksi her an kilitleyebilir.",
    ["Her monitör bus'ı için bir QR kod", "Müzisyenin telefonunda uygulama gerekmez", "Mühendis kilitleyebilir"])]),
]

STATS = {"en": [(150, "+", "mixer models"), (3, "+", "consoles at once"), (10, "", "app languages"), (5, "", "platforms")],
         "tr": [(150, "+", "mikser modeli"), (3, "+", "aynı anda konsol"), (10, "", "uygulama dili"), (5, "", "platform")]}

SAFE = {"en": [("Write mode", "Nothing reaches the console until you press the red REC key. Prepare a whole show without touching the live mix."),
               ("Undo and history", "Every change Rigo makes is listed and can be taken back, one step or back to a snapshot."),
               ("Checked twice", "Each change is read back from the console; a change the desk missed is sent again."),
               ("Lost link warning", "If a console stops answering, Rigo says so on top of the mixer at once.")],
        "tr": [("Yazma modu", "Kırmızı REC tuşuna basana kadar konsola hiçbir şey gitmez. Canlı mikse dokunmadan bütün bir şovu hazırlayın."),
               ("Geri al ve geçmiş", "Rigo'nun yaptığı her değişiklik listelenir; bir adım ya da bir snapshot'a kadar geri alınabilir."),
               ("İki kez kontrol", "Her değişiklik konsoldan geri okunur; masanın kaçırdığı değişiklik yeniden gönderilir."),
               ("Bağlantı uyarısı", "Bir konsol cevap vermeyi bırakırsa Rigo bunu hemen mikserin üstünde söyler.")]}

MORE = {"en": [("Groups across consoles", "Put channels of different consoles in one group and move them with one fader. The distances between them stay as they are."),
               ("Channel copy between brands", "Copy a channel's settings to a channel of another console, even of another maker. Rigo shows what the other desk cannot take, and undo brings the old settings back."),
               ("Gain, same sound", "Change the input gain and let Rigo move the sends and thresholds the other way, so the mix keeps its balance."),
               ("Smart Console", "Rigo searches the network, recognises the desk and reads its functions before the mixer opens. A desk no driver knows can be taught by moving its controls."),
               ("Feedback detector", "During the show the computer's microphone listens for tones that grow and stay; in auto mode Rigo writes a narrow notch into the target bus EQ."),
               ("Several consoles", "Connect FOH, monitors and a broadcast desk at once and switch between them with one tap."),
               ("My layers", "Put the channels you reach for most on a layer of your own, and arrange tabs by holding and sliding them."),
               ("Themes", "Rigo can follow the colours of the connected console, or use a fixed dark or light look."),
               ("Demo consoles", "Every supported family has a simulated desk, so you can learn Rigo without hardware."),
               ("Updates", "The desktop editions update themselves, never while a console is connected."),
               ("Ten languages", "English, Turkish, Chinese, German, Spanish, French, Italian, Portuguese, Russian and Japanese.")],
        "tr": [("Konsollar arası gruplar", "Farklı konsolların kanallarını tek grupta toplayın ve tek fader'la hareket ettirin. Aralarındaki fark korunur."),
               ("Markalar arası kanal kopyalama", "Bir kanalın ayarlarını başka bir konsolun, hatta başka bir markanın kanalına kopyalayın. Rigo diğer masanın alamadıklarını gösterir; geri al eski ayarları getirir."),
               ("Gain değişsin, ses aynı kalsın", "Giriş gain'ini değiştirin; Rigo send'leri ve eşikleri ters yönde kaydırır, miksin dengesi korunur."),
               ("Smart Console", "Rigo ağı tarar, masayı tanır ve mikser açılmadan önce işlevlerini okur. Hiçbir sürücünün bilmediği bir masa, düğmeleri oynatılarak öğretilebilir."),
               ("Feedback dedektörü", "Şov sırasında bilgisayarın mikrofonu büyüyen ve kalan tonları dinler; otomatik modda Rigo hedef bus EQ'suna dar bir notch yazar."),
               ("Birden fazla konsol", "FOH, monitör ve yayın masasına aynı anda bağlanın, tek dokunuşla aralarında geçin."),
               ("Katmanlarım", "En çok kullandığınız kanalları kendi katmanınıza koyun; sekmeleri basılı tutup kaydırarak dizin."),
               ("Temalar", "Rigo bağlı konsolun renklerine uyabilir ya da sabit koyu veya açık görünüm kullanır."),
               ("Demo konsollar", "Desteklenen her ailenin simüle bir masası var; Rigo'yu donanımsız öğrenin."),
               ("Güncellemeler", "Masaüstü sürümleri kendini günceller; konsol bağlıyken asla."),
               ("On dil", "İngilizce, Türkçe, Çince, Almanca, İspanyolca, Fransızca, İtalyanca, Portekizce, Rusça ve Japonca.")]}

# Rigo 0.9.4's own support table (ui_catalog.js): 12 function groups per console family, 1 = works, 0.5 = partly or not yet checked, 0 = not yet.
SUPPORT_KEYS = [("fmn", "Faders, mutes, names", "Fader, mute, isim"), ("proc", "Channel processing", "Kanal işleme"),
                ("outeq", "Output tuning EQ", "Çıkış tuning EQ"), ("sends", "Sends and matrix", "Send ve matrix"),
                ("io", "I/O patch", "I/O patch"), ("scenes", "Scenes", "Sahneler"), ("meters", "Live meters", "Canlı metre"),
                ("automix", "Automix and line check", "Otomiks ve line check"), ("fx", "FX rack", "FX rack"),
                ("delay", "Output delay", "Çıkış delay"), ("osc", "Oscillator", "Osilatör"), ("disc", "Auto discovery", "Otomatik bulma")]
SUPPORT = {
    "x32": (1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1), "wing": (1, 1, 1, 1, 1, 1, .5, .5, 1, 1, 1, 1), "xair": (1, 1, 1, 1, .5, 1, 1, 1, 1, 0, 0, 1),
    "sui": (1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1), "qu": (1, 1, 1, 1, .5, 1, 1, 1, .5, 1, 0, 1), "dm7": (1, 1, 1, 1, .5, 1, 1, 1, 0, .5, 0, 1),
    "dm3": (1, 1, 1, 1, .5, 1, 1, 1, 0, .5, 0, 1), "rivage": (1, 1, 1, 1, .5, 1, .5, 0, 0, 1, 1, 1), "rme": (1, 1, 1, 1, 0, 1, 1, 1, 1, 0, 0, 0),
    "psl": (1, .5, .5, 1, .5, 1, 1, 1, 0, .5, 0, 1), "motu": (1, 1, 1, 1, 1, 0, 0, 0, 1, 0, 0, 1), "tf": (1, .5, .5, 1, .5, 1, 1, 1, 0, 0, 0, 1),
    "digico": (1, 1, 1, 1, 0, 1, 0, 0, 0, 1, 0, 0), "hmdm": (1, .5, .5, .5, .5, .5, 1, .5, .5, .5, 0, 1), "mkd": (1, .5, 0, 1, 0, 1, 1, 1, 0, 0, 0, 1),
    "cl": (1, .5, 0, 1, 1, 1, .5, 0, 0, 0, 0, 1), "dlive": (1, .5, 1, 1, 0, 1, 0, 0, 0, 0, 0, 1), "avantis": (1, .5, 1, 1, 0, 1, 0, 0, 0, 0, 0, 1),
    "lawo": (1, .5, .5, .5, 0, 0, .5, .5, 0, .5, 0, 1), "lv1": (1, .5, 0, .5, 0, 1, .5, 0, 0, 0, 0, 1), "rcf": (1, .5, 0, 1, 0, 0, 1, 1, 0, 0, 0, 0),
    "ahm": (1, .5, 0, 1, 0, 1, 0, 0, 0, 0, 0, 1), "sq": (.5, .5, 0, 1, 0, 1, 0, 0, 0, 0, 0, 1), "quv": (1, 0, 0, 1, 0, 1, 0, 0, 0, 0, 0, 1),
    "gld": (1, 0, 0, .5, 0, 1, 0, 0, 0, 0, 0, 1), "doc": (1, .5, 0, .5, 0, .5, 0, 0, 0, 0, 0, 1), "hd96": (1, 0, 0, 0, 0, 0, .5, 1, 0, 0, 0, 1), "axios": (1, 1, 1, 1, 0, 1, 1, 1, .5, 1, 0, 1),
    "sprk": (0, 0, 0, 0, 0, .5, 0, 0, .5, 0, 0, 0)}
FAMILIES = [  # (name, support key, free in every edition)
    ("Behringer X32 · Midas M32", "x32", True), ("Behringer WING", "wing", True), ("Behringer X Air · Midas MR", "xair", True),
    ("Soundcraft Ui12 · Ui16 · Ui24R", "sui", False), ("Allen & Heath Qu-16 · Qu-24 · Qu-32", "qu", False),
    ("Yamaha DM7 · DM5", "dm7", False), ("Yamaha DM3", "dm3", False), ("Yamaha Rivage PM", "rivage", False), ("RME TotalMix FX", "rme", False),
    ("PreSonus StudioLive III · SE", "psl", False), ("MOTU AVB", "motu", False), ("Yamaha TF", "tf", False), ("DiGiCo SD · Quantum", "digico", False),
    ("HM Audio DM16 · DM32 · DM64 Pro", "hmdm", False), ("Mackie DL32S", "mkd", False), ("Yamaha CL · QL", "cl", False),
    ("Allen & Heath dLive", "dlive", False), ("Allen & Heath Avantis", "avantis", False), ("Lawo mc²", "lawo", False),
    ("Waves LV1", "lv1", False), ("RCF M 18 · M 20X", "rcf", False), ("Allen & Heath AHM", "ahm", False), ("Allen & Heath SQ · SQ+", "sq", False), ("Midas HD96-24", "hd96", False), ("Duonn Axios 24 · 16E", "axios", False),
    ("Allen & Heath Qu-3 · Qu-5 · Qu-6 · Qu-7", "quv", False), ("Allen & Heath GLD", "gld", False),
    ("Roland M · A&H CQ, iLive · DiGiCo S", "doc", False), ("Waves SuperRack", "sprk", False)]

def pct(key):
    return round(sum(SUPPORT[key]) / len(SUPPORT[key]) * 100)

def batteries(L, top=None):
    en = L == "en"
    fams = sorted(FAMILIES, key=lambda f: -pct(f[1]))[:top] if top else sorted(FAMILIES, key=lambda f: -pct(f[1]))
    out = []
    for name, k, free in fams:
        p = pct(k)
        col = "var(--grn)" if p >= 80 else "var(--yel)" if p >= 50 else "var(--or)"
        missing = [(a if en else b) for (kk, a, b), v in zip(SUPPORT_KEYS, SUPPORT[k]) if v == 0]
        badge = f'<span class="free">{"Free" if en else "Ücretsiz"}</span>' if free else '<span class="pro">Pro</span>'
        note = (("Not yet: " if en else "Henüz yok: ") + ", ".join(missing)) if missing else ("Every function group" if en else "Tüm işlev grupları")
        out.append(f'<div class="bat" style="--p:{p}%;--c:{col}"><b>{html.escape(name)}{badge}</b><em>{p}%</em>'
                   f'<span class="cell"><i></i></span><small>{html.escape(note)}</small></div>')
    return '<div class="bats">' + "".join(out) + "</div>"

ICONS = {
 "Write mode": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="3.5" fill="currentColor"/></svg>',
 "undo": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M9 14L4 9l5-5"/><path d="M4 9h10a6 6 0 0 1 0 12h-3"/></svg>',
 "check": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 12l4 4L17 6"/><path d="M11 16l2 2 8-10"/></svg>',
 "link": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M12 9v4"/><path d="M12 17h.01"/><path d="M10.3 3.9L2 18a2 2 0 0 0 1.7 3h16.6a2 2 0 0 0 1.7-3L13.7 3.9a2 2 0 0 0-3.4 0z"/></svg>',
}
SAFE_IC = [ICONS["Write mode"], ICONS["undo"], ICONS["check"], ICONS["link"]]

GALLERY = [  # image, EN, TR
    ("mixer-x32", "Mixer · X32", "Mikser · X32"), ("channel-x32", "Channel editor", "Kanal düzenleyici"), ("fx-rack", "FX rack", "FX rack"),
    ("group-send", "Group send", "Grup send"), ("io-patch", "I/O patch", "I/O patch"), ("show-rider", "Show · Rider · Patch", "Şov · Rider · Patch"),
    ("line-check", "Line check", "Line check"), ("ring-out", "Ring-out", "Ring-out"),
    ("measure", "Measure", "Ölçüm"), ("delay", "Delay", "Delay"), ("stage-mix", "Smart StageMix", "Smart StageMix"),
    ("automix", "Automix", "Otomiks"), ("record-daw", "Record · DAW", "Kayıt · DAW"), ("presets", "Presets", "Presetler"),
    ("x32-pro", "X32 Pro", "X32 Pro"), ("devices", "Devices", "Cihazlar"), ("setup", "Setup and scenes", "Kurulum ve sahneler"),
    ("diagnose", "System health", "Sistem sağlığı"), ("monitor-mix", "Monitor mix", "Monitör miksi"), ("mixer-wing", "Mixer · WING", "Mikser · WING"),
    ("mixer-cl5", "Mixer · Yamaha CL5", "Mikser · Yamaha CL5"), ("console-picker", "Console picker", "Konsol seçici"),
    ("console-catalog", "Choose your console", "Konsolunuzu seçin"), ("console-groups", "Console groups", "Konsol grupları")]

def avail(name):
    try:
        original(name)
        return True
    except FileNotFoundError:
        return False

def gallery(L):
    en = L == "en"
    cells = []
    for img, te, tt in GALLERY:
        if not avail(img):
            continue
        t = te if en else tt
        o = original(img)
        ws = webps(img)
        cells.append(f'<a class="rv" href="{o}" data-full="{o}" data-mid="ui-{img}-{ws[-1]}.webp" data-title="{html.escape(t)}" data-res="7680 × 4800 px">'
                     f'<img src="ui-{img}-960.webp" alt="{html.escape(t)}" width="960" height="600" loading="lazy" decoding="async"><span>{html.escape(t)}</span></a>')
    return '<div class="gal">' + "".join(cells) + "</div>"

def feat(n, img, alt, title, text, points, flip):
    pts = "".join(f"<li>{p}</li>" for p in points)
    return f"""<section class="feat{' flip' if flip else ''}"><div class="wrap">
  <div class="ftext rv"><span class="tag">{n:02d}</span><h3>{title}</h3><p>{text}</p><ul class="ticks">{pts}</ul></div>
  <div class="rv d1">{shot(img, alt, title)}</div>
</div></section>"""

def chapters(L):
    en = L == "en"
    out, n, flip = [], 0, False
    for ci, (cid, kick, title, intro, items) in enumerate(CHAPTERS):
        out.append(f'<section class="chapter" id="{cid}"><div class="wrap rv"><p class="num">{ci + 1:02d} · {kick[L].upper()}</p>'
                   f'<h2 class="big">{title[L]}</h2><p class="lead">{intro[L]}</p></div></section>')
        for img, alt, te, xe, pe, tt, xt, pt in items:
            if not avail(img):
                continue
            n += 1
            out.append(feat(n, img, alt, te if en else tt, xe if en else xt, pe if en else pt, flip))
            flip = not flip
    return "".join(out)

# Rigo on phones and tablets, drawn by Rigo itself at each device's own pixel size (kind sets the frame).
DEVICES = [
 ("macOS", [("mac-mixer", "mac", "Mixer · X32", "Mikser · X32"), ("mac-delay", "mac", "Delay", "Delay")],
  "On a 16-inch MacBook Pro. The Mac app is signed with an Apple Developer ID and checked by Apple.",
  "16 inç MacBook Pro'da. Mac uygulaması Apple Developer ID ile imzalı ve Apple tarafından denetlenmiştir."),
 ("Windows", [("win-mixer", "win", "Mixer · Yamaha CL5", "Mikser · Yamaha CL5"), ("win-stage", "win", "Stage", "Sahne")],
  "On a 4K Windows screen, with the installer or the portable version.",
  "4K Windows ekranında; kurulum ya da taşınabilir sürümle."),
 ("iPhone", [("phone-mixer", "phone", "Mixer", "Mikser"), ("phone-channel", "phone", "Channel", "Kanal"), ("phone-delay", "phone", "Tower delay", "Kule gecikmesi"),
             ("phone-monitor", "phone", "Monitor mix", "Monitör miksi"), ("phone-stage", "phone", "Stage", "Sahne"), ("phone-diagnose", "phone", "System health", "Sistem sağlığı")],
  "The full surface on an iPhone: faders, mutes and meters, every channel block, tower delay, the musicians' monitor mix, the stage and system health.",
  "iPhone'da tam yüzey: fader, mute ve metreler, her kanal bloğu, kule gecikmesi, müzisyenlerin monitör miksi, sahne ve sistem sağlığı."),
 ("iPad", [("ipad-mixer", "ipad", "Mixer", "Mikser"), ("ipad-line-check", "ipad", "Line check", "Line check"),
           ("ipad-stage", "ipad", "Stage", "Sahne"), ("ipad-ring-out", "ipad", "Ring-out", "Ring-out")],
  "On a 13-inch iPad the toolbar, the layers and every strip fit on one screen, the way most engineers walk the room.",
  "13 inç iPad'de araç çubuğu, katmanlar ve tüm şeritler tek ekrana sığar; çoğu teknisyenin salonu dolaştığı gibi."),
 ("iPhone Duo", [("duo-fold-mixer", "fold", "Folded · Mixer", "Kapalı · Mikser"), ("duo-open-monitor", "open", "Open · Monitor mix", "Açık · Monitör miksi"),
                 ("duo-land-delay", "land", "Open, on its side · Delay", "Açık, yan · Delay")],
  "iPhone Duo folds. Closed, Rigo fills the outer display; opened, the layout grows to the inner display, upright or on its side.",
  "iPhone Duo katlanır. Kapalıyken Rigo dış ekranı doldurur; açılınca düzen iç ekrana büyür, dik ya da yan."),
 ("Android", [("android-mixer", "phone", "Mixer", "Mikser"), ("android-channel", "phone", "Channel", "Kanal"), ("android-diagnose", "phone", "System health", "Sistem sağlığı")],
  "The same Rigo on an Android phone, with the app from the Google Play test.",
  "Android telefonda aynı Rigo; uygulama Google Play testinden."),
]
DSIZES = {"mac": "(max-width:900px) 92vw, 510px", "win": "(max-width:900px) 92vw, 510px", "phone": "(max-width:640px) 44vw, 230px", "fold": "(max-width:640px) 44vw, 250px", "open": "(max-width:640px) 60vw, 330px",
          "land": "(max-width:640px) 92vw, 520px", "ipad": "(max-width:900px) 92vw, 560px"}

def dev_fig(name, kind, cap):
    w, h = png_size(os.path.join(ROOT, original(name)))
    return (f'<figure class="dv dv-{kind}"><div class="dframe">{pic(name, cap, cap, DSIZES[kind])}</div>'
            f'<figcaption>{cap}<small>{w} × {h}</small></figcaption></figure>')

def devices(L):
    en = L == "en"
    tabs = []
    for dname, items, ce, ct in DEVICES:
        figs = "".join(dev_fig(n, k, e if en else t) for n, k, e, t in items if avail(n))
        if figs:
            tabs.append((dname, figs, ce if en else ct))
    if not tabs:
        return ""
    bt = "".join(f'<button type="button" role="tab" aria-selected="{"true" if i == 0 else "false"}"{" class=on" if i == 0 else ""}>{n}</button>' for i, (n, _, _) in enumerate(tabs))
    ps = "".join(f'<div class="pane{" on" if i == 0 else ""}" role="tabpanel"><div class="devs">{f}</div><p class="cap">{c}</p></div>' for i, (_, f, c) in enumerate(tabs))
    return f"""<section class="sec band center" id="devices"><div class="wrap">
  <p class="kicker rv">{'Every screen' if en else 'Her ekran'}</p>
  <h2 class="big rv d1">{'One Rigo, every screen' if en else 'Tek Rigo, her ekran'}</h2>
  <p class="lead rv d2">{'The same Rigo on the computer at front of house and on the phone or tablet in your hand. Every picture below was drawn by Rigo itself with demo consoles, at the device’s own pixel size; nothing is enlarged.' if en else 'FOH’taki bilgisayarda ve elinizdeki telefon ya da tablette aynı Rigo. Aşağıdaki her resmi Rigo kendisi demo konsollarla, cihazın kendi piksel boyutunda çizdi; hiçbiri büyütülmedi.'}</p>
  <div class="switch dswitch rv d2"><div class="tabs" role="tablist">{bt}</div><div class="panes">{ps}</div></div>
</div></section>"""

# Small pictures of every platform under the hero; each opens its tab in the device section.
STRIP = [("macOS", "mac-mixer", 960, "mac"), ("Windows", "win-mixer", 960, "win"), ("iPad", "ipad-mixer", 960, "ipad"),
         ("iPhone", "phone-mixer", 390, "phone"), ("iPhone Duo", "duo-fold-mixer", 466, "fold"), ("Android", "android-mixer", 448, "phone")]

def devstrip():
    names = [d[0] for d in DEVICES]
    out = []
    for name, img, w, kind in STRIP:
        if not avail(img) or name not in names:
            continue
        out.append(f'<a class="mini mini-{kind}" href="#devices" data-dev="{names.index(name)}" title="{name}" aria-label="{name}">'
                   f'<img src="ui-{img}-{w}.webp" alt="" loading="eager" decoding="async"></a>')
    return '<div class="strip rv d3">' + "".join(out) + "</div>"

def switcher(L):
    en = L == "en"
    tabs = [("mixer-x32", "Behringer X32", "Behringer X32 and Midas M32: colour scribble strips, mute keys and the six familiar layers.",
             "Behringer X32 ve Midas M32: renkli scribble şeritleri, mute tuşları ve alışık olduğunuz altı katman."),
            ("mixer-wing", "Behringer WING", "WING: twelve-channel banks, its own layer names and its teal accent.",
             "WING: on ikilik kanal bankları, kendi katman isimleri ve turkuaz vurgusu."),
            ("mixer-cl5", "Yamaha CL5", "Yamaha CL: ON keys, EDIT and SEL on every strip and the bank select of the real desk.",
             "Yamaha CL: her şeritte ON, EDIT ve SEL tuşları ve gerçek masanın bank select bölümü.")]
    tabs = [t for t in tabs if avail(t[0])]
    bt = "".join(f'<button type="button" role="tab" aria-selected="{"true" if i == 0 else "false"}"{" class=on" if i == 0 else ""}>{n}</button>' for i, (_, n, _, _) in enumerate(tabs))
    ps = "".join(f'<div class="pane{" on" if i == 0 else ""}" role="tabpanel">{shot(img, n + " in Rigo", n, lazy=i > 0, sizes="(max-width:1300px) 100vw, 1240px")}<p class="cap">{ce if en else ct}</p></div>'
                 for i, (img, n, ce, ct) in enumerate(tabs))
    return f'<div class="switch center"><div class="tabs" role="tablist">{bt}</div><div class="panes">{ps}</div></div>'

def home(L):
    en = L == "en"
    stats = "".join(f'<div><b data-n="{n}" data-s="{s}">{n}{s}</b><span>{t}</span></div>' for n, s, t in STATS[L])
    safe = "".join(f'<div class="card rv d{i % 4}"><div class="ic">{SAFE_IC[i]}</div><h3>{h}</h3><p>{t}</p></div>' for i, (h, t) in enumerate(SAFE[L]))
    more = "".join(f'<div class="card rv d{i % 4}"><h3>{h}</h3><p>{t}</p></div>' for i, (h, t) in enumerate(MORE[L]))
    v = ([(vid, t) for vid, lg, t in VIDEOS if lg == L] or [(vid, t) for vid, lg, t in VIDEOS if lg == "en"])[0]
    play = '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M8 5v14l11-7z"/></svg>'
    down = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 4v12M6 10l6 6 6-6M5 20h14"/></svg>'
    return f"""
<section class="hero">
  <canvas class="hero-bg" aria-hidden="true"></canvas>
  <div class="wrap hero-in">
    <a class="badge rv" href="download.html"><i>{'New' if en else 'Yeni'}</i>{'Version' if en else 'Sürüm'} {VERSION} · {'iPhone and iPad app, console groups and more' if en else 'iPhone ve iPad uygulaması, konsol grupları ve dahası'} →</a>
    <h1 class="rv d1">{'Your console.' if en else 'Konsolunuz.'}<br><span class="grad">{'Now smarter.' if en else 'Artık daha akıllı.'}</span></h1>
    <p class="lead rv d2">{'Rigo Smart Console runs your digital mixer from a Mac, a PC, an iPad, an iPhone or an Android phone. Load a preset, check every line, align the towers, ring out the wedges and mix the show, with the whole stage on one screen.' if en else 'Rigo Smart Console dijital mikserinizi Mac, PC, iPad, iPhone ya da Android telefondan yönetir. Preset yükleyin, her hattı kontrol edin, kuleleri hizalayın, wedge’leri ring-out edin ve şovu mikslerken tüm sahneyi tek ekranda görün.'}</p>
    <p class="cta rv d3"><a class="btn" href="download.html">{down}{'Download for Mac and Windows' if en else 'Mac ve Windows için indir'}</a> <a class="btn ghost" href="{PLAY_TEST}">{'Get it on Google Play' if en else "Google Play'den al"}</a></p>
    {devstrip()}
  </div>
  <div class="stage3d"><div class="tilt glow">{shot("mixer-x32", "Rigo Smart Console mixer view with three demo consoles", "Rigo Smart Console · Mixer", False, "(max-width:1340px) 100vw, 1300px")}</div></div>
  <div class="wrap"><div class="stats">{stats}</div></div>
</section>

<section class="sec center"><div class="wrap">
  <p class="kicker rv">{'One app, every desk' if en else 'Tek uygulama, her masa'}</p>
  <h2 class="big rv d1">{'It looks like the console you are on' if en else 'Bağlı olduğunuz konsola benzer'}</h2>
  <p class="lead rv d2">{'Rigo draws each console family the way its own surface is laid out, with its own layers, keys and colours. Connect several desks at once and move between them with one tap.' if en else 'Rigo her konsol ailesini kendi yüzeyinin düzeniyle çizer: kendi katmanları, tuşları ve renkleriyle. Birden fazla masaya aynı anda bağlanın, tek dokunuşla aralarında geçin.'}</p>
  <div class="rv d2">{switcher(L)}</div>
</div></section>

{devices(L)}

{chapters(L)}

<section class="sec band"><div class="wrap">
  <div class="center"><p class="kicker rv">{'Safe at a live show' if en else 'Canlı şovda güvenli'}</p>
  <h2 class="big rv d1">{'Nothing changes until you say so' if en else 'Siz demeden hiçbir şey değişmez'}</h2></div>
  <div class="grid4" style="margin-top:50px">{safe}</div>
</div></section>

<section class="sec"><div class="wrap">
  <div class="center"><p class="kicker rv">{'Also in Rigo' if en else "Rigo'da ayrıca"}</p>
  <h2 class="big rv d1">{'Everything the engineer reaches for' if en else 'Teknisyenin uzandığı her şey'}</h2></div>
  <div class="grid4" style="margin-top:50px">{more}</div>
</div></section>

<section class="sec band"><div class="wrap">
  <div class="center"><p class="kicker rv">{'Console support' if en else 'Konsol desteği'}</p>
  <h2 class="big rv d1">{'Charged for your desk' if en else 'Masanız için şarjlı'}</h2>
  <p class="lead rv d2">{'Each bar shows how many of Rigo’s twelve function groups already work on that family, taken from Rigo’s own support table. Behringer and Midas are free; the other families open with Rigo Pro.' if en else 'Her çubuk, Rigo’nun on iki işlev grubundan kaçının o ailede bugün çalıştığını gösterir; değerler Rigo’nun kendi destek tablosundan alınır. Behringer ve Midas ücretsiz; diğer aileler Rigo Pro ile açılır.'}</p></div>
  {batteries(L, 9)}
  <p class="center" style="margin-top:30px"><a class="arrow" href="consoles.html">{'All consoles and details' if en else 'Tüm konsollar ve ayrıntılar'}</a></p>
</div></section>

<section class="sec"><div class="wrap">
  <div class="center"><p class="kicker rv">{'Gallery' if en else 'Galeri'}</p>
  <h2 class="big rv d1">{'Every panel in 8K' if en else 'Her panel 8K'}</h2>
  <p class="lead rv d2">{'Rendered by Rigo itself at 7680 × 4800 pixels, the real interface of version' if en else 'Rigo’nun kendisi tarafından 7680 × 4800 piksel çizildi; sürüm'} {SHOTS}{' with demo consoles. Click any picture, then click again to see every pixel.' if en else ' arayüzü, demo konsollarla. Bir resme tıklayın, her pikseli görmek için bir kez daha tıklayın.'}</p></div>
  {gallery(L)}
</div></section>

<section class="sec band"><div class="wrap cols2v">
  <div class="rv"><p class="kicker">Video</p><h2 class="big">{'See it in action' if en else 'Çalışırken izleyin'}</h2>
  <p>{'A short tour of mixer control, delay alignment and automix.' if en else 'Mikser kontrolü, delay hizalama ve otomikse kısa bir bakış.'}</p>
  <p><a class="arrow" href="videos.html">{'All videos' if en else 'Tüm videolar'}</a></p></div>
  <div class="rv d1">{video(*v)}</div>
</div></section>

<section class="sec"><div class="wrap cols2v">
  <div class="rv"><p class="kicker">{'Specifications' if en else 'Teknik özellikler'}</p><h2 class="big">{'Technical data' if en else 'Teknik veriler'}</h2></div>
  <div class="rv d1">{tech(L)}</div>
</div></section>

<section class="ctaband"><div class="wrap">
  <h2 class="rv">{'Ready for your next show' if en else 'Bir sonraki şovunuza hazır'}</h2>
  <p class="lead rv d1" style="margin:0 auto">{'Rigo runs on macOS, Windows, iPhone, iPad and Android. Try it with the demo consoles, no hardware needed.' if en else "Rigo macOS, Windows, iPhone, iPad ve Android'de çalışır. Demo konsollarla donanımsız deneyin."}</p>
  <p class="cta rv d2"><a class="btn" href="download.html">{down}{'Download Rigo' if en else "Rigo'yu indir"}</a> <a class="btn ghost" href="manual.html">{'Read the manual' if en else 'Kılavuzu okuyun'}</a></p>
</div></section>
"""

PRIVACY_DATE = {"en": "26 December 2026", "tr": "26 Aralık 2026"}
PRIVACY = {
"en": [
 ("Summary", "<p>Rigo Smart Console (\"Rigo\") is live-sound software for macOS, Windows, Android, iPhone and iPad. It works on your own device and your own local network. Rigo has no user accounts and contains no analytics tools. The free Android version shows ads from Google AdMob; buying Rigo Pro removes them. We do not collect or sell your personal data ourselves.</p>"),
 ("What Rigo does on your device", "<ul>"
  "<li><b>Console connection.</b> Rigo finds and controls mixing consoles on your local network (Ethernet or Wi-Fi). Commands and meter data travel only between your device and your console. They are not sent to us.</li>"
  "<li><b>Microphone.</b> Rigo uses the microphone only when you start a feature that listens to the room, such as feedback detection or measurement. The audio is analysed on your device in real time. Rigo does not record or store it and does not send it anywhere.</li>"
  "<li><b>Camera.</b> Rigo uses the camera only when you tap the camera button, to read the QR code of a monitor mix or of Rigo on a computer. The picture is read on your device; Rigo does not save it or send it anywhere.</li>"
  "<li><b>Remote control on your Wi-Fi.</b> If you turn on remote access, a phone or tablet on the same Wi-Fi can open Rigo with a PIN. This connection stays inside your local network.</li>"
  "<li><b>Saved data.</b> Shows, settings, the PIN, an optional licence key and a log file are stored only on your device. Uninstalling Rigo removes them from Android.</li>"
  "<li><b>Support report.</b> Rigo can create a support report (app version, device type, licence status and recent log lines) only when you ask for it. It stays on your device unless you choose to send it to us.</li>"
  "<li><b>Licence check.</b> A purchased licence key is checked over the internet with our store provider, Polar (polar.sh): the key, the name of your computer and its operating system are sent. Rigo repeats the check about once a day and keeps working offline for up to 30 days. Older RIGO keys are checked only on your device.</li><li><b>Updates on macOS and Windows.</b> Rigo asks GitHub regularly whether a new version exists and downloads it from there. The request contains no information about you; GitHub sees your IP address.</li><li><b>Purchases on Android.</b> Rigo Pro is bought through Google Play Billing. Google handles the payment; we receive only confirmation that the purchase is valid, not your payment details.</li><li><b>Ads on Android.</b> The free Android version shows banner ads from Google AdMob. To show and measure ads, Google may collect your device's advertising ID, approximate location from your IP address, and device and app interaction data, as described in Google's privacy policy (policies.google.com/privacy). You can reset or delete your advertising ID in your Android settings. Ads are turned off once Rigo Pro is purchased.</li><li><b>App Store versions (iPhone, iPad, Mac).</b> These versions show no ads, use no licence keys and do not contact Polar. Consoles are bought through Apple's In-App Purchase. Apple handles the payment; the app receives only confirmation that the purchase is valid, not your payment details. Updates come from the App Store. Microphone, camera and local network are used only as described above, after you allow them.</li>"
  "</ul>"),
 ("Android permissions", "<ul>"
  "<li><b>Network and Wi-Fi</b>: to find and control consoles on your local network and to stay connected to a console's own Wi-Fi.</li>"
  "<li><b>Microphone</b>: for the listening features above. You can deny it; console control still works.</li>"
  "<li><b>Camera</b>: only to read QR codes. You can deny it and type the address instead.</li>"
  "<li><b>Notifications and foreground service</b>: to show that Rigo is running and keep the console connection open while the screen is off.</li><li><b>Advertising ID</b>: used by Google AdMob in the free version to show ads.</li>"
  "</ul>"),
 ("Information you send us", "<p>If you contact us (for example by email to support@rigosmart.com) we receive what you choose to send, such as your message, your email address or a support report. We use it only to answer you and to fix problems, and we do not share it with anyone else.</p>"),
 ("This website", "<p>This website is hosted on GitHub Pages. GitHub may process technical data such as your IP address to deliver and protect the site; see GitHub's privacy statement. Video pages embed YouTube in privacy-enhanced mode (youtube-nocookie.com); YouTube may store data when you play a video. Downloads are served from GitHub. The site itself sets no cookies and uses no analytics.</p>"),
 ("Children", "<p>Rigo is a professional audio tool and is not directed at children under 13.</p>"),
 ("Changes", "<p>If this policy changes, we will update this page and its date.</p>"),
 ("Contact", "<p>Developed by Halil Altıkanat. For privacy questions, write to <a href=\"mailto:support@rigosmart.com\">support@rigosmart.com</a> or see the <a href=\"support.html\">Support page</a>.</p>"),
],
"tr": [
 ("Özet", "<p>Rigo Smart Console (\"Rigo\"), macOS, Windows, Android, iPhone ve iPad için canlı ses yazılımıdır. Kendi cihazınızda ve kendi yerel ağınızda çalışır. Rigo'da kullanıcı hesabı ve analiz aracı yoktur. Ücretsiz Android sürümü Google AdMob reklamları gösterir; Rigo Pro satın alındığında reklamlar kalkar. Kişisel verilerinizi kendimiz toplamıyor ve satmıyoruz.</p>"),
 ("Rigo cihazınızda ne yapar", "<ul>"
  "<li><b>Konsol bağlantısı.</b> Rigo yerel ağınızdaki (Ethernet veya Wi-Fi) mikser konsollarını bulur ve yönetir. Komutlar ve metre verileri yalnızca cihazınız ile konsolunuz arasında gider. Bize gönderilmez.</li>"
  "<li><b>Mikrofon.</b> Rigo mikrofonu yalnızca salonu dinleyen bir özelliği (feedback tespiti veya ölçüm gibi) siz başlattığınızda kullanır. Ses cihazınızda anlık olarak analiz edilir. Rigo sesi kaydetmez, saklamaz ve hiçbir yere göndermez.</li>"
  "<li><b>Kamera.</b> Rigo kamerayı yalnızca kamera düğmesine dokunduğunuzda, bir monitör miksinin veya bilgisayardaki Rigo'nun kare kodunu okumak için kullanır. Görüntü cihazınızda okunur; Rigo onu kaydetmez ve hiçbir yere göndermez.</li>"
  "<li><b>Wi-Fi üzerinden uzaktan kontrol.</b> Uzaktan erişimi açarsanız aynı Wi-Fi'daki bir telefon veya tablet Rigo'yu PIN ile açabilir. Bu bağlantı yerel ağınızın içinde kalır.</li>"
  "<li><b>Kaydedilen veriler.</b> Şovlar, ayarlar, PIN, isteğe bağlı lisans anahtarı ve kayıt (log) dosyası yalnızca cihazınızda saklanır. Android'de Rigo'yu kaldırdığınızda silinir.</li>"
  "<li><b>Destek raporu.</b> Rigo, yalnızca siz istediğinizde bir destek raporu (uygulama sürümü, cihaz türü, lisans durumu ve son log satırları) oluşturur. Siz bize göndermediğiniz sürece cihazınızda kalır.</li>"
  "<li><b>Lisans kontrolü.</b> Satın alınan lisans anahtarı, mağaza sağlayıcımız Polar (polar.sh) üzerinden internetle kontrol edilir: anahtar, bilgisayarınızın adı ve işletim sistemi gönderilir. Rigo kontrolü yaklaşık günde bir yineler ve internetsiz 30 güne kadar çalışır. Eski RIGO anahtarları yalnızca cihazınızda kontrol edilir.</li><li><b>macOS ve Windows'ta güncelleme.</b> Rigo yeni sürüm olup olmadığını düzenli olarak GitHub'a sorar ve yeni sürümü oradan indirir. İstekte sizinle ilgili bilgi yoktur; GitHub IP adresinizi görür.</li><li><b>Android'de satın alma.</b> Rigo Pro, Google Play Faturalandırma ile satın alınır. Ödemeyi Google yapar; biz yalnızca satın almanın geçerli olduğu bilgisini alırız, ödeme bilgilerinizi almayız.</li><li><b>Android'de reklamlar.</b> Ücretsiz Android sürümü Google AdMob banner reklamları gösterir. Reklam göstermek ve ölçmek için Google, cihazınızın reklam kimliğini, IP adresinizden yaklaşık konumunuzu ve cihaz ile uygulama etkileşim verilerini Google'ın gizlilik politikasında (policies.google.com/privacy) anlatıldığı şekilde toplayabilir. Reklam kimliğinizi Android ayarlarından sıfırlayabilir veya silebilirsiniz. Rigo Pro satın alındığında reklamlar kapanır.</li><li><b>App Store sürümleri (iPhone, iPad, Mac).</b> Bu sürümlerde reklam ve lisans anahtarı yoktur, Polar'a bağlanılmaz. Konsollar Apple Uygulama İçi Satın Alma ile alınır. Ödemeyi Apple yapar; uygulama yalnızca satın almanın geçerli olduğu bilgisini alır, ödeme bilgilerinizi almaz. Güncellemeler App Store'dan gelir. Mikrofon, kamera ve yerel ağ, siz izin verdikten sonra yalnızca yukarıda anlatıldığı gibi kullanılır.</li>"
  "</ul>"),
 ("Android izinleri", "<ul>"
  "<li><b>Ağ ve Wi-Fi</b>: yerel ağınızdaki konsolları bulmak, yönetmek ve konsolun kendi Wi-Fi'ına bağlı kalmak için.</li>"
  "<li><b>Mikrofon</b>: yukarıdaki dinleme özellikleri için. İzni vermeyebilirsiniz; konsol kontrolü yine çalışır.</li>"
  "<li><b>Kamera</b>: yalnızca kare kod okumak için. İzni vermeyip adresi elle yazabilirsiniz.</li>"
  "<li><b>Bildirimler ve ön plan hizmeti</b>: Rigo'nun çalıştığını göstermek ve ekran kapalıyken konsol bağlantısını açık tutmak için.</li><li><b>Reklam kimliği</b>: ücretsiz sürümde Google AdMob'un reklam göstermesi için kullanılır.</li>"
  "</ul>"),
 ("Bize gönderdiğiniz bilgiler", "<p>Bizimle iletişime geçerseniz (örneğin support@rigosmart.com adresine e-posta ile) göndermeyi seçtiğiniz bilgileri, yani mesajınızı, e-posta adresinizi veya destek raporunu alırız. Bunları yalnızca size yanıt vermek ve sorunları düzeltmek için kullanır, kimseyle paylaşmayız.</p>"),
 ("Bu web sitesi", "<p>Bu site GitHub Pages üzerinde barındırılır. GitHub, siteyi sunmak ve korumak için IP adresiniz gibi teknik verileri işleyebilir; ayrıntılar GitHub'ın gizlilik bildirimindedir. Video sayfaları YouTube'u gizlilik geliştirilmiş modda (youtube-nocookie.com) gösterir; bir videoyu oynattığınızda YouTube veri saklayabilir. İndirmeler GitHub üzerinden sunulur. Sitenin kendisi çerez kullanmaz ve analiz aracı içermez.</p>"),
 ("Çocuklar", "<p>Rigo profesyonel bir ses aracıdır ve 13 yaşından küçük çocuklara yönelik değildir.</p>"),
 ("Değişiklikler", "<p>Bu politika değişirse bu sayfayı ve tarihini güncelleriz.</p>"),
 ("İletişim", "<p>Geliştiren: Halil Altıkanat. Gizlilikle ilgili sorular için <a href=\"mailto:support@rigosmart.com\">support@rigosmart.com</a> adresine yazın veya <a href=\"support.html\">Destek sayfasına</a> bakın.</p>"),
]}


def privacy_body(L):
    en = L == 'en'
    secs = ''.join(f'<h2>{h}</h2>{b}' for h, b in PRIVACY[L])
    return f"""
<section class=\"intro\"><div class=\"wrap\">
  <p class=\"kicker\">{'Privacy' if en else 'Gizlilik'}</p>
  <h1>{'Privacy policy' if en else 'Gizlilik politikası'}</h1>
  <p>{('Last updated: ' if en else 'Son güncelleme: ') + PRIVACY_DATE[L]}</p>
</div></section>
<section class=\"sec policy\" style=\"padding-top:0\"><div class=\"wrap\" style=\"max-width:820px\">{secs}</div></section>"""

def pages(L):
    en = L == "en"
    P = {}
    P["index"] = (T[L]["title"], home(L))

    more = "".join(f'<div class="card rv d{i % 4}"><h3>{h}</h3><p>{t}</p></div>' for i, (h, t) in enumerate(MORE[L]))
    P["features"] = ("Features · Rigo" if en else "Özellikler · Rigo", f"""
<section class="intro"><div class="wrap">
  <p class="kicker">{'Features' if en else 'Özellikler'} · {'Version' if en else 'Sürüm'} {VERSION}</p>
  <h1>{'Smart tools for live sound' if en else 'Canlı ses için akıllı araçlar'}</h1>
  <p>{'Rigo connects to your console over the network and adds the tools a sound engineer reaches for at every show, in the order a show runs: preparing, line check, system tuning, mixing and working from anywhere in the room.' if en else 'Rigo konsolunuza ağ üzerinden bağlanır ve ses teknisyeninin her şovda uzandığı araçları şovun akış sırasıyla ekler: hazırlık, line check, sistem ayarı, miks ve salonun her yerinden çalışma.'}</p>
</div></section>
{chapters(L)}
{devices(L)}
<section class="sec band"><div class="wrap">
  <div class="center"><h2 class="big rv">{'More tools' if en else 'Diğer araçlar'}</h2></div>
  <div class="grid4" style="margin-top:44px">{more}</div>
</div></section>
<section class="sec"><div class="wrap">
  <div class="center"><p class="kicker rv">{'Gallery' if en else 'Galeri'}</p><h2 class="big rv d1">{'Every panel in 8K' if en else 'Her panel 8K'}</h2></div>
  {gallery(L)}
</div></section>""")

    head = ("<tr><th>Console</th><th>Connection</th><th>Rigo functions</th></tr>" if en
            else "<tr><th>Konsol</th><th>Bağlantı</th><th>Rigo işlevleri</th></tr>")
    loc = (lambda c: c) if en else (lambda c: c.replace(" series", " serisi"))
    rows = "".join(f"<tr><td><b>{loc(c if en else tr_names(c))}</b></td><td>{conn}</td><td>{fe if en else ft}</td></tr>" for c, conn, fe, ft in CONSOLES)
    keys = ", ".join((a if en else b) for _, a, b in SUPPORT_KEYS)
    pick = shot("console-catalog", "Rigo console picker with brands", "Choose your console" if en else "Konsolunuzu seçin") if avail("console-catalog") else ""
    P["consoles"] = ("Consoles · Rigo" if en else "Konsollar · Rigo", f"""
<section class="intro"><div class="wrap">
  <p class="kicker">{'Consoles' if en else 'Konsollar'}</p>
  <h1>{'Works with the desks you use' if en else 'Kullandığınız masalarla çalışır'}</h1>
  <p>{'Rigo talks to each console over its own network control protocol. Connect by cable or through a Wi-Fi access point, scan the network and the desk appears in Rigo, or let Smart Console find it for you.' if en else 'Rigo her konsolla kendi ağ kontrol protokolü üzerinden konuşur. Kabloyla veya Wi-Fi erişim noktasıyla bağlanın, ağı tarayın; masa Rigo’da görünür ya da Smart Console onu sizin için bulur.'}</p>
</div></section>
<section class="sec" style="padding-top:0"><div class="wrap">
  <h2 class="rv">{'Support level per family' if en else 'Aile başına destek seviyesi'}</h2>
  <p class="rv" style="max-width:820px">{'The bar shows how many of Rigo’s twelve function groups work on that family today, from Rigo’s own support table (a function that works in part counts as half): ' if en else 'Çubuk, Rigo’nun on iki işlev grubundan kaçının o ailede bugün çalıştığını gösterir; değerler Rigo’nun kendi destek tablosundan alınır (kısmen çalışan işlev yarım sayılır): '}{keys}. {'Behringer and Midas are free in every edition; the other families open with Rigo Pro.' if en else 'Behringer ve Midas her sürümde ücretsizdir; diğer aileler Rigo Pro ile açılır.'}</p>
  {batteries(L)}
</div></section>
<section class="sec tight"><div class="wrap">
  <div class="rv">{pick}</div>
</div></section>
<section class="sec" style="padding-top:20px"><div class="wrap">
  <h2 class="rv">{'Every model and protocol' if en else 'Tüm modeller ve protokoller'}</h2>
  <div class="tscroll rv"><table>{head}{rows}</table></div>
  <p class="small" style="margin-top:16px">{'Available functions can differ by console model and firmware. New controls are tested with simulated desks first; models marked * have not been tried on the real device yet. Check names, faders and meters on a muted system before a show.' if en else 'Kullanılabilen işlevler konsol modeline ve firmware sürümüne göre değişebilir. Yeni kontroller önce simüle masalarla denenir; * işaretli modeller gerçek cihazda henüz denenmedi. Konserden önce isimleri, faderleri ve metreleri sesi kapalı bir sistemde kontrol edin.'}</p>
</div></section>""")


    steps = ([("Download", "Pick your platform below."), ("Install", "macOS: drag to Applications. Windows: run the installer."),
              ("Connect", "Join the console's network and press Scan, or try the demo consoles first.")] if en else
             [("İndirin", "Aşağıdan platformunuzu seçin."), ("Kurun", "macOS: Uygulamalar'a sürükleyin. Windows: kurulumu çalıştırın."),
              ("Bağlanın", "Konsolun ağına katılın ve Tara'ya basın ya da önce demo konsolları deneyin.")])
    st = "".join(f'<div><span class="n">{i + 1}</span><h3>{a}</h3><p>{b}</p></div>' for i, (a, b) in enumerate(steps))
    P["download"] = ("Download · Rigo" if en else "İndir · Rigo", f"""
<section class="intro"><div class="wrap">
  <p class="kicker">{'Download' if en else 'İndir'} · {'Version' if en else 'Sürüm'} {VERSION}</p>
  <h1>{'Get Rigo' if en else "Rigo'yu edinin"}</h1>
  <p>{'Rigo runs on a Mac or a Windows computer, on Android, and as an App Store app on iPhone, iPad and Mac. Any phone or tablet can also open Rigo from a computer as a remote screen.' if en else "Rigo Mac veya Windows bilgisayarda, Android'de ve App Store uygulaması olarak iPhone, iPad ve Mac'te çalışır. Her telefon ve tablet bilgisayardaki Rigo'yu uzaktan ekran olarak da açabilir."}</p>
</div></section>
<section class="sec" style="padding-top:0"><div class="wrap">
  {download_cards(L)}
  <p class="small" style="margin-top:18px">{'PDF manuals' if en else 'PDF kılavuzlar'}: {pdf_links()}</p>
</div></section>
<section class="sec tight"><div class="wrap">
  <h2 class="big">{'Free and Pro' if en else 'Ücretsiz ve Pro'}</h2>
  <div style="margin-top:30px">{buy(L)}</div>
</div></section>
<section class="sec band"><div class="wrap">
  <h2 class="big">{'Up and running in three steps' if en else 'Üç adımda hazır'}</h2>
  <div class="steps">{st}</div>
  <p class="small" style="margin-top:22px">{'macOS: Rigo is signed with an Apple Developer ID and checked by Apple. Drag it to Applications and open it; macOS asks once whether to open an app from the internet. Rigo needs the free Python 3; if it is missing, Rigo offers to install it. Apple silicon Macs need macOS 11 or later, Intel Macs macOS 10.13 or later; on macOS 10.13 and 10.14 install Python 3 from python.org.' if en else 'macOS: Rigo, Apple Developer ID ile imzalıdır ve Apple tarafından denetlenmiştir. Uygulamalar klasörüne sürükleyip açın; macOS yalnızca bir kez internetten indirilen uygulamayı açmak isteyip istemediğinizi sorar. Rigo ücretsiz Python 3 ister; yoksa kurmayı kendisi önerir. Apple silikon Mac’lerde macOS 11, Intel Mac’lerde macOS 10.13 veya üstü gerekir; macOS 10.13 ve 10.14’te Python 3’ü python.org’dan kurun.'}</p>
  <p class="small" style="margin-top:22px">{'Windows may show "Windows protected your PC": choose More info, then Run anyway. If the firewall asks, allow Rigo on private networks so it can reach the console.' if en else 'Windows "Bilgisayarınız korundu" derse: Ek bilgi, sonra Yine de çalıştır. Güvenlik duvarı sorarsa Rigo’ya özel ağlarda izin verin; konsola erişmesi için gereklidir.'}</p>
</div></section>""")

    if en:
        man = [("Getting started", "<ol><li>Connect the computer to the same network as the console, by cable or through a Wi-Fi access point.</li><li>Open Rigo and press <b>+</b>. Choose <b>Scan network</b> to find the console, <b>Connect</b> to enter its IP address, or <b>Demo consoles</b> to try Rigo without hardware.</li><li>Each connected console appears at the top. Click one to make it active.</li><li>Turn <b>Write</b> on when you want changes to reach the console.</li></ol>"),
               ("Console view", "<ul><li>Choose a layer on the left: Input 1-16, Input 17-32, Aux In, Bus, Matrix, DCA or FX Rack.</li><li>GT, CMP, EQ and INS show each channel's processing; SEL opens the channel.</li><li>Undo / History steps back any change Rigo made.</li></ul>"),
               ("Remote control", "<ul><li>Press <b>iPad · Android</b>. Scan the QR code with a phone or tablet on the same Wi-Fi.</li><li>The session is protected by a PIN. A second QR code opens wireless alignment directly.</li><li>Android: install the Rigo app and enter the address Rigo shows. iPad and iPhone: open the link in Safari, then Add to Home Screen, or use the Rigo app from the App Store once it is approved.</li></ul>"),
               ("Smart tools", "<ul><li><b>Monitor Delay</b>: set every output by hand, from distance, or with pink noise and auto measure.</li><li><b>Stage Mix</b>: channels drawn as instruments on the stage, with group faders.</li><li><b>Automix</b>: gain sharing for speech mics, with priority and linked pairs.</li><li><b>Line Check</b>: peak hold, clip and weak flags, suggested trim.</li><li><b>Ring-Out</b>: automatic monitor ring-out with notches and a safety margin.</li><li><b>Measure</b>: audio devices, latency calibration and distance reference.</li><li><b>DAW · Record</b> and <b>Show · Rider · Patch</b>: multitrack recording and show files.</li></ul>"),
               ("Diagnose, Align, Feedback", "<ul><li>The Diagnose tab on the right shows the health score and every warning.</li><li>Align computes tower delay from distance and temperature and applies it per output.</li><li>Feedback listens with the computer's microphone and can write notches automatically.</li></ul>"),
               ("Troubleshooting", "<ul><li>No console found: check the network, then connect by IP address.</li><li>Controls do nothing: check that Write is on.</li><li>Phone cannot connect: phone and computer must be on the same Wi-Fi; on Windows allow Rigo on private networks.</li></ul>")]
        intro = "The essentials on one page. The full PDF manual is available in English, Turkish, Spanish and Chinese."
        h1 = "User manual"; pdf = "Download the PDF manuals"
    else:
        man = [("Başlarken", "<ol><li>Bilgisayarı konsolla aynı ağa bağlayın; kabloyla veya Wi-Fi erişim noktasıyla.</li><li>Rigo'yu açın ve <b>+</b>'ya basın. Konsolu bulmak için <b>Scan network</b>, IP adresini girmek için <b>Connect</b>, donanımsız denemek için <b>Demo consoles</b>.</li><li>Bağlanan her konsol üstte görünür. Etkinleştirmek için birine tıklayın.</li><li>Değişikliklerin konsola gitmesini istediğinizde <b>Write</b>'ı açın.</li></ol>"),
               ("Konsol görünümü", "<ul><li>Soldan katman seçin: Input 1-16, Input 17-32, Aux In, Bus, Matrix, DCA veya FX Rack.</li><li>GT, CMP, EQ ve INS her kanalın işlemesini gösterir; SEL kanalı açar.</li><li>Undo / History, Rigo'nun yaptığı her değişikliği geri alır.</li></ul>"),
               ("Uzaktan kontrol", "<ul><li><b>iPad · Android</b>'e basın. Aynı Wi-Fi'daki telefon veya tabletle QR kodu okutun.</li><li>Oturum PIN ile korunur. İkinci QR kod doğrudan kablosuz hizalamayı açar.</li><li>Android: Rigo uygulamasını kurun ve Rigo'nun gösterdiği adresi girin. iPad ve iPhone: bağlantıyı Safari'de açın, sonra Ana Ekrana Ekle; ya da onaylanınca App Store'daki Rigo uygulamasını kullanın.</li></ul>"),
               ("Akıllı araçlar", "<ul><li><b>Monitor Delay</b>: her çıkışı elle, mesafeden veya pink noise ve otomatik ölçümle ayarlayın.</li><li><b>Stage Mix</b>: kanallar sahnede enstrüman olarak, grup fader'larıyla.</li><li><b>Automix</b>: konuşma mikrofonları için kazanç paylaşımı, öncelik ve bağlı çiftler.</li><li><b>Line Check</b>: tepe tutma, clip ve zayıf sinyal uyarısı, trim önerisi.</li><li><b>Ring-Out</b>: notch ve güvenlik payıyla otomatik monitör ring-out.</li><li><b>Measure</b>: ses cihazları, gecikme kalibrasyonu ve mesafe referansı.</li><li><b>DAW · Record</b> ve <b>Show · Rider · Patch</b>: çok kanallı kayıt ve şov dosyaları.</li></ul>"),
               ("Diagnose, Align, Feedback", "<ul><li>Sağdaki Diagnose sekmesi sağlık puanını ve tüm uyarıları gösterir.</li><li>Align, mesafe ve sıcaklıktan kule gecikmesini hesaplar ve çıkış bazında uygular.</li><li>Feedback, bilgisayarın mikrofonuyla dinler ve notch'ları otomatik yazabilir.</li></ul>"),
               ("Sorun giderme", "<ul><li>Konsol bulunamıyor: ağı kontrol edin, sonra IP adresiyle bağlanın.</li><li>Kontroller çalışmıyor: Write'ın açık olduğunu kontrol edin.</li><li>Telefon bağlanmıyor: telefon ve bilgisayar aynı Wi-Fi'da olmalı; Windows'ta Rigo'ya özel ağlarda izin verin.</li></ul>")]
        intro = "Temel bilgiler tek sayfada. Tam PDF kılavuz İngilizce, Türkçe, İspanyolca ve Çince olarak mevcut."
        h1 = "Kullanım kılavuzu"; pdf = "PDF kılavuzları indirin"
    toc = "".join(f'<li><a href="#c{i + 1}">{h}</a></li>' for i, (h, _) in enumerate(man))
    body = "".join(f'<div class="chap" id="c{i + 1}"><h2>{i + 1}. {h}</h2>{b}</div>' for i, (h, b) in enumerate(man))
    P["manual"] = ("Manual · Rigo" if en else "Kılavuz · Rigo", f"""
<section class="intro"><div class="wrap">
  <p class="kicker">{'Manual' if en else 'Kılavuz'}</p>
  <h1>{h1}</h1>
  <p>{intro}</p>
  <p class="cta"><a class="btn" href="{DL}{PDFS[0 if en else 1][1]}">{pdf}</a></p>
  <p class="small">{'Other languages' if en else 'Diğer diller'}: {pdf_links()}</p>
  <ol class="toc">{toc}</ol>
</div></section>
<section class="sec" style="padding-top:0"><div class="wrap narrow">{body}</div></section>""")

    faq = ([("Which consoles does Rigo work with?", 'More than 150 models from Behringer, Midas, Yamaha, Allen &amp; Heath, DiGiCo, Soundcraft Ui, PreSonus, Mackie, MOTU, RME, RCF and others. Some are not yet tried on the real device. See the <a href="consoles.html">console list</a>.'),
            ("Does Rigo replace the console?", "No. The console keeps running the audio; Rigo is a second, smarter control surface that sends changes over the network."),
            ("Do I need the internet at a show?", "No. Rigo, the console and your phone only need the same local network."),
            ("Can I try Rigo without a console?", "Yes. Press + and choose Demo consoles to work with simulated desks.")] if en else
           [("Rigo hangi konsollarla çalışır?", 'Behringer, Midas, Yamaha, Allen &amp; Heath, DiGiCo, Soundcraft Ui, PreSonus, Mackie, MOTU, RME, RCF ve diğerlerinden 150\'den fazla model. Bir kısmı gerçek cihazda henüz denenmedi. <a href="consoles.html">Konsol listesine</a> bakın.'),
            ("Rigo konsolun yerini alır mı?", "Hayır. Ses işlemeyi konsol yapar; Rigo değişiklikleri ağ üzerinden gönderen ikinci, akıllı bir kontrol yüzeyidir."),
            ("Şovda internet gerekir mi?", "Hayır. Rigo, konsol ve telefonunuzun aynı yerel ağda olması yeterli."),
            ("Konsol olmadan deneyebilir miyim?", "Evet. + düğmesine basıp Demo consoles'u seçin; simüle masalarla çalışın.")])
    fq = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in faq)
    order = sorted(VIDEOS, key=lambda x: (x[1] != L, x[1] != "en"))
    vids = "".join(f'<div>{video(v, t, LANGNAME[L][lg])}</div>' for v, lg, t in order)
    P["videos"] = ("Videos · Rigo" if en else "Videolar · Rigo", f"""
<section class="intro"><div class="wrap">
  <p class="kicker">{'Videos' if en else 'Videolar'}</p>
  <h1>{'See Rigo at work' if en else "Rigo'yu çalışırken izleyin"}</h1>
  <p>{'Overview videos from the Rigo YouTube channel: mixer control, delay alignment and automix.' if en else "Rigo YouTube kanalındaki tanıtım videoları: mikser kontrolü, delay hizalama ve otomiks."}</p>
</div></section>
<section class="sec" style="padding-top:0"><div class="wrap">
  <div class="vgrid">{vids}</div>
  <p style="margin-top:24px"><a class="arrow" href="{CHANNEL}">{'Rigo on YouTube' if en else "YouTube'da Rigo"}</a></p>
</div></section>""")
    P["support"] = ("Support · Rigo" if en else "Destek · Rigo", f"""
<section class="intro"><div class="wrap">
  <p class="kicker">{'Support' if en else 'Destek'}</p>
  <h1>{'How can we help?' if en else 'Nasıl yardımcı olabiliriz?'}</h1>
  <p>{'Answers to common questions, and how to reach us about a console or a feature.' if en else 'Sık sorulan soruların yanıtları ve bir konsol veya özellik için bize nasıl ulaşacağınız.'}</p>
</div></section>
<section class="sec" style="padding-top:0"><div class="wrap cols2">
  <div><h2>{'Common questions' if en else 'Sık sorulanlar'}</h2>{fq}</div>
  <div><h2>{'Contact' if en else 'İletişim'}</h2>
    <p>{'Write to us with the console model, its firmware version and the Rigo version.' if en else "Konsol modelini, firmware sürümünü ve Rigo sürümünü yazarak bize ulaşın."}</p>
    <p class="mails">{'Support' if en else 'Destek'}: {ml('support')}<br>{'General questions' if en else 'Genel sorular'}: {ml('info')}<br>{'Business and partnerships' if en else 'İş birlikleri'}: {ml('business')}<br>{'Marketing and press' if en else 'Pazarlama ve basın'}: {ml('marketing')}</p>
    <p>{'Developed by Halil Altıkanat.' if en else 'Geliştiren: Halil Altıkanat.'}</p>
    <p><a class="btn" href="mailto:{MAIL['support']}">{'Email support' if en else 'Destek ekibine yazın'}</a></p>
    <h2 style="margin-top:32px">{'Developer' if en else 'Geliştirici'}</h2>
    <p>{'Rigo is developed by Halil Altıkanat, music producer and sound engineer with over 15 years in studio mixing, live FOH and monitor mixing and broadcast audio.' if en else "Rigo'yu, stüdyo miksi, canlı FOH ve monitör miksi ile yayın sesinde 15 yılı aşkın deneyime sahip müzik prodüktörü ve ses mühendisi Halil Altıkanat geliştiriyor."}</p>
  </div>
</div></section>""")
    P["privacy"] = ("Privacy policy · Rigo" if en else "Gizlilik politikası · Rigo", privacy_body(L))
    return P

def fn(L, key):
    return f"{key}.html" if L == "en" else f"{key}-tr.html"

def page(L, key, title, body):
    en = L == "en"
    if L == "tr":
        for k in ["index", "features", "consoles", "download", "videos", "manual", "support", "privacy"]:
            body = body.replace(f'href="{k}.html"', f'href="{fn("tr", k)}"')
    other = fn("tr" if en else "en", key)
    on = ' class="on"'
    nav = "".join(f'<a href="{fn(L, k)}"{on if k == key else ""}>{n[L]}</a>' for k, n in NAV)
    lang = ('<b>EN</b><a href="%s" hreflang="tr">TR</a>' % other) if en else ('<a href="%s" hreflang="en">EN</a><b>TR</b>' % other)
    dl = "Download" if en else "İndir"
    fcol = lambda h, items: f'<div><h4>{h}</h4>' + "".join(f'<a href="{u}">{t}</a>' for t, u in items) + "</div>"
    foot = (fcol("Product" if en else "Ürün", [(NAV[1][1][L], fn(L, "features")), (NAV[2][1][L], fn(L, "consoles")), (dl, fn(L, "download"))]) +
            fcol("Resources" if en else "Kaynaklar", [(NAV[4][1][L], fn(L, "manual")), (NAV[3][1][L], fn(L, "videos")), (NAV[5][1][L], fn(L, "support")), ("Privacy" if en else "Gizlilik", fn(L, "privacy")), ("Terms" if en else "Şartlar", fn(L, "terms"))]) +
            fcol("Contact" if en else "İletişim", [(MAIL[k], "mailto:" + MAIL[k]) for k in ("support", "info", "business", "marketing")]) +
            fcol("Follow" if en else "Takip", [("YouTube", CHANNEL), ("LinkedIn", LINKEDIN)]))
    return f"""<!doctype html>
<html lang="{L}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="theme-color" content="#06080b">
<title>{title}</title>
{seo_head(L, key, title)}
<link rel="icon" href="icon.svg?v=2" type="image/svg+xml">
<link rel="stylesheet" href="site.css?v=12">
<script src="site.js?v=11" defer></script>
</head>
<body>
<header class="top"><div class="wrap">
  {brand(L)}
  <nav class="nav">{nav}</nav>
  <div class="lang">{lang}</div>
  <a class="btn sm" href="{fn(L, 'download')}">{dl}</a>
  <button class="burger" type="button" aria-label="{'Menu' if en else 'Menü'}"><span></span><span></span><span></span></button>
</div></header>
<main>{body}
</main>
<footer class="foot"><div class="wrap">
  <div class="fbrand">{brand(L)}<p>{'Smart console control for live sound.' if en else 'Canlı ses için akıllı konsol kontrolü.'}</p></div>
  <div class="fcols">{foot}</div>
</div>
<div class="wrap fline"><span>{T[L]['foot_dev']} © {YEAR}</span></div></footer>
</body>
</html>
"""

def main():
    for L in ("en", "tr"):
        for key, (title, body) in pages(L).items():
            with open(os.path.join(ROOT, fn(L, key)), "w", encoding="utf-8") as f:
                f.write(page(L, key, title, body))
    # terms*.html are written by hand: only their <head> SEO tags are refreshed here.
    head_re = re.compile(r'<meta name="description".*?(?=<link rel="icon")', re.S)
    for L in ("en", "tr"):
        path = os.path.join(ROOT, fn(L, "terms"))
        if os.path.exists(path):
            src = open(path, encoding="utf-8").read()
            title = re.search(r"<title>(.*?)</title>", src).group(1)
            src = head_re.sub(lambda m: seo_head(L, "terms", html.unescape(title)) + "\n", src, count=1)
            with open(path, "w", encoding="utf-8") as f:
                f.write(src)
    # robots.txt and sitemap.xml (with hreflang pairs) for Google.
    keys = list(pages("en").keys()) + ["terms"]
    with open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
    urls = []
    for key in keys:
        for L in ("en", "tr"):
            alts = "".join(f'\n    <xhtml:link rel="alternate" hreflang="{h}" href="{page_url(a, key)}"/>'
                           for h, a in (("en", "en"), ("tr", "tr"), ("x-default", "en")))
            pr = "1.0" if key == "index" else ("0.8" if key in ("features", "download", "consoles") else "0.5")
            urls.append(f"  <url>\n    <loc>{page_url(L, key)}</loc>\n    <lastmod>{UPDATED}</lastmod>\n    <priority>{pr}</priority>{alts}\n  </url>")
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
                + "\n".join(urls) + "\n</urlset>\n")
    print("built", ROOT)

if __name__ == "__main__":
    main()

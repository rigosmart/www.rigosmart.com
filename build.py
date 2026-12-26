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
VERSION = "0.9.3"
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
UPDATED = "2026-12-26"               # lastmod date written into sitemap.xml

# One description per page (Google shows it under the title in search results).
DESC = {
 "index":    {"en": "Rigo Smart Console controls digital mixing consoles from Mac, Windows, iPad and Android: delay tower alignment, feedback suppression, automix, line check and Smart StageMix.",
              "tr": "Rigo Smart Console, dijital mikser konsollarını Mac, Windows, iPad ve Android'den yönetir: delay kulesi hizalama, feedback kesme, otomiks, line check ve Smart StageMix."},
 "features": {"en": "Rigo features for live sound: delay tower alignment, automatic feedback notches, gate, compressor and EQ per channel, automix, line check, system health and remote control from a phone.",
              "tr": "Canlı ses için Rigo özellikleri: delay kulesi hizalama, otomatik feedback notch, kanal başına gate, kompresör ve EQ, otomiks, line check, sistem sağlığı ve telefondan uzaktan kontrol."},
 "consoles": {"en": "More than 130 mixer models in Rigo: Behringer, Midas, Yamaha, Allen & Heath, DiGiCo, Soundcraft Ui, PreSonus, Mackie, MOTU, RME, RCF, Roland, Lawo, HM Audio and Waves LV1.",
              "tr": "Rigo'da 130'dan fazla mikser modeli: Behringer, Midas, Yamaha, Allen & Heath, DiGiCo, Soundcraft Ui, PreSonus, Mackie, MOTU, RME, RCF, Roland, Lawo, HM Audio ve Waves LV1."},
 "download": {"en": "Download Rigo Smart Console for macOS and Windows (installer or portable), get the Android app on Google Play, and use iPad or iPhone as a remote screen. PDF manuals included.",
              "tr": "Rigo Smart Console'u macOS ve Windows (kurulum ya da taşınabilir) için indirin, Android uygulamasını Google Play'den alın, iPad veya iPhone'u uzak ekran olarak kullanın. PDF kılavuzlar dahil."},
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
           f'<meta property="og:image" content="{SITE}/shot-console.jpg">',
           f'<meta property="og:locale" content="{"en_US" if L == "en" else "tr_TR"}">',
           '<meta name="twitter:card" content="summary_large_image">']
    if key == "index":
        import json
        ld = {"@context": "https://schema.org", "@type": "SoftwareApplication",
              "name": "Rigo Smart Console", "url": page_url(L, key),
              "applicationCategory": "MultimediaApplication",
              "operatingSystem": "macOS, Windows, Android",
              "description": DESC["index"][L], "image": f"{SITE}/shot-console.jpg",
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

def dims(img):
    """Width and height of a JPEG in this folder, so every <img> keeps its real proportions."""
    with open(os.path.join(ROOT, img), "rb") as f:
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
    return 1600, 900

def shot(img, alt, cls="fimg", lazy=True):
    """A screenshot shown inside an app window frame."""
    w, h = dims(img)
    ld = ' loading="lazy"' if lazy else ""
    return (f'<figure class="{cls} win"><div class="wbar"><i></i><i></i><i></i><span>Rigo Smart Console</span></div>'
            f'<img src="{img}" alt="{html.escape(alt)}"{ld} width="{w}" height="{h}"></figure>')

def feat_row(n, img, alt, title, text, flip):
    w, h = dims(img)
    if w / h > 1.6:
        return f"""<section class="feat wide"><div class="wrap">
  <div class="ftext"><p class="num">{n:02d}</p><h2>{title}</h2><p>{text}</p></div>
  {shot(img, alt)}
</div></section>"""
    return f"""<section class="feat{' flip' if flip else ''}"><div class="wrap">
  <div class="ftext"><p class="num">{n:02d}</p><h2>{title}</h2><p>{text}</p></div>
  {shot(img, alt)}
</div></section>"""

def phone(img, alt, cap=""):
    c = f"<figcaption>{cap}</figcaption>" if cap else ""
    return f'<figure class="phone"><div class="pframe"><img src="{img}" alt="{alt}" loading="lazy" width="{dims(img)[0]}" height="{dims(img)[1]}"></div>{c}</figure>'

CONSOLES = [
    # (console, connection, Rigo functions EN, TR)
    ("Behringer X32 family, Midas M32 family", "Ethernet · OSC", "Mixer, EQ and dynamics, sends, effects, delay, scenes, meters", "Mikser, EQ ve dinamik, send'ler, efektler, delay, sahneler, metreler"),
    ("Behringer WING, WING Compact, WING Rack", "Ethernet · OSC", "Mixer, EQ and dynamics, sends, effects, delay, meters", "Mikser, EQ ve dinamik, send'ler, efektler, delay, metreler"),
    ("Behringer X Air, Midas MR", "Ethernet / Wi-Fi · OSC", "Mixer, EQ and dynamics, sends, effects, meters", "Mikser, EQ ve dinamik, send'ler, efektler, metreler"),
    ("Yamaha CL, QL, TF, DM3, DM7, Rivage PM", "Ethernet", "Mixer, sends, scenes, meters; Rigo asks the desk which other functions it offers", "Mikser, send'ler, sahneler, metreler; Rigo konsola başka hangi işlevleri sunduğunu sorar"),
    ("Allen & Heath dLive, Avantis, SQ, Qu, GLD *, CQ *, iLive *", "Ethernet", "Mixer, sends and the functions the maker opens to the network", "Mikser, send'ler ve üreticinin ağa açtığı işlevler"),
    ("Allen & Heath AHM-16, AHM-32, AHM-64 *", "Ethernet", "Levels, mutes, zone sends, preamps, presets; no meters", "Seviyeler, mute, zone send'leri, preamp, preset; metre yok"),
    ("DiGiCo SD, Quantum and S series", "Ethernet · OSC", "Mixer, sends and snapshots; no meters", "Mikser, send'ler ve snapshot; metre yok"),
    ("Soundcraft Ui12, Ui16, Ui24R", "Ethernet / Wi-Fi", "Mixer, EQ and dynamics, sends, effects, meters", "Mikser, EQ ve dinamik, send'ler, efektler, metreler"),
    ("PreSonus StudioLive III *", "Ethernet", "Mixer, EQ and dynamics, sends", "Mikser, EQ ve dinamik, send'ler"),
    ("Mackie DL16S, DL32S, DL32R *", "Ethernet / Wi-Fi", "Channels and sends; output faders are read only", "Kanallar ve send'ler; çıkış faderleri yalnızca okunur"),
    ("MOTU AVB interfaces (14 models) *", "Ethernet", "Mixer, EQ and dynamics, sends; no meters", "Mikser, EQ ve dinamik, send'ler; metre yok"),
    ("RME with TotalMix FX 2.1 or later *", "Network · Global OSC", "Mixer, sends, meters", "Mikser, send'ler, metreler"),
    ("RCF M 18, M 20X *", "Wi-Fi / Ethernet", "Mixer, EQ and dynamics, sends, meters", "Mikser, EQ ve dinamik, send'ler, metreler"),
    ("Roland M-5000, M-200i and M series *", "Ethernet / RS-232C", "Functions in the maker's document", "Üreticinin belgesindeki işlevler"),
    ("Lawo mc² series *", "Ethernet · Ember+", "Mixer functions the desk publishes", "Konsolun yayımladığı mikser işlevleri"),
    ("HM Audio DM16, DM32, DM64 Pro", "Ethernet / Wi-Fi", "Faders, mutes, solo and meters; other functions are taught on your desk", "Fader, mute, solo ve metreler; diğer işlevler sizin masanızda öğretilir"),
    ("Waves LV1, SuperRack", "Ethernet", "LV1: mixer and sends. SuperRack: navigation and snapshots", "LV1: mikser ve send'ler. SuperRack: gezinme ve snapshot"),
    ("Smart Console", "Ethernet / Wi-Fi", "Searches the network and connects to the desk it recognises", "Ağı tarar ve tanıdığı masaya bağlanır"),
]

def tr_names(c):
    for a, b in [('X32 family', 'X32 ailesi'), ('M32 family', 'M32 ailesi'), ('AVB interfaces (14 models)', 'AVB ses kartları (14 model)'), ('RME with TotalMix FX 2.1 or later', 'RME, TotalMix FX 2.1 ve üstü ile'), ('Quantum and S series', 'Quantum ve S serisi'), ('M-200i and M series', 'M-200i ve M serisi')]:
        c = c.replace(a, b)
    return c

T = {
 "en": {"title": "Rigo Smart Console · Live sound console control",
        "desc": "Rigo Smart Console controls digital mixing consoles from Mac, Windows, iPad and Android: delay tower alignment, feedback suppression, automix, line check and Smart StageMix.",
        "foot_dev": f"Developed by {DEV}."},
 "tr": {"title": "Rigo Smart Console · Canlı ses konsol kontrolü",
        "desc": "Rigo Smart Console, dijital mikser konsollarını Mac, Windows, iPad ve Android'den yönetir: delay kulesi hizalama, feedback kesme, otomiks, line check ve Smart StageMix.",
        "foot_dev": f"Geliştiren: {DEV}."},
}

FEATURES = [
  # (image, alt, EN title, EN text, TR title, TR text)
  ("shot-console.jpg", "Rigo console view with three consoles connected",
   "One surface for every console",
   "Faders, mute, gate, compressor, EQ and insert status for every channel, with Input, Aux, Bus, Matrix and DCA layers. Connect several consoles at once and switch between them with one tap. Write mode decides when changes go to the desk: the red REC button in the header turns it on and off, so you can prepare a show without touching the live mix.",
   "Her konsol için tek yüzey",
   "Her kanal için fader, mute, gate, kompresör, EQ ve insert durumu; Input, Aux, Bus, Matrix ve DCA katmanları. Aynı anda birden fazla konsola bağlanın, tek dokunuşla aralarında geçin. Değişikliklerin masaya ne zaman gideceğine Write modu karar verir; üst paneldeki kırmızı REC tuşu onu açıp kapatır, böylece canlı mikse dokunmadan şov hazırlayabilirsiniz."),
  ("shot-compeq.jpg", "Rigo channel processing with gate, compressor and EQ",
   "Gate, compressor and EQ on every channel",
   "Open a channel to see its preamp, gate, compressor and 4-band parametric EQ, each with a live curve. Rigo Smart suggests a starting EQ and compression for the instrument on that channel, and one button applies it. When a value moves, it moves on the console, the computer and the phone together.",
   "Her kanalda gate, kompresör ve EQ",
   "Bir kanalı açın: preamp, gate, kompresör ve 4 bantlı parametrik EQ canlı eğrileriyle karşınızda. Rigo Smart, o kanaldaki enstrüman için başlangıç EQ ve kompresyon ayarı önerir, tek tuşla uygulanır. Bir değer değiştiğinde konsolda, bilgisayarda ve telefonda birlikte değişir."),
  ("shot-align.jpg", "Rigo delay tower alignment panel",
   "Delay tower alignment",
   "Enter the distance to the tower and the air temperature. Rigo computes the speed of sound, adds a Haas offset and writes the delay to the chosen output: Out 1-16 on X32, Matrix or Main on WING, Matrix on Yamaha.",
   "Delay kulesi hizalama",
   "Kuleye olan mesafeyi ve hava sıcaklığını girin. Rigo ses hızını hesaplar, Haas payını ekler ve gecikmeyi seçilen çıkışa yazar: X32'de Out 1-16, WING'de Matrix veya Main, Yamaha'da Matrix."),
  ("shot-delay.jpg", "Rigo monitor and output delay list",
   "Every output, measured or set by hand",
   "Type milliseconds, nudge by 0.1 or 1 ms, compute from distance, or send pink noise to a single output and measure it automatically. Every output keeps its own delay, so towers at different distances never share one value.",
   "Her çıkış: ölçerek ya da elle",
   "Milisaniye yazın, 0,1 veya 1 ms adımlarla oynatın, mesafeden hesaplayın ya da tek bir çıkışa pink noise gönderip otomatik ölçün. Her çıkışın kendi gecikmesi vardır; farklı mesafedeki kuleler aynı değeri paylaşmaz."),
  ("shot-feedback.jpg", "Rigo feedback detection panel",
   "Automatic feedback suppression",
   "A microphone on the computer listens to the stage. Peaks that grow and stay at one frequency are caught as feedback, and in auto mode Rigo writes a narrow notch into the target bus EQ.",
   "Otomatik feedback kesme",
   "Bilgisayardaki mikrofon sahneyi dinler. Büyüyen ve tek frekansta kalan tepeler feedback olarak yakalanır; otomatik modda Rigo hedef bus EQ'suna dar bir notch yazar."),
  ("shot-stagemix.jpg", "Rigo Smart StageMix stage plot",
   "Smart StageMix",
   "Every channel appears as its instrument, at its place on the stage. The ring shows the live level, the number shows the fader, red means muted. Tap an instrument to open its channel, drag it to where it really stands and move whole groups with one group fader.",
   "Smart StageMix",
   "Her kanal, enstrümanının çizimiyle sahnedeki yerinde görünür. Halka canlı seviyeyi, rakam fader'ı gösterir, kırmızı mute demektir. Kanalını açmak için enstrümana dokunun, sahnedeki gerçek yerine sürükleyin, grupları tek bir grup fader'ıyla yönetin."),
  ("shot-automix.jpg", "Rigo automix view",
   "Automix for speech",
   "Gain sharing on the Dugan principle, using the console's own meters and writing to its faders. The talker's microphone opens while the others duck, so total gain stays constant. Priority and linked pairs are set per channel.",
   "Konuşma için otomiks",
   "Dugan prensibine göre kazanç paylaşımı; konsolun kendi metrelerini kullanır ve fader'lara yazar. Konuşanın mikrofonu açılır, diğerleri kısılır; toplam kazanç sabit kalır. Öncelik ve bağlı çiftler kanal bazında ayarlanır."),
  ("shot-linecheck.jpg", "Rigo line check view",
   "Line check in minutes",
   "Give signal to each microphone in turn. Rigo marks the live channel, holds the peak, flags clipping or weak signals and suggests trim for a −12 dBFS peak. Apply all suggested trims with one button.",
   "Dakikalar içinde line check",
   "Her mikrofona sırayla sinyal verin. Rigo canlı kanalı işaretler, tepe değeri tutar, clip veya zayıf sinyali bildirir ve −12 dBFS tepe için trim önerir. Tüm önerileri tek tuşla uygulayın."),
  ("shot-diagnose.jpg", "Rigo system health panel",
   "System health at a glance",
   "Diagnose reads the whole console and reports what needs a look: a tower output that is named but muted, several outputs sharing one delay, and other set-up mistakes, summed up in one health score out of 100 with critical, warning and info counts. A drawing of your console marks the layer it is checking, and a finding can come with a one-tap fix, such as Unmute Matrix 2.",
   "Sistem sağlığı tek bakışta",
   "Diagnose tüm konsolu okur ve bakılması gerekenleri bildirir: isimli ama mute bir kule çıkışı, aynı gecikmeyi paylaşan çıkışlar ve diğer kurulum hataları; hepsi 100 üzerinden tek bir sağlık puanında, kritik, uyarı ve bilgi sayılarıyla. Konsolunuzun çizimi kontrol edilen katmanı gösterir; bir bulgu, Matrix 2'nin sesini açmak gibi tek dokunuşla düzeltilebilir."),
]

MORE = {
  "en": [("Monitor mix on the phone", "A musician scans a QR code and sets only their own mix: channels, own level, reverb and delay. The drums are one group fader. The engineer can lock it."),
         ("Sends as faders", "Every send of a channel is a fader and shows the value the desk really took."),
         ("Monitor ring-out", "Raises a wedge bus step by step, finds each feedback frequency, writes a notch and leaves a safety margin."),
         ("Measurement", "System and wireless latency calibration, distance reference and auto measure for every output."),
         ("DAW multitrack", "Names and arms DAW tracks from the console channel names; record, play and stop from Rigo."),
         ("Show, rider and patch", "Save the console and input list as a show, compare before loading, keep rider and patch together."),
         ("I/O patch and setup", "Inputs, outputs and console settings in one place."),
         ("Undo and history", "Every change Rigo makes can be stepped back."),
         ("Demo consoles", "Learn Rigo with a simulated desk for every console family, no hardware needed."),
         ("Ten languages", "The app speaks ten languages. Manuals in English, Turkish, Spanish and Chinese.")],
  "tr": [("Telefonda monitör miks", "Müzisyen kare kodu okutur ve yalnızca kendi miksini ayarlar: kanallar, kendi sesi, reverb ve delay. Davul tek grup faderdir. Mühendis kilitleyebilir."),
         ("Fader olarak send'ler", "Bir kanalın bütün send'leri faderdir ve masanın gerçekten aldığı değeri gösterir."),
         ("Monitör ring-out", "Wedge bus'ı adım adım yükseltir, her feedback frekansını bulur, notch yazar ve güvenlik payı bırakır."),
         ("Ölçüm", "Sistem ve kablosuz gecikme kalibrasyonu, mesafe referansı ve her çıkış için otomatik ölçüm."),
         ("DAW çok kanallı kayıt", "DAW kanallarını konsol kanal adlarıyla adlandırır ve kayda hazırlar; kayıt, çalma ve durdurma Rigo'dan."),
         ("Şov, rider ve patch", "Konsolu ve input listesini şov olarak kaydedin, yüklemeden önce farkı görün, rider ve patch'i birlikte tutun."),
         ("I/O patch ve kurulum", "Girişler, çıkışlar ve konsol ayarları tek yerde."),
         ("Geri al ve geçmiş", "Rigo'nun yaptığı her değişiklik geri alınabilir."),
         ("Demo konsollar", "Rigo'yu her konsol ailesinin simüle masasıyla öğrenin; donanım gerekmez."),
         ("On dil", "Uygulama on dilde çalışır. Kılavuzlar İngilizce, Türkçe, İspanyolca ve Çince.")],
}

STATS = {"en": [("3+", "consoles at once"), ("130+", "mixer models"), ("4", "platforms"), ("10", "app languages")],
         "tr": [("3+", "aynı anda konsol"), ("130+", "mikser modeli"), ("4", "platform"), ("10", "uygulama dili")]}

DOWNLOADS = [
  # key, file, size, EN name, EN note, TR name, TR note
  ("mac", "Rigo.zip", "2.5 MB", "macOS", "Unzip, drag Rigo to Applications and open it. If macOS blocks the first start, follow the macOS note below.",
   "macOS", "Zip'i açın, Rigo'yu Uygulamalar'a sürükleyip açın. macOS ilk açılışı engellerse aşağıdaki macOS notunu izleyin."),
  ("win", "Rigo-Setup.exe", "38.8 MB", "Windows installer", "Double-click and Rigo opens when setup is done. Everything it needs is included.",
   "Windows kurulum", "Çift tıklayın; kurulum bitince Rigo açılır. Gereken her şey içindedir."),
  ("winp", "Rigo-Portable.zip", "38.7 MB", "Windows portable", "No installation and no admin rights. Unzip and start Rigo.exe.",
   "Windows taşınabilir", "Kurulum ve yönetici hakkı gerekmez. Zip'i açıp Rigo.exe'yi çalıştırın."),
  ("apk", "Google Play", "", "Android app", "Remote screen for your phone or tablet. Join the Google Play test, install Rigo and enter the address Rigo shows.",
   "Android uygulaması", "Telefon veya tablet için uzaktan ekran. Google Play testine katılın, Rigo'yu kurun ve Rigo'nun gösterdiği adresi girin."),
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
    ios = ('<div class="dl"><p class="kicker">iPad · iPhone</p><h3>' + ('No installation' if en else 'Kurulum gerekmez') + '</h3><p>' +
           ('Press iPad · Android in Rigo, scan the QR code on the same Wi-Fi, then Share, Add to Home Screen.' if en else
            "Rigo'da iPad · Android'e basın, aynı Wi-Fi'da QR kodu okutun, sonra Paylaş, Ana Ekrana Ekle.") + '</p></div>')
    return '<div class="dlgrid">' + "".join(out) + ios + "</div>"

TECH = {"en": [("Host computer", "macOS and Windows 64-bit"),
               ("Remote control", "iPad, iPhone and Android on the same Wi-Fi as the host; Android app or browser"),
               ("Console connection", "Ethernet or Wi-Fi access point; OSC over UDP where the console uses it"),
               ("Measurement input", "Built-in microphone or a USB audio interface on the host"),
               ("Write mode", "Changes reach the console only while Write is on. Exception: musicians can set their own monitor mix unless you lock it"),
               ("Manuals", "PDF in English, Turkish, Spanish and Chinese")],
        "tr": [("Ana bilgisayar", "macOS ve Windows 64 bit"),
               ("Uzaktan kontrol", "Ana bilgisayarla aynı Wi-Fi'daki iPad, iPhone ve Android; Android uygulaması veya tarayıcı"),
               ("Konsol bağlantısı", "Ethernet veya Wi-Fi erişim noktası; konsol kullanıyorsa UDP üzerinden OSC"),
               ("Ölçüm girişi", "Dahili mikrofon veya ana bilgisayardaki USB ses kartı"),
               ("Write modu", "Değişiklikler yalnızca Write açıkken konsola gider. İstisna: siz kilitlemedikçe müzisyen kendi monitör miksini ayarlayabilir"),
               ("Kılavuzlar", "İngilizce, Türkçe, İspanyolca ve Çince PDF")]}

def tech(L):
    rows = "".join(f'<tr><td style="width:32%">{a}</td><td>{b}</td></tr>' for a, b in TECH[L])
    return f'<table class="spec">{rows}</table>'

def mobile(L):
    en = L == "en"
    return f"""<section class="sec mobile"><div class="wrap">
  <div class="mhead"><p class="kicker">iPad · iPhone · Android</p>
  <h2 class="big">{'The mixer in your hand' if en else 'Mikser elinizde'}</h2>
  <p>{'Keep the computer at front of house and walk the room with a phone or tablet. Scan the QR code on the same Wi-Fi and the full Rigo surface opens: channels, compressor and EQ, alignment, system health and the complete menu. The session is protected with a PIN.' if en else 'Bilgisayar FOH’ta kalır, siz elinizde telefon veya tabletle salonu dolaşırsınız. Aynı Wi-Fi’da QR kodu okutun, Rigo’nun tüm yüzeyi açılır: kanallar, kompresör ve EQ, hizalama, sistem sağlığı ve tüm menü. Oturum PIN ile korunur.'}</p></div>
  <div class="phones">
   {phone('m-console.jpg', 'Rigo on Android: console', 'Console' if en else 'Konsol')}
   {phone('m-comp.jpg', 'Rigo on Android: compressor', 'Compressor' if en else 'Kompresör')}
   {phone('m-align.jpg', 'Rigo on Android: delay alignment', 'Align' if en else 'Hizalama')}
   {phone('m-diagnose.jpg', 'Rigo on Android: system health', 'System health' if en else 'Sistem sağlığı')}
  </div>
</div></section>"""

def home(L):
    en = L == "en"
    rows = []
    # The hero already shows the console view, so the home page starts with the second feature.
    flip = False
    for n, (img, alt, te, xe, tt, xt) in enumerate(FEATURES[1:]):
        title, text = (te, xe) if en else (tt, xt)
        rows.append(feat_row(n + 1, img, alt, title, text, flip))
        if dims(img)[0] / dims(img)[1] <= 1.6:
            flip = not flip
        if n == 0:
            rows.append(mobile(L))
    more = "".join(f'<div class="mi"><h3>{h}</h3><p>{t}</p></div>' for h, t in MORE[L])
    stats = "".join(f'<div><b>{a}</b><span>{b}</span></div>' for a, b in STATS[L])
    v = ([(vid, t) for vid, lg, t in VIDEOS if lg == L] or [(vid, t) for vid, lg, t in VIDEOS if lg == "en"])[0]
    return f"""
<section class="hero"><div class="wrap">
  <div class="herohead">{mark("logo big")}<div>
    <p class="kicker">{'Live sound console software' if en else 'Canlı ses konsol yazılımı'}</p>
    <h1>Rigo Smart Console</h1>
  </div></div>
  <p class="lead">{'Control your digital console from a Mac, a PC, an iPad or an Android phone. Align delay towers, stop feedback, run automix and line check, and see the whole stage on one screen.' if en else 'Dijital konsolunuzu Mac, PC, iPad veya Android telefondan yönetin. Delay kulelerini hizalayın, feedback’i kesin, otomiks ve line check yapın, tüm sahneyi tek ekranda görün.'}</p>
  <p class="cta"><a class="btn" href="download.html">{'Download Rigo' if en else "Rigo'yu indir"}</a> <a class="btn ghost" href="videos.html">{'Watch the overview' if en else 'Tanıtımı izleyin'}</a></p>
  {shot("shot-console.jpg", "Rigo console view", "heroshot", False)}
  <div class="stats">{stats}</div>
</div></section>
{''.join(rows)}
<section class="sec band"><div class="wrap">
  <p class="kicker">{'Also in Rigo' if en else "Rigo'da ayrıca"}</p>
  <h2 class="big">{'Everything the engineer needs, in one app' if en else 'Teknisyenin ihtiyacı olan her şey tek uygulamada'}</h2>
  <div class="grid4">{more}</div>
</div></section>
<section class="sec"><div class="wrap cols2v">
  <div><p class="kicker">Video</p><h2 class="big">{'See it in action' if en else 'Çalışırken izleyin'}</h2>
  <p>{'A short tour of mixer control, delay alignment and automix.' if en else 'Mikser kontrolü, delay hizalama ve otomikse kısa bir bakış.'}</p>
  <p><a class="arrow" href="videos.html">{'All videos' if en else 'Tüm videolar'}</a></p></div>
  <div>{video(*v)}</div>
</div></section>
<section class="sec"><div class="wrap cols2v">
  <div><p class="kicker">{'Specifications' if en else 'Teknik özellikler'}</p><h2 class="big">{'Technical data' if en else 'Teknik veriler'}</h2></div>
  <div>{tech(L)}</div>
</div></section>
<section class="ctaband"><div class="wrap">
  <h2>{'Ready for your next show' if en else 'Bir sonraki şovunuza hazır'}</h2>
  <p>{'Rigo runs on macOS and Windows, with iPad, iPhone and Android as remote screens.' if en else "Rigo macOS ve Windows'ta çalışır; iPad, iPhone ve Android uzaktan ekran olur."}</p>
  <p class="cta"><a class="btn" href="download.html">{'Download Rigo' if en else "Rigo'yu indir"}</a> <a class="btn ghost" href="manual.html">{'Read the manual' if en else 'Kılavuzu okuyun'}</a></p>
</div></section>
"""

PRIVACY_DATE = {"en": "26 December 2026", "tr": "26 Aralık 2026"}
PRIVACY = {
"en": [
 ("Summary", "<p>Rigo Smart Console (\"Rigo\") is live-sound software for macOS, Windows and Android. It works on your own device and your own local network. Rigo has no user accounts and contains no analytics tools. The free Android version shows ads from Google AdMob; buying Rigo Pro removes them. We do not collect or sell your personal data ourselves.</p>"),
 ("What Rigo does on your device", "<ul>"
  "<li><b>Console connection.</b> Rigo finds and controls mixing consoles on your local network (Ethernet or Wi-Fi). Commands and meter data travel only between your device and your console. They are not sent to us.</li>"
  "<li><b>Microphone.</b> Rigo uses the microphone only when you start a feature that listens to the room, such as feedback detection or measurement. The audio is analysed on your device in real time. Rigo does not record or store it and does not send it anywhere.</li>"
  "<li><b>Camera.</b> Rigo uses the camera only when you tap the camera button, to read the QR code of a monitor mix or of Rigo on a computer. The picture is read on your device; Rigo does not save it or send it anywhere.</li>"
  "<li><b>Remote control on your Wi-Fi.</b> If you turn on remote access, a phone or tablet on the same Wi-Fi can open Rigo with a PIN. This connection stays inside your local network.</li>"
  "<li><b>Saved data.</b> Shows, settings, the PIN, an optional licence key and a log file are stored only on your device. Uninstalling Rigo removes them from Android.</li>"
  "<li><b>Support report.</b> Rigo can create a support report (app version, device type, licence status and recent log lines) only when you ask for it. It stays on your device unless you choose to send it to us.</li>"
  "<li><b>Licence check.</b> A purchased licence key is checked over the internet with our store provider, Polar (polar.sh): the key, the name of your computer and its operating system are sent. Rigo repeats the check about once a day and keeps working offline for up to 30 days. Older RIGO keys are checked only on your device.</li><li><b>Updates on macOS and Windows.</b> Rigo asks GitHub regularly whether a new version exists and downloads it from there. The request contains no information about you; GitHub sees your IP address.</li><li><b>Purchases on Android.</b> Rigo Pro is bought through Google Play Billing. Google handles the payment; we receive only confirmation that the purchase is valid, not your payment details.</li><li><b>Ads on Android.</b> The free Android version shows banner ads from Google AdMob. To show and measure ads, Google may collect your device's advertising ID, approximate location from your IP address, and device and app interaction data, as described in Google's privacy policy (policies.google.com/privacy). You can reset or delete your advertising ID in your Android settings. Ads are turned off once Rigo Pro is purchased.</li>"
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
 ("Özet", "<p>Rigo Smart Console (\"Rigo\"), macOS, Windows ve Android için canlı ses yazılımıdır. Kendi cihazınızda ve kendi yerel ağınızda çalışır. Rigo'da kullanıcı hesabı ve analiz aracı yoktur. Ücretsiz Android sürümü Google AdMob reklamları gösterir; Rigo Pro satın alındığında reklamlar kalkar. Kişisel verilerinizi kendimiz toplamıyor ve satmıyoruz.</p>"),
 ("Rigo cihazınızda ne yapar", "<ul>"
  "<li><b>Konsol bağlantısı.</b> Rigo yerel ağınızdaki (Ethernet veya Wi-Fi) mikser konsollarını bulur ve yönetir. Komutlar ve metre verileri yalnızca cihazınız ile konsolunuz arasında gider. Bize gönderilmez.</li>"
  "<li><b>Mikrofon.</b> Rigo mikrofonu yalnızca salonu dinleyen bir özelliği (feedback tespiti veya ölçüm gibi) siz başlattığınızda kullanır. Ses cihazınızda anlık olarak analiz edilir. Rigo sesi kaydetmez, saklamaz ve hiçbir yere göndermez.</li>"
  "<li><b>Kamera.</b> Rigo kamerayı yalnızca kamera düğmesine dokunduğunuzda, bir monitör miksinin veya bilgisayardaki Rigo'nun kare kodunu okumak için kullanır. Görüntü cihazınızda okunur; Rigo onu kaydetmez ve hiçbir yere göndermez.</li>"
  "<li><b>Wi-Fi üzerinden uzaktan kontrol.</b> Uzaktan erişimi açarsanız aynı Wi-Fi'daki bir telefon veya tablet Rigo'yu PIN ile açabilir. Bu bağlantı yerel ağınızın içinde kalır.</li>"
  "<li><b>Kaydedilen veriler.</b> Şovlar, ayarlar, PIN, isteğe bağlı lisans anahtarı ve kayıt (log) dosyası yalnızca cihazınızda saklanır. Android'de Rigo'yu kaldırdığınızda silinir.</li>"
  "<li><b>Destek raporu.</b> Rigo, yalnızca siz istediğinizde bir destek raporu (uygulama sürümü, cihaz türü, lisans durumu ve son log satırları) oluşturur. Siz bize göndermediğiniz sürece cihazınızda kalır.</li>"
  "<li><b>Lisans kontrolü.</b> Satın alınan lisans anahtarı, mağaza sağlayıcımız Polar (polar.sh) üzerinden internetle kontrol edilir: anahtar, bilgisayarınızın adı ve işletim sistemi gönderilir. Rigo kontrolü yaklaşık günde bir yineler ve internetsiz 30 güne kadar çalışır. Eski RIGO anahtarları yalnızca cihazınızda kontrol edilir.</li><li><b>macOS ve Windows'ta güncelleme.</b> Rigo yeni sürüm olup olmadığını düzenli olarak GitHub'a sorar ve yeni sürümü oradan indirir. İstekte sizinle ilgili bilgi yoktur; GitHub IP adresinizi görür.</li><li><b>Android'de satın alma.</b> Rigo Pro, Google Play Faturalandırma ile satın alınır. Ödemeyi Google yapar; biz yalnızca satın almanın geçerli olduğu bilgisini alırız, ödeme bilgilerinizi almayız.</li><li><b>Android'de reklamlar.</b> Ücretsiz Android sürümü Google AdMob banner reklamları gösterir. Reklam göstermek ve ölçmek için Google, cihazınızın reklam kimliğini, IP adresinizden yaklaşık konumunuzu ve cihaz ile uygulama etkileşim verilerini Google'ın gizlilik politikasında (policies.google.com/privacy) anlatıldığı şekilde toplayabilir. Reklam kimliğinizi Android ayarlarından sıfırlayabilir veya silebilirsiniz. Rigo Pro satın alındığında reklamlar kapanır.</li>"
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

    cards = []
    flip = False
    for n, (img, alt, te, xe, tt, xt) in enumerate(FEATURES):
        cards.append(feat_row(n + 1, img, alt, te if en else tt, xe if en else xt, flip))
        if dims(img)[0] / dims(img)[1] <= 1.6:
            flip = not flip
    more = "".join(f'<div class="mi"><h3>{h}</h3><p>{t}</p></div>' for h, t in MORE[L])
    P["features"] = ("Features · Rigo" if en else "Özellikler · Rigo", f"""
<section class="intro"><div class="wrap">
  <p class="kicker">{'Features' if en else 'Özellikler'}</p>
  <h1>{'Smart tools for live sound' if en else 'Canlı ses için akıllı araçlar'}</h1>
  <p>{'Rigo connects to your console over the network and adds the tools a sound engineer reaches for at every show: alignment, feedback control, automix, line check and a live picture of the stage.' if en else 'Rigo konsolunuza ağ üzerinden bağlanır ve ses teknisyeninin her şovda ihtiyaç duyduğu araçları ekler: hizalama, feedback kontrolü, otomiks, line check ve sahnenin canlı görüntüsü.'}</p>
</div></section>
{''.join(cards)}
{mobile(L)}
<section class="sec band"><div class="wrap">
  <h2 class="big">{'More tools' if en else 'Diğer araçlar'}</h2>
  <div class="grid4">{more}</div>
</div></section>""")

    head = ("<tr><th>Console</th><th>Connection</th><th>Rigo functions</th></tr>" if en
            else "<tr><th>Konsol</th><th>Bağlantı</th><th>Rigo işlevleri</th></tr>")
    loc = (lambda c: c) if en else (lambda c: c.replace(" series", " serisi"))
    rows = "".join(f"<tr><td><b>{loc(c if en else tr_names(c))}</b></td><td>{conn}</td><td>{fe if en else ft}</td></tr>" for c, conn, fe, ft in CONSOLES)
    P["consoles"] = ("Consoles · Rigo" if en else "Konsollar · Rigo", f"""
<section class="intro"><div class="wrap">
  <p class="kicker">{'Consoles' if en else 'Konsollar'}</p>
  <h1>{'Works with the desks you use' if en else 'Kullandığınız masalarla çalışır'}</h1>
  <p>{'Rigo talks to each console over its own network control protocol. Connect by cable or through a Wi-Fi access point, scan the network and the desk appears in Rigo.' if en else 'Rigo her konsolla kendi ağ kontrol protokolü üzerinden konuşur. Kabloyla veya Wi-Fi erişim noktasıyla bağlanın, ağı tarayın; masa Rigo’da görünür.'}</p>
</div></section>
<section class="sec" style="padding-top:0"><div class="wrap">
  <div class="tscroll"><table>{head}{rows}</table></div>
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
  <p>{'Install Rigo on the computer at front of house. Phones and tablets connect to it as remote screens.' if en else "Rigo'yu FOH'taki bilgisayara kurun. Telefon ve tabletler ona uzaktan ekran olarak bağlanır."}</p>
</div></section>
<section class="sec" style="padding-top:0"><div class="wrap">
  {download_cards(L)}
  <p class="small" style="margin-top:18px">{'PDF manuals' if en else 'PDF kılavuzlar'}: {pdf_links()}</p>
</div></section>
<section class="sec band"><div class="wrap">
  <h2 class="big">{'Up and running in three steps' if en else 'Üç adımda hazır'}</h2>
  <div class="steps">{st}</div>
  <p class="small" style="margin-top:22px">{'macOS, first start: Rigo is not yet signed by Apple, so macOS blocks it once. Open Rigo, press Done, then go to System Settings, Privacy &amp; Security, scroll down and press Open Anyway next to Rigo. On macOS 14 and earlier you can also right-click Rigo and choose Open. Rigo needs the free Python 3; if it is missing, Rigo offers to install it. Apple silicon Macs need macOS 11 or later, Intel Macs macOS 13 or later.' if en else 'macOS ilk açılış: Rigo henüz Apple tarafından imzalı değil, bu yüzden macOS bir kez engeller. Rigo’yu açın, Bitti’ye basın, sonra Sistem Ayarları, Gizlilik ve Güvenlik bölümünde aşağı inip Rigo’nun yanındaki Yine de Aç’a basın. macOS 14 ve öncesinde Rigo’ya sağ tıklayıp Aç da diyebilirsiniz. Rigo ücretsiz Python 3 ister; yoksa kurmayı kendisi önerir. Apple silikon Mac’lerde macOS 11, Intel Mac’lerde macOS 13 veya üstü gerekir.'}</p>
  <p class="small" style="margin-top:22px">{'Windows may show "Windows protected your PC": choose More info, then Run anyway. If the firewall asks, allow Rigo on private networks so it can reach the console.' if en else 'Windows "Bilgisayarınız korundu" derse: Ek bilgi, sonra Yine de çalıştır. Güvenlik duvarı sorarsa Rigo’ya özel ağlarda izin verin; konsola erişmesi için gereklidir.'}</p>
</div></section>""")

    if en:
        man = [("Getting started", "<ol><li>Connect the computer to the same network as the console, by cable or through a Wi-Fi access point.</li><li>Open Rigo and press <b>+</b>. Choose <b>Scan network</b> to find the console, <b>Connect</b> to enter its IP address, or <b>Demo consoles</b> to try Rigo without hardware.</li><li>Each connected console appears at the top. Click one to make it active.</li><li>Turn <b>Write</b> on when you want changes to reach the console.</li></ol>"),
               ("Console view", "<ul><li>Choose a layer on the left: Input 1-16, Input 17-32, Aux In, Bus, Matrix, DCA or FX Rack.</li><li>GT, CMP, EQ and INS show each channel's processing; SEL opens the channel.</li><li>Undo / History steps back any change Rigo made.</li></ul>"),
               ("Remote control", "<ul><li>Press <b>iPad · Android</b>. Scan the QR code with a phone or tablet on the same Wi-Fi.</li><li>The session is protected by a PIN. A second QR code opens wireless alignment directly.</li><li>Android: install the Rigo app and enter the address Rigo shows. iPad and iPhone: open the link in Safari, then Add to Home Screen.</li></ul>"),
               ("Smart tools", "<ul><li><b>Monitor Delay</b>: set every output by hand, from distance, or with pink noise and auto measure.</li><li><b>Stage Mix</b>: channels drawn as instruments on the stage, with group faders.</li><li><b>Automix</b>: gain sharing for speech mics, with priority and linked pairs.</li><li><b>Line Check</b>: peak hold, clip and weak flags, suggested trim.</li><li><b>Ring-Out</b>: automatic monitor ring-out with notches and a safety margin.</li><li><b>Measure</b>: audio devices, latency calibration and distance reference.</li><li><b>DAW · Record</b> and <b>Show · Rider · Patch</b>: multitrack recording and show files.</li></ul>"),
               ("Diagnose, Align, Feedback", "<ul><li>The Diagnose tab on the right shows the health score and every warning.</li><li>Align computes tower delay from distance and temperature and applies it per output.</li><li>Feedback listens with the computer's microphone and can write notches automatically.</li></ul>"),
               ("Troubleshooting", "<ul><li>No console found: check the network, then connect by IP address.</li><li>Controls do nothing: check that Write is on.</li><li>Phone cannot connect: phone and computer must be on the same Wi-Fi; on Windows allow Rigo on private networks.</li></ul>")]
        intro = "The essentials on one page. The full PDF manual is available in English, Turkish, Spanish and Chinese."
        h1 = "User manual"; pdf = "Download the PDF manuals"
    else:
        man = [("Başlarken", "<ol><li>Bilgisayarı konsolla aynı ağa bağlayın; kabloyla veya Wi-Fi erişim noktasıyla.</li><li>Rigo'yu açın ve <b>+</b>'ya basın. Konsolu bulmak için <b>Scan network</b>, IP adresini girmek için <b>Connect</b>, donanımsız denemek için <b>Demo consoles</b>.</li><li>Bağlanan her konsol üstte görünür. Etkinleştirmek için birine tıklayın.</li><li>Değişikliklerin konsola gitmesini istediğinizde <b>Write</b>'ı açın.</li></ol>"),
               ("Konsol görünümü", "<ul><li>Soldan katman seçin: Input 1-16, Input 17-32, Aux In, Bus, Matrix, DCA veya FX Rack.</li><li>GT, CMP, EQ ve INS her kanalın işlemesini gösterir; SEL kanalı açar.</li><li>Undo / History, Rigo'nun yaptığı her değişikliği geri alır.</li></ul>"),
               ("Uzaktan kontrol", "<ul><li><b>iPad · Android</b>'e basın. Aynı Wi-Fi'daki telefon veya tabletle QR kodu okutun.</li><li>Oturum PIN ile korunur. İkinci QR kod doğrudan kablosuz hizalamayı açar.</li><li>Android: Rigo uygulamasını kurun ve Rigo'nun gösterdiği adresi girin. iPad ve iPhone: bağlantıyı Safari'de açın, sonra Ana Ekrana Ekle.</li></ul>"),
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

    faq = ([("Which consoles does Rigo work with?", 'More than 130 models from Behringer, Midas, Yamaha, Allen &amp; Heath, DiGiCo, Soundcraft Ui, PreSonus, Mackie, MOTU, RME, RCF and others. Some are not yet tried on the real device. See the <a href="consoles.html">console list</a>.'),
            ("Does Rigo replace the console?", "No. The console keeps running the audio; Rigo is a second, smarter control surface that sends changes over the network."),
            ("Do I need the internet at a show?", "No. Rigo, the console and your phone only need the same local network."),
            ("Can I try Rigo without a console?", "Yes. Press + and choose Demo consoles to work with simulated desks.")] if en else
           [("Rigo hangi konsollarla çalışır?", 'Behringer, Midas, Yamaha, Allen &amp; Heath, DiGiCo, Soundcraft Ui, PreSonus, Mackie, MOTU, RME, RCF ve diğerlerinden 130\'dan fazla model. Bir kısmı gerçek cihazda henüz denenmedi. <a href="consoles.html">Konsol listesine</a> bakın.'),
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
<title>{title}</title>
{seo_head(L, key, title)}
<link rel="icon" href="icon.svg" type="image/svg+xml">
<link rel="stylesheet" href="site.css?v=7">
</head>
<body>
<header class="top"><div class="wrap">
  {brand(L)}
  <nav class="nav">{nav}</nav>
  <div class="lang">{lang}</div>
  <a class="btn sm" href="{fn(L, 'download')}">{dl}</a>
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

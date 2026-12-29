"""აწყობს საიტის გვერდებს. გაშვება: python3 _src/build.py"""
import html, json, os, re
S = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(S)
esc = html.escape
def e(tag, key, text, cls=""):
    return f'<{tag}{f" class={chr(34)}{cls}{chr(34)}" if cls else ""} data-edit="{key}">{esc(text, quote=False)}</{tag}>'
NAV = [("tools", "ინსტრუმენტები"), ("assess", "თვითშეფასება"), ("schools", "სკოლები"), ("calendar", "კალენდარი"), ("library", "ლიტერატურა"), ("about", "მენტორი")]
ICON = "/img/icon.svg"
SITE = "https://nana-marghania-ge.github.io"

# ---------- ინგლისური ვერსია ----------
# თარგმანი: _src/en.json. თუ ახალ ქართულ ტექსტს თარგმანი აკლია, აწყობა ჩერდება და ტექსტს აჩვენებს.
EN = json.load(open(f"{S}/en.json", encoding="utf8"))
def tr(s):
    core = s.strip()
    if re.fullmatch(r"(PDF|Word|PowerPoint), [\d.]+ (კბ|მბ)", core): return s.replace("კბ", "KB").replace("მბ", "MB")
    if not re.search("[ა-ჰ]", core): return s
    if core not in EN: raise SystemExit("თარგმანი აკლია (_src/en.json): " + core)
    return s.replace(core, EN[core])
# ნომერი იცვლება ყოველ ცვლილებაზე, რომ ბრაუზერმა ძველი ფაილი არ აჩვენოს
import hashlib
def imgver(t):
    """ნახატის მისამართს მისი შიგთავსის ნომერს ამატებს: შეცვლილი ნახატი ბრაუზერში თავისით ახლდება"""
    def v(m): return f"{m[1]}{m[2]}?v=" + hashlib.md5(open(os.path.join(R, m[2][1:]), "rb").read()).hexdigest()[:8]
    return re.sub(r"""(src="|url\(["']?)(/img/[\w.-]+)(?:\?v=\w+)?""", v, t)
_c = os.path.join(R, "css/style.css"); _t = open(_c, encoding="utf8").read()
if imgver(_t) != _t:
    with open(_c, "w", encoding="utf8") as _f: _f.write(imgver(_t))
VER = hashlib.md5(b"".join(open(os.path.join(R, f), "rb").read() for f in ("js/app.js", "css/style.css", "_src/en.json"))).hexdigest()[:8]
def english(path, out, url, en, SW):
    ka = "/" if path == "index" else f"/{path}.html"
    parts = re.split(r'(<article [^>]*class="doc">.*?</article>)', out, flags=re.S)
    for i in range(0, len(parts), 2):
        t = re.sub(r">([^<]+)<", lambda m: ">" + esc(tr(html.unescape(m[1])), quote=False) + "<" if re.search("[ა-ჰ]", m[1]) else m[0], parts[i])
        t = re.sub(r'\b(content|alt|placeholder|aria-label)="([^"]*[ა-ჰ][^"]*)"', lambda m: f'{m[1]}="{esc(tr(html.unescape(m[2])))}"', t)
        parts[i] = re.sub(r'href="/(?!css/|docs/|img/|js/|en/)', 'href="/en/', t)
    if len(parts) > 1: parts[0] += '<p class="note kanote">The document below and the files to download are in Georgian.</p>'
    o = "".join(p.replace(' class="doc">', ' class="doc" lang="ka">') for p in parts)
    o = o.replace('<html lang="ka">', '<html lang="en">').replace(SW, f'<a class="lang" href="{ka}" hreflang="ka" lang="ka" aria-label="ქარ, ქართული ვერსია">ქარ</a>')
    o = o.replace(f'rel="canonical" href="{url}"', f'rel="canonical" href="{SITE}{en}"').replace(f'og:url" content="{url}"', f'og:url" content="{SITE}{en}"').replace("/img/cover.jpg", "/img/cover-en.jpg").replace("/js/app.js", "/js/app.en.js")
    f = os.path.join(R, "en", path + ".html"); os.makedirs(os.path.dirname(f), exist_ok=True)
    with open(f, "w", encoding="utf8") as h: h.write(imgver(o))
def english_js():
    lines = open(os.path.join(R, "js/app.js"), encoding="utf8").read().replace('"“?"', '"”?"').replace('"/tools/"', '"/en/tools/"').split("\n")
    lit_re = r'"((?:[^"\\]|\\.)*)"'
    out = [l if l.strip().startswith("//") else re.sub(lit_re, lambda m: '"' + tr(m[1]) + '"', l) for l in lines]
    with open(os.path.join(R, "js/app.en.js"), "w", encoding="utf8") as f: f.write("// იქმნება ავტომატურად js/app.js-იდან (_src/build.py). ხელით არ შეცვალოთ.\n" + "\n".join(out))

# ახალი მასალა (ზარი ზემოთ): _src/news.json. by: "მენტორი" ან სკოლის მოკლე სახელი. ჩანს ბოლო ხუთი.
NEWS = sorted(json.load(open(f"{S}/news.json", encoding="utf8")), key=lambda x: x["date"], reverse=True)[:5]
def news(x):
    out = "" if x["url"].startswith("/") else ' target="_blank" rel="noopener"'
    return f'<li data-id="{x["date"]} {esc(x["url"])}"><a href="{esc(x["url"])}"{out}><b>{esc(x["title"])}</b><span class="who"><span>{esc(x["by"])}</span> <time datetime="{x["date"]}">{".".join(reversed(x["date"].split("-")))}</time></span></a></li>'
BELL = f'''<div class="bell"><button type="button" id="bell" aria-expanded="false" aria-controls="news" aria-label="ახალი მასალა"><svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path d="M6 16v-5a6 6 0 0 1 12 0v5l2 2H4zM10 21h4" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg><span class="count" id="bellCount" hidden></span></button>
<div class="panel" id="news" hidden><h2>ახალი მასალა</h2><ul class="needs">{"".join(news(x) for x in NEWS)}</ul></div></div>'''

ICO = '<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path d="M2 12s3.600-6.500 10-6.500S22 12 22 12s-3.600 6.500-10 6.500S2 12 2 12z" fill="none" stroke="currentColor" stroke-width="1.800" stroke-linejoin="round"/><circle cx="12" cy="12" r="3" fill="none" stroke="currentColor" stroke-width="1.800"/></svg>'
# თვალი: ნახვები და გამოყენება (რიცხვებს js/app.js სვამს, სანამ არ ჩაიტვირთება, დამალულია)
EYE = f'''<div class="bell eye" id="eyeBox" hidden><button type="button" id="eye" aria-expanded="false" aria-controls="stats" aria-label="საიტის სტატისტიკა">{ICO}</button>
<div class="panel" id="stats" hidden><h2>საიტის სტატისტიკა</h2><dl><div><dt>ნახვები</dt><dd data-stat="views"></dd></div><div><dt>გამოყენება</dt><dd data-stat="uses"></dd></div></dl><p>გამოყენება: გახსნილი და შენახული ფაილები და შევსებული თვითშეფასება.</p></div></div>'''

from urllib.parse import quote
MAIL = "nana.marghania18@gmail.com"  # მფლობელის თანხმობით საჯაროა
# მოწერის ღილაკი ყველა გვერდზე: ტექსტი საიტზე იწერება, იგზავნება სტუმრის ელფოსტით (js/app.js)
WRITE = f'''<div class="write" id="write" data-to="{MAIL}" hidden><button type="button" class="btn" id="writeBtn" aria-expanded="false" aria-controls="writeBox"><svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path d="M3 5.500h18v13H3zM3 6l9 7 9-7" fill="none" stroke="currentColor" stroke-width="1.800" stroke-linejoin="round"/></svg><span>მოგვწერეთ</span></button>
<div class="panel" id="writeBox" hidden><h2>მოგვწერეთ</h2><label for="wName">სახელი და სკოლა</label><input id="wName" autocomplete="name"><label for="wText">თქვენი შეტყობინება</label><textarea id="wText" rows="5"></textarea><p role="status" id="wStatus"></p>
<div class="row"><a class="btn" id="wGmail" href="/about.html#contact" target="_blank" rel="noopener">გაგზავნა Gmail-ით</a><a class="more" id="wMail" href="/about.html#contact">სხვა ელფოსტით</a></div><p class="hint">გაიხსნება თქვენი ელფოსტა მზა წერილით. იქ დააჭირეთ გაგზავნას.</p></div></div>'''

def page(path, title, desc, body, here=""):
    full = "თვითშეფასებიდან განვითარებამდე" if path == "index" else f"{title} | თვითშეფასებიდან განვითარებამდე"
    url = SITE + ("/" if path == "index" else f"/{path}.html")
    en = "/en/" if path == "index" else f"/en/{path}.html"
    SW = f'<a class="lang" href="{en}" hreflang="en" lang="en" aria-label="EN, English version">EN</a>'
    nav = "".join(f'<a href="/{p}.html"{" aria-current=page" if p == here else ""}>{t}</a>' for p, t in NAV)
    out = f'''<!DOCTYPE html>
<html lang="ka">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(full)}</title>
<meta name="description" content="{esc(desc)}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/img/cover.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{esc(title)}">
<meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="ka" href="{url}">
<link rel="alternate" hreflang="en" href="{SITE}{en}">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; img-src 'self' data:; connect-src 'self' https://api.github.com https://nana-marghania.goatcounter.com; object-src 'none'; base-uri 'none'; form-action 'none'">
<meta name="theme-color" content="#123f3a">
<link rel="icon" href="{ICON}">
<link rel="stylesheet" href="/css/style.css?v={VER}">
</head>
<body>
<a class="skip" href="#main">შინაარსზე გადასვლა</a>
<header class="top"><div class="wrap bar">
<a class="brand" href="/"><img src="/img/logo.svg" width="34" height="35" alt=""><span>თვითშეფასებიდან განვითარებამდე</span></a>
<button class="menu" type="button" aria-expanded="false" aria-controls="nav"><svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg><span>მენიუ</span></button>
<nav id="nav" aria-label="მთავარი მენიუ">{nav}</nav>
{EYE}
{BELL}
{SW}
</div></header>
<main id="main">
{body}
</main>
<footer><div class="wrap"><div class="own"><p>© 2026 ნანა მარღანია, მენტორი მასწავლებელი. ბაღდათის საგანმანათლებლო რესურსცენტრი</p><p class="rights">დოკუმენტების გამოყენების, მორგებისა და გაზიარებისას ავტორის მითითება აუცილებელია. კომერციული მიზნით გამოყენება დაუშვებელია.</p></div><p class="views"><span id="views" hidden>{ICO}<span>ნახვები: <b data-stat="views"></b></span><span>გამოყენება: <b data-stat="uses"></b></span></span><span>დათვლა ქუქი-ფაილებს არ იყენებს.</span></p><p class="footlinks"><a href="/about.html#contact">მოგვწერეთ</a><a href="#main">გვერდის დასაწყისი</a></p></div></footer>
{WRITE}
<script src="/js/content.js"></script>
<script src="/js/app.js?v={VER}"></script>
</body>
</html>
'''
    with open(os.path.join(R, path + ".html"), "w", encoding="utf8") as f: f.write(imgver(out))
    english(path, out, url, en, SW)

def head(key, title, intro):
    return f'<section class="band"><div class="wrap">{e("h1", key + ".title", title)}{e("p", key + ".intro", intro, "lead")}</div></section>'

# ---------- ინსტრუმენტები ----------
W, DL = "ვისთვის", "დრო"
TOOLS = [
 dict(id="focus-group", k="school parent", tag="სკოლის დონე", name="ფოკუს-ჯგუფის კითხვები",
  text="მზა კითხვები მასწავლებლებთან, მშობლებთან და მოსწავლეებთან ფოკუს-ჯგუფისთვის: რამდენად გულწრფელია თვითშეფასება და რა უკუკავშირი სჭირდებათ. სრულ ვერსიას ანალიზის ფორმებიც ახლავს.",
  facts=[(W, "სკოლის სამუშაო ჯგუფი"), (DL, "30–75 წუთი, ჯგუფის მიხედვით")], start=[],
  docs=[("focus-group", "კითხვები მასწავლებლებისთვის", "ფოკუს_ჯგუფის_კითხვები_მასწავლებლებისთვის.docx"), ("focus-group-full", "სრული ვერსია: მასწავლებლები, მშობლები, მოსწავლეები", "ფოკუს_ჯგუფის_ინსტრუმენტი_სრული.docx")]),
 dict(id="questionnaire", k="school parent", tag="სკოლის დონე", name="კითხვარი, რომელიც რეალობას აჩვენებს",
  text="როგორ დავსვათ კითხვა ისე, რომ გულწრფელი პასუხი მივიღოთ და არა „სწორი“. მზა ნიმუშები მასწავლებლის, მოსწავლისა და მშობლისთვის, მოკლე რეფლექსიის ფორმა და გამოქვეყნების ნაბიჯები Forms-ში.",
  facts=[(W, "სკოლის სამუშაო ჯგუფი"), ("ფორმატი", "Microsoft Forms ან Google Forms"), (DL, "შევსება 7–10 წუთი")],
  start=["ერთი წინადადებით ჩაწერეთ, რის გაგება გინდათ.", "აირჩიეთ ერთი ნიმუში და მოარგეთ თქვენს სკოლას.", "სთხოვეთ 2–3 კოლეგას საცდელად შევსება და მხოლოდ შემდეგ გააგზავნეთ."],
  docs=[("questionnaire", "ინსტრუქცია და ნიმუშები", "კითხვარის_ინსტრუქცია_და_ნიმუშები.docx"), ("honest-answers", "სტატია: რატომ ვპასუხობთ „სწორად“", "სტატია_სოციალური_სასურველობის_ეფექტი.docx")]),
 dict(id="swot", k="school", tag="სკოლის დონე", name="SWOT ანალიზი",
  text="სკოლის ძლიერი და სუსტი მხარეების, შესაძლებლობებისა და საფრთხეების ანალიზი, სადაც ყოველ ჩანაწერს მტკიცებულება ახლავს: „საიდან ვიცით ეს?“ TOWS მატრიცით ანალიზი კონკრეტულ სტრატეგიებად იქცევა.",
  facts=[(W, "სამუშაო ჯგუფი, მასწავლებლები, მოსწავლეები, მშობლები"), (DL, "90-წუთიანი სამუშაო შეხვედრა"), ("შეიცავს", "3 სამუშაო ფურცელს, მათ შორის მოსწავლეებისთვის")],
  start=["მოამზადეთ ფოკუს-ჯგუფისა და უკუკავშირის ფორმის შედეგები.", "მონაწილეებმა ჯერ ჩუმად, ინდივიდუალურად ჩაწერონ თითო აზრი თითო ფურცელზე.", "ყოველ ჩანაწერზე იკითხეთ: „საიდან ვიცით ეს?“ და აირჩიეთ 2–4 სტრატეგია."],
  docs=[("swot", "მეთოდოლოგია და ფურცლები", "SWOT_ანალიზი_სკოლის_თვითშეფასებისთვის.docx")]),
 dict(id="intervention-plan", k="school", tag="სკოლის დონე", name="ინტერვენციების დაგეგმვის ინსტრუმენტი",
  text="ფოკუს-ჯგუფის მიგნებიდან სამოქმედო გეგმამდე: მიგნება, გამომწვევი მიზეზი, ინტერვენცია, პასუხისმგებელი, ვადა და როგორ გავზომავთ ცვლილებას.",
  facts=[(W, "სკოლის სამუშაო ჯგუფი და ადმინისტრაცია")], start=[],
  docs=[("intervention-plan", "ინსტრუმენტი", "ინტერვენციების_დაგეგმვის_ინსტრუმენტი.docx")]),
 dict(id="student-feedback", k="student", tag="მოსწავლის ხმა", name="მოსწავლის უკუკავშირის ფორმა",
  text="მოსწავლე აფასებს სწავლის პროცესს: რა ეხმარება, რა უჭირს და რას შეცვლიდა. მასწავლებელი შედეგებს აჯამებს, უზიარებს მოსწავლეებს და საგნის ფარგლებში ცვლილებას გეგმავს.",
  facts=[(W, "ყველა საგნის მასწავლებელი"), ("ფორმატი", "ქაღალდზე ან ციფრულად, Forms-ით"), (DL, "15 წუთი კლასში")],
  start=["აირჩიეთ ერთი კლასი.", "საჭიროების შემთხვევაში კითხვები საგანს მოარგეთ.", "შედეგების მოკლე შეჯამება მოსწავლეებს გაუზიარეთ და დაასახელეთ ერთი ცვლილება."],
  notes=["„საგანი“ და „კლასი“: კლასის დამრიგებლების ჩართულობა.", "„კლასი“: სკოლამ შეიმუშაოს უკუკავშირის მოგროვების სტრატეგია.", "კითხვა 6: დავაკონკრეტოთ შესწავლილი თემა საგნის სპეციფიკიდან გამომდინარე."],
  docs=[("feedback-form", "ფორმა", "მოსწავლის_უკუკავშირის_ფორმა.docx"), ("feedback-method", "მეთოდოლოგია", "მოსწავლის_უკუკავშირის_ფორმა_მეთოდოლოგია.docx")]),
 dict(id="summative", k="student teacher", tag="მოსწავლის ხმა", name="თვითშეფასება და ურთიერთშეფასება შემაჯამებელში",
  text="შემაჯამებელი დავალების ნიმუში, რომელშიც მოსწავლე იმავე კრიტერიუმებით აფასებს საკუთარ და თანაკლასელის ნამუშევარს, რომლითაც მასწავლებელი. ნიმუში მოქალაქეობიდანაა, მეთოდი კი ნებისმიერ საგანს ერგება.",
  facts=[(W, "საბაზო და საშუალო საფეხური"), ("შეიცავს", "მოსწავლის ფურცელს, რუბრიკას, მასწავლებლის თვითშეფასებას")],
  start=["კრიტერიუმები მოსწავლეებს დავალებამდე გააცანით.", "დაამატეთ თვითშეფასების ერთი სვეტი თქვენს რუბრიკაში.", "შეადარეთ მოსწავლისა და თქვენი შეფასება და ისაუბრეთ განსხვავებაზე."],
  docs=[("summative", "მეთოდოლოგია და ნიმუში", "შემაჯამებლის_მეთოდოლოგია_თვით_და_ურთიერთშეფასება.docx")]),
 dict(id="critical-friend", k="teacher", tag="მასწავლებლის რეფლექსია", name="კრიტიკული მეგობარი",
  text="კოლეგიალური უკუკავშირი წყვილში: ფოკუსს მასწავლებელი ირჩევს, საუბარი ფაქტებს ეყრდნობა და ერთი კონკრეტული ნაბიჯით მთავრდება. წყვილი შეიძლება სხვა სკოლიდანაც იყოს.",
  facts=[(W, "მასწავლებლების წყვილი ან სამეული"), ("ფორმატი", "დაკვირვება, ვიდეო, ნაშრომი ან ონლაინ"), (DL, "15 ან 30 წუთიანი საუბარი")],
  start=["აირჩიეთ კოლეგა, რომელსაც ენდობით.", "შეავსეთ ფოკუსის ბარათი: რა გინდათ გაიგოთ?", "ისაუბრეთ უკუკავშირის კიბით: დაზუსტება, დაფასება, კითხვა, შემდეგი ნაბიჯი."],
  docs=[("critical-friend", "ინსტრუმენტი და ფურცლები", "კრიტიკული_მეგობარი_ინსტრუმენტი.docx")]),
 dict(id="teacher-tips", k="teacher school", tag="მასწავლებლის რეფლექსია", name="მეთოდური რჩევები მასწავლებლებისა და დირექციისთვის",
  text="როგორ გამოიკვლიოს მასწავლებელმა საკუთარი პრაქტიკა და როგორ დაეხმაროს სკოლა: რჩევები მასწავლებელსა და დირექციას და ერთგვერდიანი „კვლევის გეგმა“. ზოგადი და ნებაყოფლობითი მასალაა, ნებისმიერ საგანს ერგება.",
  facts=[(W, "მასწავლებლები და სკოლის დირექცია"), ("შეიცავს", "რჩევებსა და კვლევის გეგმის ფურცელს")], start=[],
  docs=[("teacher-tips", "კვლევის გეგმა", "კვლევის_გეგმა.docx")]),
 dict(id="wall", k="student school", tag="სადამრიგებლო", name="გამოწვევების კედელი",
  text="კლასის თვალსაჩინო სივრცე: რა მახარებს, რა მიჭირს, ვინ დამეხმარება და რა შევძელი. დამრიგებელი კლასის პროფილს ადგენს, მოსწავლეთა თვითმმართველობა კი აქტიურად მონაწილეობს. პირველ კლასში ემოჯებით.",
  facts=[(W, "დამრიგებლები, I–XII კლასი"), ("რიტმი", "ყოველ პარასკევს მოკლე შეჯამება")], start=[],
  docs=[("wall", "მეთოდოლოგია მაკეტებით", "გამოწვევების_კედელი_მეთოდოლოგია.docx")]),
 dict(id="parent-card", k="school parent", tag="მშობლის ჩართვა", name="ბარათები მშობლისთვის",
  text="ორი ბარათი ოჯახისთვის. პირველი: როგორ წავიკითხოთ ნიშანი და კომენტარი და როდის მივწეროთ მასწავლებელს. მეორე: რა ვკითხოთ შვილს, რომ საკუთარი ნამუშევარი თავად შეაფასოს და შემდეგი ნაბიჯი დაგეგმოს.",
  facts=[(W, "მშობლები, დამრიგებლები, საგნის მასწავლებლები"), (DL, "კვირაში 10 წუთი ოჯახში")],
  start=["პირველ ბარათში ჩაწერეთ საკონტაქტო და საუბრის დრო.", "დაარიგეთ ბარათები მშობელთა კრებაზე და აჩვენეთ, სად ჩანს კომენტარი.", "ერთი თვის შემდეგ შეაგროვეთ მეორე ბარათის ანონიმური ნაწილი და ნახეთ, რა სჭირდებათ მშობლებს."],
  docs=[("parent-card", "ნიშანი და კომენტარი", "ბარათი_მშობლისთვის_ნიშანი_და_კომენტარი.docx"), ("parent-home", "თვითშეფასება და რეფლექსია სახლში", "ბარათი_მშობლისთვის_თვითშეფასება_სახლში.docx")]),
 dict(id="data-summary", k="school", tag="სკოლის დონე", name="სკოლის მონაცემების შემაჯამებელი ფურცელი",
  text="ერთი გვერდი, რომელზეც სკოლა აჯამებს გამოცდის შედეგს: სამი მიგნება, მტკიცებულება, მიზეზი და შემდეგი ნაბიჯი. ამით ვემზადებით კონსულტაციისთვისაც.",
  facts=[(W, "სკოლის სამუშაო ჯგუფი"), (DL, "30 წუთი, ინსტრუმენტის გამოცდის შემდეგ")],
  start=["შეაგროვეთ შევსებული ფორმები და დაკვირვებები.", "აირჩიეთ მხოლოდ სამი მიგნება და თითოეულს მიუწერეთ, საიდან იცით.", "ერთი ნაბიჯი გადაიტანეთ სკოლის განვითარების გეგმაში."],
  docs=[("data-summary", "შემაჯამებელი ფურცელი", "მონაცემების_შემაჯამებელი_ფურცელი.docx")]),
 dict(id="practice-card", k="school teacher", tag="გაზიარება", name="კარგი გამოცდილების ბარათი",
  text="ერთი გვერდი, რომლითაც თქვენს გამოცდილებას სხვა სკოლა გაიმეორებს: საჭიროება, ნაბიჯები, შედეგი, სირთულე და რჩევა.",
  facts=[(W, "მასწავლებლები და სკოლის სამუშაო ჯგუფი"), (DL, "20 წუთი")],
  start=["აირჩიეთ ერთი შემთხვევა, რომელმაც მართლა რაღაც შეცვალა.", "შეავსეთ ხუთი ველი და დაურთეთ გამოყენებული ფორმა.", "შეამოწმეთ, რომ მოსწავლეთა სახელები არ ჩანს, და გაუზიარეთ მენტორს."],
  docs=[("practice-card", "ბარათი", "კარგი_გამოცდილების_ბარათი.docx")]),
 dict(id="reading", k="school teacher", tag="საკითხავი მასალა", name="თვითშეფასება და რეფლექსია სკოლაში",
  text="მოკლე საკითხავი სამუშაო ჯგუფისთვის: რატომ ვრჩებით „სასურველ“ პასუხებზე, სამი საკვანძო კითხვა, ბრუკფილდის ოთხი ლინზა, გიბსის ციკლი, რუბრიკის ნიმუში და სარეფლექსიო კითხვები.",
  facts=[(W, "სკოლის სამუშაო ჯგუფი და მასწავლებლები"), ("შეიცავს", "5 გვერდს, გამოყენებული ლიტერატურით")],
  start=["წაიკითხეთ შეხვედრამდე.", "აირჩიეთ ერთი სარეფლექსიო კითხვა მე-9 თავიდან.", "განიხილეთ ის სამუშაო ჯგუფში."],
  docs=[("reading", "საკითხავი მასალა", "საკითხავი_მასალა.docx")]),
 dict(id="council-of-europe", k="school student", tag="სკოლის დონე", name="ევროპის საბჭოს მაგალითები",
  text="მზა აქტივობები ევროპის საბჭოს ორი გამოცემიდან: სკოლის თვითშეფასების ჯგუფი, მოსწავლის ხმა საბჭოში, უკუკავშირი სასწავლო დავალებებზე, გუნდური თვითშეფასება და ერთგვერდიანი დაგეგმვა.",
  facts=[("ფორმატი", "7 სლაიდი წიგნების ბმულებით")], start=[],
  docs=[("council-of-europe", "პრეზენტაცია", "ევროპის_საბჭოს_მაგალითები.pptx")]),
]
T = {t["id"]: t for t in TOOLS}

SW = [("s", "S", "ძლიერი მხარეები", "რა გამოგვდის კარგად?", "შიდა"), ("w", "W", "სუსტი მხარეები", "რა გვიჭირს?", "შიდა"),
 ("o", "O", "შესაძლებლობები", "რა გარე რესურსი გამოვიყენოთ?", "გარე"), ("t", "T", "საფრთხეები", "რა გარე ფაქტორი გვიშლის ხელს?", "გარე")]
SWOTFIG = '<figure class="swotfig"><ul>' + "".join(f'<li class="sw-{c}"><span class="ltr" aria-hidden="true">{l}</span><b>{n}</b><span>{q}</span><small>{g} გარემო</small></li>' for c, l, n, q, g in SW) + '</ul><figcaption>SWOT-ის ოთხი კომპონენტი</figcaption></figure>'
def view(name):
    if name == "council-of-europe":
        slides = json.load(open(f"{S}/slides.json", encoding="utf8"))
        return '<div class="slides">' + "".join(f'<img src="/img/slide-{i}.webp" width="1467" height="825" loading="lazy" alt="{esc("სლაიდი %d. " % i + ". ".join(s))}">' for i, s in enumerate(slides, 1)) + "</div>"
    v = open(f"{S}/views/{name}.html", encoding="utf8").read()
    v = re.sub(r"<p><em>©[^<]*</em></p>", "", v)  # საავტორო წარწერა გვერდის ბოლოშია (footer); Word და PDF ფაილებში უცვლელია
    v = re.sub(r"<colgroup>.*?</colgroup>", "", v, flags=re.S)
    v = re.sub(r' (style|class|width|height)="[^"]*"', "", v)
    def bullets(m):
        ps = re.findall(r"<p>(.*?)</p>", m[1], re.S)
        if ps and all(p.lstrip().startswith("•") for p in ps):
            return "<ul>" + "".join(f"<li>{p.lstrip()[1:].strip()}</li>" for p in ps) + "</ul>"
        return m[0]
    v = re.sub(r"<blockquote>(.*?)</blockquote>", bullets, v, flags=re.S)
    def heading(m):
        t = m[1]
        return f"<h3>{t}</h3>" if len(t) < 110 and not t.rstrip().endswith((":", ".")) else m[0]
    parts = re.split(r"(<table>.*?</table>)", v, flags=re.S)
    parts = [p if p.startswith("<table>") else re.sub(r"<p><strong>([^<]*)</strong></p>", heading, p) for p in parts]
    v = "".join(parts).replace("<table>", '<div class="scroll" tabindex="0"><table>').replace("</table>", "</table></div>")
    n = [0]
    def img(m):
        n[0] += 1; alt = re.search(r'alt="([^"]*)"', m[0])
        return f'<img src="/img/wall-{n[0]}.webp" width="1200" height="750" loading="lazy" alt="{WALL[n[0]-1]}">'
    v = re.sub(r"<img[^>]*>", img, v)
    if name == "swot": v = re.sub(r"(გამომდინარე ნაბიჯები</p>)", lambda m: m[1] + SWOTFIG, v, count=1)
    return v.replace("<a ", '<a target="_blank" rel="noopener" ')
WALL = ["გამოწვევების კედლის მაკეტი", "გამოწვევების კედლის მეორე მაკეტი", "გამოწვევების კედლის მესამე მაკეტი"]

def size(f):
    b = os.path.getsize(f"{R}/docs/{f}"); return f"{b/1e6:.1f} მბ" if b > 1e6 else f"{round(b/1000)} კბ"
def files(t):
    out, many = "", len(t["docs"]) > 1
    for d, label, name in t["docs"]:
        ext, l = name.rsplit(".", 1)[1], esc(label)
        w = "Word" if ext == "docx" else "PowerPoint"
        fill = "შეავსეთ ან შეცვალეთ" if ext == "docx" else "ჩამოტვირთეთ პრეზენტაცია"
        out += (f'<p class="fname">{l}</p>' if many else "") + f'<div class="file"><a class="btn" href="#read-{d}" aria-label="წაიკითხეთ სრულად: {l}">წაიკითხეთ სრულად</a><span class="act"><a class="more print" href="/docs/{d}.pdf" target="_blank" rel="noopener" aria-label="დაბეჭდეთ: {l}">დაბეჭდეთ</a><span class="size">PDF, {size(d + ".pdf")}</span></span><span class="act"><a class="more fill" href="/docs/{d}.{ext}" download="{esc(name)}" aria-label="{fill}: {l}">{fill}</a><span class="size">{w}, {size(d + "." + ext)}</span></span></div>'
    return out
def facts(t): return '<dl class="facts">' + "".join(f"<div><dt>{a}</dt>{e('dd', '%s.f%d' % (t['id'], i), b)}</div>" for i, (a, b) in enumerate(t["facts"])) + "</dl>"

# აიქონები: 24x24, ერთი სისქის ხაზი. ფერი ჯგუფის მიხედვით (k-school, k-student, k-teacher)
ICONS = {
 "focus-group": "M4 5h11v8H9l-3 3v-3H4zM18 9h2v8h-2v3l-3-3h-4",
 "questionnaire": "M4 4h16v12h-9l-4 4v-4H4zM10 8.500a2 2 0 1 1 2.800 1.800c-.6.300-.8.600-.8 1.200M12 13.500v.1",
 "swot": "M4 4h7v7H4zM13 4h7v7h-7zM4 13h7v7H4zM13 13h7v7h-7z",
 "intervention-plan": "M5 20V5M5 5h12l-2.500 3.500L17 12H5M10 20h10",
 "student-feedback": "M6 3h12v18H6zM9 8h6M9 12h6M9 16.500l1.500 1.500 3-3",
 "summative": "M4 7l2 2 3-4M12 7h8M4 14l2 2 3-4M12 14h8M12 19.500h8",
 "critical-friend": "M8.500 11a3.500 3.500 0 1 0 0-7 3.500 3.500 0 0 0 0 7zM2.500 20c0-4 2.500-6 6-6s6 2 6 6M15.500 4.300a3.500 3.500 0 0 1 0 6.400M17.500 14.500c2.500.7 4 2.500 4 5.500",
 "teacher-tips": "M9 18h6M10 21h4M9 15.500c0-2-3-3-3-6.500a6 6 0 0 1 12 0c0 3.500-3 4.500-3 6.500z",
 "wall": "M4 4h16v12H4zM8 8h3v4H8zM14 8h2M14 11h2M8 16l-1.500 4M16 16l1.500 4",
 "parent-card": "M4 11l8-7 8 7M6 9.500V20h12V9.500M12 17.500c-2-1.400-3-2.300-3-3.600a1.600 1.600 0 0 1 3-.8 1.600 1.600 0 0 1 3 .8c0 1.300-1 2.200-3 3.600z",
 "data-summary": "M5 3h14v18H5zM9 17v-4M12 17V8M15 17v-6",
 "practice-card": "M12 4l2.300 4.700 5.200.700-3.800 3.600.900 5.100-4.600-2.400-4.600 2.400.900-5.100L4.500 9.400l5.200-.700z",
 "reading": "M12 6c-2.500-1.800-5.500-2-9-1.500v14c3.500-.500 6.500-.300 9 1.500 2.500-1.800 5.500-2 9-1.500v-14c-3.500-.500-6.500-.300-9 1.500zM12 6v14",
 "council-of-europe": "M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18zM3 12h18M12 3c3 3 3.500 6 3.500 9S15 18 12 21M12 3C9 6 8.500 9 8.500 12S9 18 12 21",
 "school": "M3 10l9-6 9 6M5 9.500V20h14V9.500M10 20v-5h4v5M12 8.500v1",
 "start0": "M10.500 4a6.500 6.500 0 1 0 0 13 6.500 6.500 0 0 0 0-13zM15.500 15.500L21 21", "start1": "M4 20l1-4L16 5l3 3L8 19zM14 7l3 3",
 "start2": "M9 3h6M10 3v6l-5 9.500A1.700 1.700 0 0 0 6.500 21h11a1.700 1.700 0 0 0 1.500-2.500L14 9V3M7.500 15h9",
 "start3": "M12 15V4M8 7.500L12 3.500l4 4M5 12v8h14v-8"}
def ico(i, k="school"):
    return f'<span class="ico k-{k.split()[0]}" aria-hidden="true"><svg viewBox="0 0 24 24" width="26" height="26"><path d="{ICONS[i]}" fill="none" stroke="currentColor" stroke-width="1.700" stroke-linecap="round" stroke-linejoin="round"/></svg></span>'

# ბარათის ფერი და სურათები: სურათებს ქმნის _src/previews.sh (wall-N და slide-N უკვე არსებობს)
LOOK = {
 "focus-group": ("blue", ["pv-focus-group-full-7", "pv-focus-group-1", "pv-focus-group-full-11"]),
 "questionnaire": ("teal", ["pv-questionnaire-3", "pv-questionnaire-1", "pv-honest-answers-1"]),
 "swot": ("plum", ["pv-swot-2", "pv-swot-1", "pv-swot-4"]),
 "intervention-plan": ("sun", ["pv-intervention-plan-1"]),
 "student-feedback": ("teal", ["pv-feedback-form-2", "pv-feedback-form-1", "pv-feedback-method-1"]),
 "summative": ("sun", ["pv-summative-3", "pv-summative-1", "pv-summative-5"]),
 "critical-friend": ("coral", ["pv-critical-friend-4", "pv-critical-friend-1", "pv-critical-friend-7"]),
 "teacher-tips": ("blue", ["pv-teacher-tips-1"]),
 "wall": ("coral", ["wall-1", "wall-2", "wall-3"]),
 "parent-card": ("teal", ["pv-parent-card-1"]),
 "data-summary": ("blue", ["pv-data-summary-1"]),
 "practice-card": ("sun", ["pv-practice-card-1"]),
 "reading": ("teal", ["pv-reading-2", "pv-reading-1", "pv-reading-4"]),
 "council-of-europe": ("plum", ["slide-2", "slide-1", "slide-3"])}
WIDE = {"wall", "council-of-europe", "intervention-plan"}
def stage(i):
    ims = LOOK[i][1]
    ims = ims[:1]  # მარცხნივ თემატური ნახატია (_src/scenes.py), მარჯვნივ დოკუმენტი
    return f'<div class="stage scene sc-{i}{" wide" if i in WIDE else ""}{" one" if len(ims) == 1 else ""}" aria-hidden="true">' + "".join(f'<img src="/img/{m}.webp" alt="" loading="lazy">' for m in ims) + "</div>"

rows = ""
for t in TOOLS:
    rows += f'''<li class="c-{LOOK[t['id']][0]}" data-k="{t['k']}">{stage(t['id'])}{ico(t['id'], t['k'])}<p class="tag">{t['tag']}</p><h2><a href="/tools/{t['id']}.html">{e("span", t['id'] + ".name", t['name'])}</a></h2>{e("p", t['id'] + ".text", t['text'])}{facts(t)}</li>'''
    body = f'''<section class="band"><div class="wrap"><p class="crumb"><a href="/tools.html">ყველა ინსტრუმენტი</a></p>{e("h1", t['id'] + ".name", t['name'])}{e("p", t['id'] + ".text", t['text'], "lead")}{facts(t)}</div></section>
<section class="tight"><div class="wrap narrow c-{LOOK[t['id']][0]}">
{stage(t['id'])}
<div class="files">{files(t)}</div>
<div class="row"><a class="more" href="/schools.html?plan={t['id']}#planner">დაამატეთ თქვენს გეგმაში</a><button class="quiet" type="button" data-share>ბმულის გაზიარება</button></div>
<p class="status" id="shareStatus" role="status"></p><details class="howuse"><summary>როგორ გამოვიყენო ეს გვერდი?</summary><ol><li>„წაიკითხეთ სრულად“ აჩვენებს მთელ ტექსტს აქვე. არაფერი იწერება.</li><li>„დაბეჭდეთ“ ხსნის PDF-ს: დაბეჭდეთ და შეავსეთ ხელით.</li><li>„შეავსეთ ან შეცვალეთ“ იწერს ფაილს თქვენს კომპიუტერში: შეავსეთ და შეინახეთ.</li><li>შევსებული ფურცელი გაუგზავნეთ მენტორს. საიტზე პასუხები თავისით არ ჩნდება.</li></ol></details>'''
    if t["start"]:
        body += '<div class="begin"><h2>როგორ დავიწყოთ</h2><ol>' + "".join(e("li", f"{t['id']}.s{i}", s) for i, s in enumerate(t["start"])) + "</ol></div>"
    if t.get("notes"):
        body += '<div class="begin mnote"><h2>მენტორის შენიშვნები</h2><ul>' + "".join(e("li", f"{t['id']}.n{i}", s) for i, s in enumerate(t["notes"])) + "</ul></div>"
    many = len(t["docs"]) > 1
    for d, label, _ in t["docs"]:
        body += f'<article id="read-{d}" class="doc">{f"<h2>{label}</h2>" if many else ""}{view(d)}</article>'
    page("tools/" + t["id"], t["name"], t["text"], body + "</div></section>", "tools")

page("tools", "ინსტრუმენტები", "ავტორისეული ინსტრუმენტები სკოლის თვითშეფასების, რეფლექსიისა და უკუკავშირისთვის.",
 head("tools", "ინსტრუმენტები", "დალაგებულია იმ თანმიმდევრობით, როგორც მათ ვიყენებთ: ჯერ საჭიროების კვლევა და დაგეგმვა, შემდეგ კლასში დანერგვა. აირჩიეთ ის, რაც თქვენი სკოლის საჭიროებას პასუხობს, და მოარგეთ საკუთარ საგანს.") +
 f'''<section class="tight"><div class="wrap"><div class="finder"><label for="find">მოძებნეთ ინსტრუმენტი</label><input id="find" type="search" autocomplete="off" placeholder="მაგალითად: უკუკავშირი, SWOT">
<div class="chips" role="group" aria-label="ფილტრი"><button type="button" data-f="" aria-pressed="true">ყველა</button><button type="button" data-f="school" aria-pressed="false">სკოლის გუნდი</button><button type="button" data-f="student" aria-pressed="false">მოსწავლის ხმა</button><button type="button" data-f="teacher" aria-pressed="false">მასწავლებლის რეფლექსია</button><button type="button" data-f="parent" aria-pressed="false">მშობლის ჩართვა</button></div><p class="status" id="found" role="status"></p></div>
<ul class="toollist" id="findlist">{rows}</ul></div></section>''', "tools")

# ---------- მთავარი ----------
NEED = [("focus-group", "სკოლის საჭიროებების კვლევა"), ("questionnaire", "მონაცემების შეგროვება ანონიმური გამოკითხვით"), ("swot", "შიდა და გარე ფაქტორების ანალიზი"), ("intervention-plan", "განვითარების პრიორიტეტების დაგეგმვა"), ("student-feedback", "სწავლების შეფასება მოსწავლის პერსპექტივიდან"), ("critical-friend", "კოლეგიური დაკვირვება და პროფესიული რეფლექსია"), ("wall", "სასწავლო სირთულეების გამოვლენა კლასში"), ("parent-card", "მშობელთან კომუნიკაცია შეფასების შესახებ")]
STEPS = [("თვითშეფასება", "სად ვართ ახლა?", "/assess.html"), ("რეფლექსია", "რატომ არის ასე?", "/assess.html#reflect"), ("გადაწყვეტილება", "რას შევცვლით?", "/tools/intervention-plan.html"), ("განვითარება", "რა გაუმჯობესდა?", "/schools.html#planner")]
PLAN = [("მომზადება", "შესრულებულია", ["ფოკუს-ჯგუფები მასწავლებლებთან, მოსწავლეებთან და მშობლებთან", "სკოლების საჭიროებების ანალიზი", "კრიტერიუმებისა და ინსტრუმენტების შემუშავება და განხილვა"]),
 ("განხორციელება", "დეკემბრიდან", ["ინსტრუმენტების გამოცდა კლასებში", "ჩართვა სკოლის ხარისხის განვითარების გეგმაში", "მონაცემების ანალიზი და კონსულტაცია თითოეულ სკოლასთან"]),
 ("მონიტორინგი და რეფლექსია", "სასწავლო წლის ბოლოს", ["ანალიტიკური ანგარიში", "საუკეთესო გამოცდილების გაზიარება სკოლებს შორის"])]
START = [("აირჩიეთ", "ის ინსტრუმენტი, რომელიც თქვენი სკოლის ფოკუს-ჯგუფის მიგნებას პასუხობს."), ("მოარგეთ", "საგანს, ასაკს და კლასის რესურსს. შეცვლა თავისუფლად შეიძლება."),
 ("გამოსცადეთ", "ერთ კლასში და ჩაინიშნეთ, რა შეიცვალა მოსწავლეებთან."), ("გაუზიარეთ", "თქვენი ვერსია და ნიმუში სხვებს. ასე იზრდება ეს ბაზა.")]
page("index", "თვითშეფასებიდან განვითარებამდე", "ნანა მარღანიას საგანმანათლებლო პლატფორმა სკოლებისთვის: თვითშეფასება, რეფლექსია, უკუკავშირი და მზა ინსტრუმენტები.",
 f'''<section class="hero"><div class="wrap"><img class="emblem" src="/img/logo.svg" width="250" height="260" alt=""><h1>{e("span", "home.h1", "თვითშეფასებიდან")} {e("span", "home.h2", "განვითარებამდე", "gold")}</h1>
{e("p", "home.lead", "სკოლების თანამშრომლობისა და რეფლექსიის სივრცე. აქ თავმოყრილია ინსტრუმენტები, რომლებიც სამ სკოლასთან ერთად შევიმუშავეთ ფოკუს-ჯგუფების მიგნებებზე დაყრდნობით.", "lead")}
<p class="actions"><a class="btn" href="/assess.html">შეაფასეთ თქვენი სკოლა</a><a class="link" href="/tools.html">ყველა ინსტრუმენტი</a></p>
<ol class="steps">{"".join(f'<li><a href="{u}"><b>{a}</b><span>{b}</span></a></li>' for a, b, u in STEPS)}</ol></div></section>
<section><div class="wrap split"><div class="needhead">{e("h2", "home.need", "ინსტრუმენტები საჭიროებების მიხედვით")}<img src="/img/scene-home.svg" width="460" height="400" alt="" loading="lazy"></div><ul class="needs">{"".join(f'<li><a class="withico" href="/tools/{i}.html">{ico(i, T[i]["k"])}{e("b", f"need.{i}", q)}{e("span", i + ".name", T[i]["name"])}</a></li>' for i, q in NEED)}</ul></div></section>
<section class="lined"><div class="wrap">{e("h2", "start.title", "როგორ დავიწყოთ")}{e("p", "start.intro", "დაიწყეთ ერთი ინსტრუმენტით და ერთი კლასით. ყოველი გამოყენება სკოლის თვითშეფასებისთვისაც გამოდგება და მასწავლებლის პორტფოლიოსთვისაც.", "intro")}
<ol class="howto">{"".join(f'<li>{ico(f"start{i}", "student")}{e("h3", f"start{i}.a", a)}{e("p", f"start{i}.b", t)}</li>' for i, (a, t) in enumerate(START))}</ol></div></section>
<section class="tint idea"><div class="wrap">{e("p", "home.idea", "თვითშეფასება არ არის მხოლოდ არსებული მდგომარეობის აღწერა. ეს არის პრობლემების სიღრმისეული გააზრების, გადაწყვეტილებების მიღებისა და სკოლის უწყვეტი განვითარების საფუძველი.")}</div></section>
<section><div class="wrap">{e("h2", "home.plan", "სამოქმედო გეგმა")}{e("p", "home.planintro", "მენტორინგი სამ ეტაპად მიმდინარეობს. ინსტრუმენტების შემუშავება და განხილვა სამივე სკოლასთან დასრულდა, დეკემბრიდან იწყება მათი გამოცდა და სკოლის სისტემაში ჩართვა.", "intro")}
<ol class="plan">{"".join(f'<li>{e("p", f"plan{i}.when", w, "tag")}{e("h3", f"plan{i}.name", n)}<ul>{"".join(e("li", f"plan{i}.{j}", x) for j, x in enumerate(xs))}</ul></li>' for i, (n, w, xs) in enumerate(PLAN))}</ol><p class="planmore"><a class="more" href="/plan.html">ნახეთ ექვსივე აქტივობა და საჭირო ინსტრუმენტები</a></p></div></section>
<section class="lined"><div class="wrap person"><img src="/img/mentor.webp" width="177" height="177" alt="ნანა მარღანია"><div>{e("h2", "about.title", "ნანა მარღანია")}{e("p", "home.mentor", "მენტორი მასწავლებელი, განათლების ხარისხის ავტორიზაციის ექსპერტი, ევროპის საბჭოს ექსპერტ-ფასილიტატორი და ტრენერი.")}<p class="footlinks"><a class="more" href="/about.html">გაიცანით მენტორი</a><a class="more" href="/about.html#contact">მოგვწერეთ</a></p></div></div></section>''')

# ---------- თვითშეფასება ----------
AUSE = [["მართვა და საერთო ხედვა", "ეყრდნობა თუ არა სკოლის გადაწყვეტილებები მონაცემებსა და გულწრფელ პასუხებს", "სკოლის განვითარების გეგმის განახლებაში"], ["სწავლება და სწავლა", "ცვლის თუ არა სწავლებას მოსწავლის შედეგები, თვითშეფასება და კოლეგის დაკვირვება", "კლასში დასანერგი ინსტრუმენტის არჩევაში"], ["რეფლექსია და უკუკავშირი", "რამდენად კონკრეტული, რეგულარული და უსაფრთხოა უკუკავშირი", "კრიტიკული მეგობრისა და გამოწვევების კედლის დანერგვაში"], ["დაგეგმვა და მონიტორინგი", "აქვს თუ არა აქტივობას პასუხისმგებელი, ვადა და შედეგის ნიშნები, და ზიარდება თუ არა გამოცდილება", "ანალიტიკურ ანგარიშსა და სკოლებს შორის გაზიარებაში"]]
AWHEN = [["ახლა", "საწყისი სურათი", "სკოლა ავსებს კითხვარს და შედეგს მენტორს უგზავნის. ყველაზე დაბალი მიმართულება აჩვენებს, საიდან დაიწყოს."], ["წლის განმავლობაში", "ერთი ცვლილება", "სკოლა ირჩევს ერთ ინსტრუმენტს, ცდის კლასში და აგროვებს მტკიცებულებას: შევსებულ ფორმას, ოქმს ან ნიმუშს."], ["სასწავლო წლის ბოლოს", "შედარება", "სკოლა იმავე კითხვარს ხელახლა ავსებს. განსხვავება აჩვენებს, რა შეიცვალა, და აისახება ანალიტიკურ ანგარიშში."]]
UCOL = ["მიმართულება", "რას გვაჩვენებს", "რაში გამოგვადგება"]
def purpose():
    rows = "".join(f'<tr><th scope="row">{a}</th><td><span class="rlab">{UCOL[1]}</span>{e("div", f"ause{i}.b", b)}</td><td><span class="rlab">{UCOL[2]}</span>{e("div", f"ause{i}.c", c)}</td></tr>' for i, (a, b, c) in enumerate(AUSE))
    when = "".join(f'<li>{e("p", f"awhen{i}.a", a, "tag")}{e("h3", f"awhen{i}.b", b)}{e("p", f"awhen{i}.c", c)}</li>' for i, (a, b, c) in enumerate(AWHEN))
    return (f'<section class="noprint" id="purpose"><div class="wrap">{e("h2", "purpose.title", "რა შედეგს მივიღებთ და რაში გამოგვადგება")}{e("p", "purpose.intro", "კითხვარი სკოლებს ერთმანეთს არ ადარებს. ის აჩვენებს, სად დგას სკოლა ახლა და რა შეიცვალა წლის ბოლოს.", "intro")}<ol class="plan">{when}</ol>'
            f'<table class="rhythm"><thead><tr>{"".join(f"<th scope=col>{c}</th>" for c in UCOL)}</tr></thead><tbody>{rows}</tbody></table>'
            f'{e("p", "purpose.note", "ქულა სკოლის საკუთარი აზრია და არა დამოუკიდებელი მტკიცებულება. ამიტომ განხილვისას თითოეულ პასუხზე იკითხეთ: „საიდან ვიცით ეს?“", "note")}<p class="read"><a href="/school-strategy.html">თვითშეფასებიდან სკოლის განვითარების გეგმამდე</a></p></div></section>')
page("assess", "თვითშეფასება და რეფლექსია", "სკოლის თვითშეფასების მოკლე კითხვარი და რეფლექსიის ფურცელი.",
 head("assess", "სკოლის თვითშეფასება", "შეაფასეთ თორმეტი დებულება. შედეგი გაჩვენებთ, რომელი მიმართულება საჭიროებს მეტ ყურადღებას, რა კითხვებით დაიწყოთ განხილვა და რომელი ინსტრუმენტი დაგეხმარებათ.") +
 f'''<section class="tint tight" id="assess"><div class="wrap">{e("p", "assess.note", "ჯერ მიუთითეთ სკოლა, შემდეგ უპასუხეთ დებულებებს. პასუხები მხოლოდ თქვენს ბრაუზერში ინახება. მენტორი შედეგს მიიღებს მხოლოდ მაშინ, თუ თავად გაუგზავნით. კითხვარი შიდა განხილვისთვისაა და ოფიციალურ შეფასებას არ ცვლის.", "note")}<form id="assessForm" novalidate></form><div id="result" class="result" tabindex="-1" hidden></div></div></section>
{purpose()}<section id="reflect" class="lined"><div class="wrap split"><div>{e("h2", "reflect.title", "რეფლექსიის ფურცელი")}{e("p", "reflect.intro", "აირჩიეთ ერთი კონკრეტული შემთხვევა და უპასუხეთ ოთხ კითხვას. ჩანაწერი მხოლოდ თქვენს ბრაუზერში ინახება, ამიტომ საერთო კომპიუტერზე მუშაობის შემდეგ წაშალეთ. მოსწავლეთა სახელები ნუ ჩაწერთ.", "intro")}</div>
<form id="reflectForm">{"".join(f'<label for="r{i}">{q}</label><textarea id="r{i}" rows="3"></textarea>' for i, q in enumerate(["რა მოხდა?", "რა იყო კარგი და რა გაგიჭირდათ?", "რატომ მოხდა ასე? რა მტკიცებულება გაქვთ?", "რას გააკეთებთ სხვაგვარად და როდის?"], 1))}
<div class="row"><button class="btn" type="submit">ფაილად ჩამოტვირთვა</button><button class="quiet" type="button" id="clearReflect">ჩანაწერის წაშლა</button></div><p class="status" id="reflectStatus" role="status"></p></form></div></section>''', "assess")

# ---------- სკოლები ----------
SCH = [("obcha", "სსიპ ბაღდათის მუნიციპალიტეტის გიორგი გეწაძის სახელობის სოფელ პირველი ობჩის საჯარო სკოლა"),
 ("dimi1", "სსიპ ბაღდათის მუნიციპალიტეტის სოფელ დიმის №1 საჯარო სკოლა"),
 ("dimi", "სსიპ ბაღდათის მუნიციპალიტეტის სოფელ დიმის საჯარო სკოლა")]
EXP = [("მორგებული ინსტრუმენტი", "საგნისა და კლასის მითითებით."), ("შევსებული ნიმუში", "მოსწავლეთა სახელების გარეშე."), ("მოკლე რეფლექსია", "რა გავაკეთეთ, რა შეიცვალა და რას შევცვლიდით.")]
# სკოლის მიერ მონიშნული ინსტრუმენტები: _src/used.json (სკოლა: ინსტრუმენტების id-ები). ივსება მხოლოდ სკოლის წერილის შემდეგ
USED = json.load(open(f"{S}/used.json", encoding="utf8"))
def usedby(i):
    if not USED.get(i): return ""
    return '<p class="tag">გამოყენებული ინსტრუმენტები</p><ul class="usedlist">' + "".join(f'<li><a href="/tools/{x}.html">{esc(T[x]["name"])}</a></li>' for x in USED[i]) + "</ul>"
opts = "".join(f'<option value="{i}">{esc(n.replace("სსიპ ბაღდათის მუნიციპალიტეტის ", ""))}</option>' for i, n in SCH)
page("schools", "პარტნიორი სკოლები", "სამი პარტნიორი სკოლა, აქტივობების დამგეგმავი და გამოცდილების გაზიარება.",
 head("schools", "პარტნიორი სკოლები", "სამი სკოლა თვითშეფასების, რეფლექსიისა და უკუკავშირის კულტურას ერთად ავითარებს.") +
 f'''<section class="tight"><div class="wrap"><ul class="schools">{"".join(f'<li data-link="{i}.link" data-url=""><img class="pic" src="/img/scene-school-{i}.svg" width="360" height="190" alt="">{ico("school")}{e("h2", i + ".name", n)}{usedby(i)}<div class="mine" data-mine="{i}" hidden></div><div class="door"></div></li>' for i, n in SCH)}</ul></div></section>
<section class="tint" id="used"><div class="wrap split"><div>{e("h2", "used.title", "რა გამოვიყენეთ")}{e("p", "used.intro", "მონიშნეთ ინსტრუმენტები, რომლებიც სკოლამ უკვე გამოიყენა, და გაუგზავნეთ მენტორს. ამის შემდეგ სია სკოლის ბარათზე გამოჩნდება.")}</div>
<form id="usedForm" data-to="{MAIL}"><label for="uSchool">სკოლა</label><select id="uSchool"><option value="">აირჩიეთ სკოლა</option>{opts}</select><fieldset id="uTools" disabled><legend>გამოყენებული ინსტრუმენტები</legend><div class="pick">{"".join(f'<label class="tick"><input type="checkbox" value="{t["id"]}"><span>{esc(t["name"])}</span></label>' for t in TOOLS)}</div></fieldset><div class="row" id="uSend" hidden><a class="btn" id="uGmail" target="_blank" rel="noopener" href="#used">გაუგზავნეთ მენტორს</a><a class="more" id="uMail" href="#used">სხვა ელფოსტით</a></div><p class="status" id="uStatus" role="status">ჯერ აირჩიეთ სკოლა.</p></form></div></section>
<section id="planner"><div class="wrap">{e("h2", "planner.title", "აქტივობების დამგეგმავი")}{e("p", "planner.intro", "ჩაწერეთ აქტივობა, თარიღი და სტატუსი. ჩანაწერები მხოლოდ თქვენს ბრაუზერში ინახება და სხვა სკოლები ვერ ხედავენ. მენტორისთვის გასაგზავნად ცხრილი ფაილად ჩამოტვირთეთ.", "intro")}
<div class="plannerbox"><form id="planForm" novalidate><label class="wide" for="pTitle">აქტივობა</label><input class="wide" id="pTitle" maxlength="120" placeholder="მაგალითად: ფოკუს-ჯგუფის შეხვედრა">
<div><label for="pSchool">სკოლა</label><select id="pSchool">{opts}</select></div><div><label for="pDate">თარიღი</label><input id="pDate" type="date"></div><div><label for="pStatus">სტატუსი</label><select id="pStatus"><option value="planned">დაგეგმილი</option><option value="progress">მიმდინარე</option><option value="done">შესრულებული</option></select></div>
<label class="wide" for="pNote">მოკლე აღწერა ან შედეგი</label><textarea class="wide" id="pNote" rows="2" maxlength="500"></textarea>
<div class="row wide"><button class="btn" type="submit">აქტივობის დამატება</button><p class="status" id="planMsg" role="status"></p></div></form>
<div><p id="planCount" class="count"></p><ul id="planList" class="planlist"></ul><div class="row"><button class="quiet" type="button" id="planCsv">ცხრილის ჩამოტვირთვა (CSV)</button></div></div></div></div></section>
<section><div class="wrap split"><div>{e("h2", "exp.title", "სკოლების გამოცდილება")}{e("p", "exp.intro", "ეს ბაზა სკოლების მორგებული ვერსიებითა და ნიმუშებით იზრდება. თუ ინსტრუმენტი თქვენს საგანს მოარგეთ ან კლასში გამოსცადეთ, ატვირთეთ Teams-ის გუნდის „თვითშეფასება და რეფლექსია – ბაღდათის სკოლები“ საქაღალდეში „სკოლების გამოცდილება“, თქვენი სკოლის ქვესაქაღალდეში.", "intro")}</div>
<ul class="needs plain">{"".join(f'<li>{e("b", f"exp{i}.a", a)}{e("span", f"exp{i}.b", b)}</li>' for i, (a, b) in enumerate(EXP))}</ul></div></section>''', "schools")

# ---------- კალენდარი ----------
# ღონისძიებები: _src/events.json (kind: შეხვედრა, ვადა ან ეტაპი; time შეიძლება ცარიელი იყოს)
EVENTS = sorted(json.load(open(f"{S}/events.json", encoding="utf8")), key=lambda x: x["date"])
KIND = {"შეხვედრა": "meet", "ვადა": "due", "ეტაპი": "stage"}
def event(x):
    d = ".".join(reversed(x["date"].split("-")))
    when = f'<time datetime="{x["date"]}">{d}</time>' + (f'<span>{x["time"]}</span>' if x["time"] else "")
    return f'<li class="{KIND[x["kind"]]}" data-date="{x["date"]}" data-time="{x["time"]}" tabindex="-1"><p class="when">{when}<span>{x["kind"]}</span></p><h3>{esc(x["title"])}</h3><p class="place">{esc(x["place"])}</p><p class="what">{esc(x["note"])}</p></li>'
RHYTHM = [["მომზადება", "შესრულებულია", [["თვითშეფასებისა და რეფლექსიის არსებული გამოცდილების შესწავლა", ["ფოკუს-ჯგუფები მასწავლებლებთან, მოსწავლეებთან და მშობლებთან, მიგნებების ანალიზი"], "სამუშაო ჯგუფი და მენტორი", "ფოკუს-ჯგუფის ანგარიში"], ["თვითშეფასებისა და უკუკავშირის ინსტრუმენტების შემუშავება", ["ინსტრუმენტების განხილვა და სკოლის შენიშვნების გათვალისწინება"], "სამუშაო ჯგუფი და მენტორი", "ინსტრუმენტების საბოლოო ვერსია ინსტრუქციით"]]], ["განხორციელება", "დეკემბრიდან", [["სამუშაო შეხვედრა სკოლებთან და ინსტრუმენტების დანერგვა", ["სკოლა ირჩევს ინსტრუმენტს, პასუხისმგებელსა და ვადას", "ყოველ კვირას: გამოწვევების კედლის შეჯამება", "შემაჯამებლისას: თვითშეფასება და ურთიერთშეფასება რუბრიკით", "სემესტრში ერთხელ მაინც: კრიტიკული მეგობრის ციკლი", "სემესტრის ბოლოს: მოსწავლის უკუკავშირის ფორმა"], "სამუშაო ჯგუფი, დამრიგებლები, საგნის მასწავლებლები", "ინტერვენციის გეგმა და შევსებული ფორმები"], ["მონაცემების გაცნობა, კონსულტაცია და ანალიზში მხარდაჭერა", ["შედეგების შეჯამება და ერთი ცვლილების შეტანა სკოლის განვითარების გეგმაში"], "სამუშაო ჯგუფი და მენტორი", "სკოლის მონაცემების შემაჯამებელი ფურცელი"]]], ["მონიტორინგი და რეფლექსია", "სასწავლო წლის ბოლოს", [["მონაცემების ანალიზი და ანგარიშის მომზადება", ["ფოკუს-ჯგუფი ან გამოკითხვა: რა შეიცვალა წლის განმავლობაში", "მიგნებებისა და რეკომენდაციების განხილვა"], "სამუშაო ჯგუფი და მენტორი", "ანალიტიკური ანგარიში"], ["საუკეთესო პრაქტიკის გაზიარება", ["სამი სკოლის ერთობლივი შეხვედრა და წარმატებული მაგალითების წარდგენა"], "სამუშაო ჯგუფები და მენტორი", "კარგი გამოცდილების ბარათი"]]]]
RCOL = ["აქტივობა გეგმიდან", "რას აკეთებს სკოლა", "ვინ", "მტკიცებულება"]
def rhythm():
    out, n = "", 0
    for s, when, acts in RHYTHM:
        out += f'<tbody><tr class="rstage"><th colspan="4" scope="colgroup"><span>{s}</span> <small>{when}</small></th></tr>'
        for a, do, who, proof in acts:
            n += 1
            lab = lambda j: f'<span class="rlab">{RCOL[j]}</span>'
            todo = e("div", f"ryt{n}.do0", do[0]) if len(do) == 1 else "<ul>" + "".join(e("li", f"ryt{n}.do{i}", d) for i, d in enumerate(do)) + "</ul>"
            out += f'<tr><th scope="row"><span class="rnum">{n}</span>{e("span", f"ryt{n}.a", a)}</th><td>{lab(1)}{todo}</td><td>{lab(2)}{e("div", f"ryt{n}.who", who)}</td><td>{lab(3)}{e("div", f"ryt{n}.proof", proof)}</td></tr>'
        out += "</tbody>"
    return '<table class="rhythm"><thead><tr>' + "".join(f'<th scope="col">{c}</th>' for c in RCOL) + f"</tr></thead>{out}</table>"
page("calendar", "კალენდარი", "შეხვედრები, ვადები, ეტაპები და სკოლის წლიური რიტმი.",
 head("calendar", "კალენდარი", "შეხვედრები, ვადები და ეტაპები ერთ ადგილას. ნებისმიერი ღონისძიება შეგიძლიათ თქვენს ტელეფონის ან Outlook-ის კალენდარში დაამატოთ.") +
 f'''<section class="tight"><div class="wrap calbox"><div class="cal" id="cal" hidden><div class="calhead"><button type="button" id="calPrev" aria-label="წინა თვე">‹</button><h2 id="calTitle" aria-live="polite"></h2><button type="button" id="calNext" aria-label="შემდეგი თვე">›</button></div>
<div class="calgrid" id="calGrid"></div><p class="legend"><span class="meet">შეხვედრა</span><span class="due">ვადა</span><span class="stage">ეტაპი</span></p></div>
<div><h2>რა იგეგმება</h2><p id="noEvents" hidden>ახალი ღონისძიება ჯერ არ არის დაგეგმილი.</p><ul class="events" id="events">{"".join(event(x) for x in EVENTS)}</ul><details id="pastBox" hidden><summary>უკვე ჩატარდა</summary><ul class="events" id="past"></ul></details></div></div></section>
<section class="tint tight"><div class="wrap">{e("h2", "rhythm.title", "სკოლის წლიური რიტმი სამოქმედო გეგმის მიხედვით")}{e("p", "rhythm.intro", "ცხრილი მიჰყვება რეგიონალური მენტორინგის სამოქმედო გეგმის სამ ეტაპსა და ექვს აქტივობას. სკოლას შეუძლია ის თავისი განვითარების გეგმაში გადაიტანოს და პასუხისმგებლები დაუნიშნოს.", "intro")}
{rhythm()}
<div class="row"><a class="more" href="/plan.html">სამოქმედო გეგმა ნაბიჯებად</a><a class="more" href="/schools.html#planner">დაგეგმეთ თქვენი სკოლის აქტივობა</a></div></div></section>''', "calendar")

# ---------- ლიტერატურა ----------
LIT = json.load(open(f"{S}/lit.json", encoding="utf8"))
# ყდები ჩვენი ნახატებია (წიგნების ნამდვილ ყდებს არ ვიყენებთ): ფერი ტიპს აჩვენებს, ნიშანი თემას
BTYPE = {"სახელმძღვანელო": "guide", "წიგნი": "book", "სტატია": "article", "კვლევა": "study"}
BICON = {
 "find": "M10.500 4a6.500 6.500 0 1 0 0 13 6.500 6.500 0 0 0 0-13zM15.500 15.500L21 21",
 "check": "M5 4h14v16H5zM8 9l1.500 1.500L12 8M14 9.500h2.500M8 15l1.500 1.500L12 14M14 15.500h2.500",
 "school": "M3 10l9-6 9 6M5 9.500V20h14V9.500M10 20v-5h4v5",
 "cycle": "M19 8a8 8 0 0 0-14-1M5 3v4h4M5 16a8 8 0 0 0 14 1M19 21v-4h-4",
 "people": "M8 11a3 3 0 1 0 0-6 3 3 0 0 0 0 6zM16 11a3 3 0 1 0 0-6 3 3 0 0 0 0 6zM2.500 19c0-3 2.500-5 5.500-5s5.500 2 5.500 5M14.500 14.200c3.500-.8 7 1.300 7 4.800",
 "voice": "M4 5h16v11h-8l-4 4v-4H4zM8 9h8M8 12.500h5",
 "glasses": "M6.500 17a3.500 3.500 0 1 0 0-7 3.500 3.500 0 0 0 0 7zM17.500 17a3.500 3.500 0 1 0 0-7 3.500 3.500 0 0 0 0 7zM10 13c1-1 3-1 4 0M3 13l2-7M21 13l-2-7",
 "ladder": "M8 3v18M16 3v18M8 7h8M8 12h8M8 17h8",
 "shield": "M12 3l8 3v6c0 4.500-3.500 7.500-8 9-4.500-1.500-8-4.500-8-9V6zM8.500 12l2.500 2.500 4.500-5",
 "chart": "M4 4v16h16M8 16v-4M12 16V8M16 16v-6",
 "grow": "M12 21v-9M12 12c0-4 3-6 7-6 0 4-3 6-7 6zM12 15c0-3-2.500-5-6.500-5 0 3.500 2.500 5 6.500 5z",
 "star": "M12 3.500l2.600 5.400 5.900.8-4.300 4.100 1 5.900L12 16.900l-5.200 2.800 1-5.900L3.500 9.700l5.900-.8z",
 "grid": "M4 4h7v7H4zM13 4h7v7h-7zM4 13h7v7H4zM13 13h7v7h-7z",
 "net": "M12 8a2.500 2.500 0 1 0 0-5 2.500 2.500 0 0 0 0 5zM5 20a2.500 2.500 0 1 0 0-5 2.500 2.500 0 0 0 0 5zM19 20a2.500 2.500 0 1 0 0-5 2.500 2.500 0 0 0 0 5zM10.800 7.700L6.300 15.300M13.200 7.700l4.500 7.600M7.500 17.500h9",
 "video": "M3 6h12v12H3zM15 10.500l6-3.500v10l-6-3.500z"}
BPIC = {"lit-ear": "find", "lit-form": "check", "lit-manage": "school", "lit-hgios": "cycle", "lit0": "people", "lit1": "voice", "lit2": "school", "lit3": "glasses", "lit4": "ladder", "lit5": "shield", "lit6": "chart", "lit7": "grow", "lit8": "star", "lit9": "grid", "lit10": "net", "lit11": "people", "lit12": "video"}
def cover(x):
    return f'''<svg class="cover" viewBox="0 0 96 132" aria-hidden="true"><path class="pg" d="M8 8h82v118H8z"/><path class="bk" d="M6 4h80a4 4 0 0 1 4 4v112H12a6 6 0 0 0-6 6z"/><path class="sp" d="M6 4h9v117a7 7 0 0 0-9 5z"/><path class="ln" d="M26 20h40M26 28h24"/><circle class="ci" cx="52" cy="76" r="29"/><svg x="33" y="57" width="38" height="38" viewBox="0 0 24 24"><path class="ic" d="{BICON[BPIC.get(x["key"], "find")]}"/></svg></svg>'''
def lit(x):
    lang = "" if re.search("[ა-ჰ]", x["title"]) else ' lang="en"'
    name = f'<a href="{esc(x["url"])}" target="_blank" rel="noopener">{esc(x["title"])}</a>' if x.get("url") else esc(x["title"])
    short = x.get("pages") and max(len(q) for q, n in x["pages"]) < 12
    more = f'<ul class="litpages{" pills" if short else ""}">{"".join(f'<li><a href="{esc(x["url"])}#page={n}" target="_blank" rel="noopener">{esc(q)}</a></li>' for q, n in x["pages"])}</ul>' if x.get("pages") else ""
    if x.get("local"): more += f'<p class="read"><a href="{x["local"]}">ქართული შეჯამება</a></p>'
    if x.get("isbn"): more += f'<p class="by">ISBN {x["isbn"]}</p>'
    return f'<li data-k="{x["type"]}" class="b-{BTYPE[x["type"]]}">{cover(x)}<div><p class="tag">{x["type"]}</p><h2{lang}>{name}</h2><p class="by">{esc(", ".join(filter(None, [x["author"], x["year"]])))}</p>{e("p", x["key"], x["desc"])}{more}</div></li>'
kinds = list(dict.fromkeys(x["type"] for x in LIT))
STARTERS = [("/tools/reading.html", "reading", "თვითშეფასება და რეფლექსია სკოლაში", "მიდგომები, მეთოდები და ინსტრუმენტები სამუშაო ჯგუფისთვის."),
 ("/formative.html", "summative", "განმავითარებელი შეფასება", "ცხრა მარტივი ხერხი გაკვეთილისთვის, წიგნის გვერდების მითითებით."),
 ("/school-strategy.html", "data-summary", "თვითშეფასებიდან სკოლის განვითარების გეგმამდე", "დიაგრამები, კითხვები და მზა ფურცლები სკოლის გუნდისთვის.")]
page("library", "ლიტერატურა", "კვლევები, წიგნები და გზამკვლევები თვითშეფასებასა და რეფლექსიაზე.",
 head("library", "ლიტერატურა", "კვლევები, წიგნები და სახელმძღვანელოები, რომლებსაც ჩვენი ინსტრუმენტები ეყრდნობა, და დამატებითი მასალა თვითშეფასებასა და რეფლექსიაზე.") +
 f'''<section class="tight"><div class="wrap">{e("h2", "lib.start", "დაიწყეთ აქედან")}{e("p", "lib.starttext", "სამი მოკლე მასალა ქართულად, რომლებიც სამუშაო ჯგუფს პირველივე შეხვედრისთვის გამოადგება.", "intro")}<ul class="starters">{"".join(f'<li><a href="{u}"><img src="/img/scene-{g}.svg" width="640" height="300" alt="" loading="lazy"><b>{e("span", f"ls{i}.a", a)}</b>{e("span", f"ls{i}.b", c)}</a></li>' for i, (u, g, a, c) in enumerate(STARTERS))}</ul></div></section>
<section class="tint tight"><div class="wrap">{e("h2", "lib.all", "წიგნების თარო")}<div class="finder"><label for="find">მოძებნეთ ავტორით ან სათაურით</label><input id="find" type="search" autocomplete="off"><div class="chips" role="group" aria-label="ფილტრი"><button type="button" data-f="" aria-pressed="true">ყველა</button>{"".join(f'<button type="button" data-f="{k}" aria-pressed="false">{k}</button>' for k in kinds)}</div><p class="status" id="found" role="status"></p></div>
<ul class="toollist lit" id="findlist">{"".join(lit(x) for x in LIT)}</ul></div></section>''', "library")

# ---------- განმავითარებელი შეფასება: ამონარიდები წიგნიდან ----------
# (სათაური, როგორ გამოვიყენოთ, [(წარწერა, PDF-ის გვერდი)]). გვერდის ნომერი წიგნშიც და PDF-შიც ერთია. ტექსტი შეჯამებაა, არა ციტატა.
BOOK = next(x for x in LIT if x["key"] == "lit-form")
FORM = [
 ("ობიექტური თვითშეფასება", "მოსწავლე კრიტერიუმებით ხედავს, სად არის და რა დარჩა სასწავლი.", [
  ("სწავლის აღრიცხვის ფორმა", "თემა დაყავით ქვეთემებად. თითოეულის შემდეგ მოსწავლე თავად მონიშნავს დონეს (დამწყები, განვითარებადი, ექსპერტი) და პასუხობს ორ კითხვას: რა ვისწავლე და კიდევ რა დამრჩა შესასწავლი? თუ კლასის უმეტესობა თავს დამწყებად მიიჩნევს, მასალას დაუბრუნდით.", [("გვ. 90–93", 90), ("შაბლონი, გვ. 153", 153)]),
  ("შეფასების რუბრიკა", "კრიტერიუმები მოსწავლეებს წინასწარ გააცანით, უკეთესია, მათთან ერთად შეიმუშაოთ. რუბრიკით მოსწავლე საკუთარ ნამუშევარს დამოუკიდებლად აფასებს, მშობელი კი ხედავს, რაში სჭირდება შვილს დახმარება.", [("გვ. 102–104", 102)]),
  ("ვიცი, მინდა ვიცოდე, ვისწავლე", "პირველ ორ სვეტს მოსწავლე თემის დაწყებამდე ავსებს, მესამეს კი სწავლის დროს ან ბოლოს. ასე საკუთარ წინსვლას თვითონ ხედავს.", [("გვ. 74", 74), ("შაბლონი, გვ. 145", 145)])]),
 ("კრიტიკული რეფლექსია", "მოსწავლე ფიქრობს, როგორ სწავლობს, და არა მხოლოდ იმაზე, რა ისწავლა.", [
  ("რეფლექსიის ფორმა შემაჯამებლის წინ", "მოსწავლე ნამუშევარს თავად ამოწმებს და წერს: რას გაართვა თავი კარგად, რა ვერ გამოუვიდა და რა დრო სჭირდება გასამეორებლად. ქულა არ იწერება, რომ პასუხი გულწრფელი იყოს.", [("გვ. 27–28", 27)]),
  ("გასასვლელი ბილეთი", "გაკვეთილის ბოლოს მოსწავლე 5-10 წუთში პასუხობს ერთ ან რამდენიმე მოკლე კითხვას. პასუხებით შემდეგი გაკვეთილი დაგეგმეთ.", [("გვ. 47–48", 47), ("შაბლონი, გვ. 144", 144)]),
  ("სწრაფი ჩანაწერი", "3-5 წუთში მოსწავლე რამდენიმე წინადადებით წერს, რა იცოდა გაკვეთილის დასაწყისში და რა ისწავლა ბოლოს.", [("გვ. 55", 55)])]),
 ("განვითარებაზე ორიენტირებული უკუკავშირი", "შეფასება აჩვენებს შემდეგ ნაბიჯს როგორც მოსწავლეს, ისე მასწავლებელს.", [
  ("უკუკავშირის სამი ნაწილი", "უთხარით მოსწავლეს: რა გამოუვიდა კარგად, რა საჭიროებს გაუმჯობესებას და როგორ გააუმჯობესოს. „კარგი ნამუშევარია“ საკმარისი არ არის, დაასახელეთ, კონკრეტულად რა არის კარგი.", [("გვ. 45–46", 45)]),
  ("შუქნიშანი", "მწვანე ბარათი: გასაგებია. წითელი: გაუგებარია. ყვითელი: კითხვა მაქვს ან დახმარება მჭირდება. მასწავლებელი მაშინვე ხედავს, როგორ გააგრძელოს გაკვეთილი. სიღრმისეულ შეფასებას ეს ვერ ცვლის.", [("გვ. 66–67", 66)]),
  ("შედეგების მარტივი ცხრილი", "რუბრიკის უჯრებში ჩაწერეთ მოსწავლეთა რაოდენობა. გამოჩნდება, რომელი კრიტერიუმი უჭირს კლასს და რა უნდა დაიგეგმოს შემდეგ.", [("გვ. 105–107", 107)])])]
def cite(ps): return '<p class="pages">' + "".join(f'<a href="{BOOK["url"]}#page={n}" target="_blank" rel="noopener">{a}</a>' for a, n in ps) + "</p>"
# წიგნის თავები თემების მიხედვით. კონკრეტულ სკოლას კონკრეტული თავი ან ინსტრუმენტი არ ეწერება
CHAP = [("უკუკავშირი კრიტერიუმების მიხედვით", "როგორ მივცეთ კონკრეტული უკუკავშირი და როგორ შევადგინოთ რუბრიკა.", [("თავი 5, გვ. 45–46", 45), ("თავი 6.13, გვ. 98–104", 98)]),
 ("აზრის შეგროვება და ცვლილება", "როგორ ვკითხოთ მოსწავლეებს აზრი რეგულარულად და როგორ ვაქციოთ პასუხები შემდეგ ნაბიჯად.", [("თავი 6.1, გვ. 47–51", 47), ("თავი 7, გვ. 105–107", 105)]),
 ("სწრაფი უკუკავშირი და მშობლის ჩართვა", "როგორ გავიგოთ გაკვეთილზევე, ვის სჭირდება დახმარება, და როგორ ავუხსნათ მშობელს შეფასება რუბრიკით.", [("თავი 6.5, გვ. 66–68", 66), ("თავი 6.13, გვ. 102", 102)])]
WITH = [("student-feedback", "უკუკავშირი მოსწავლისგან მასწავლებელს"), ("summative", "თვითშეფასება იმავე კრიტერიუმებით, რომლითაც მასწავლებელი აფასებს"), ("critical-friend", "კოლეგის უკუკავშირი გაკვეთილზე")]
page("formative", "განმავითარებელი შეფასება", "თვითშეფასება, რეფლექსია და უკუკავშირი გაკვეთილზე: მოკლე ამონარიდები წიგნიდან, გვერდების მითითებით.",
 head("formative", "განმავითარებელი შეფასება", "ცხრა მარტივი ხერხი გაკვეთილისთვის, დალაგებული ჩვენი სკოლების სამ საჭიროებაზე. აირჩიეთ ერთი და სცადეთ ერთ კლასში.") +
 f'''<section class="tight"><div class="wrap"><div class="files"><div class="file"><a class="btn" href="/docs/formative.pdf" target="_blank" rel="noopener">ამოსაბეჭდი ვერსია</a></div></div>
{"".join(f'<div class="needblock">{e("h2", f"fm{i}.a", a)}{e("p", f"fm{i}.b", b, "intro")}<div class="trio">' + "".join(f'<div>{e("h3", f"fm{i}.{j}.a", x)}{e("p", f"fm{i}.{j}.b", y)}{cite(z)}</div>' for j, (x, y, z) in enumerate(c)) + "</div></div>" for i, (a, b, c) in enumerate(FORM))}</div></section>
<section class="lined" id="chapters"><div class="wrap needblock">{e("h2", "fmc.title", "საიდან დავიწყოთ კითხვა")}{e("p", "fmc.intro", "მთელი წიგნის წაკითხვა საჭირო არ არის. აირჩიეთ თემა, რომელიც თქვენი სკოლის საჭიროებას პასუხობს.", "intro")}<div class="trio">{"".join(f'<div>{e("h3", f"fmc{i}.a", a)}{e("p", f"fmc{i}.b", b)}{cite(z)}</div>' for i, (a, b, z) in enumerate(CHAP))}</div></div></section>
<section class="tint tight noprint"><div class="wrap split"><h2>რომელ ინსტრუმენტთან ერთად</h2><ul class="needs">{"".join(f'<li><a class="withico" href="/tools/{i}.html">{ico(i, T[i]["k"])}<b>{esc(T[i]["name"])}</b><span>{b}</span></a></li>' for i, b in WITH)}</ul></div></section>
<section class="tight"><div class="wrap split"><h2>წყარო</h2><div class="text"><p>{esc(BOOK["author"].split(". ")[0])} (2018). <a href="{BOOK["url"]}" target="_blank" rel="noopener">{esc(BOOK["title"])}</a>. თბილისი: მასწავლებელთა პროფესიული განვითარების ეროვნული ცენტრი. ISBN 978-9941-27-941-6.</p><p>ეს მოკლე შეჯამებაა და არა ციტატა. სრული აღწერა, მაგალითები და შაბლონები წიგნშია, მითითებულ გვერდებზე. წიგნი VII–XII კლასების მასწავლებელთა პროგრამის ფარგლებში შეიქმნა, ამიტომ სხვა კლასს ან საგანს მოარგეთ.</p></div></div></section>''', "library")

# ---------- თვითშეფასებიდან გეგმამდე (How good is our school?, 4th ed.; საკუთარი სიტყვებით) ----------
HG = 'https://education.gov.scot/nih/Documents/Frameworks_SelfEvaluation/FRWK2_NIHeditHGIOS%20/FRWK2_HGIOS4.pdf'
HG_A, HG_B = [["როგორ ვმუშაობთ?", "სკოლა თავის მუშაობას შიგნიდან უყურებს: რა გამოგვდის კარგად და რა არის გასაუმჯობესებელი. პასუხი ერთობლივია და მხოლოდ ადმინისტრაციას არ ეკუთვნის.", [["გვ. 9", 10]]], ["საიდან ვიცით?", "მოსაზრებას მტკიცებულება სჭირდება. ერთმანეთს ადარებენ სამ წყაროს: მონაცემებს, ადამიანების აზრს და პრაქტიკაზე პირდაპირ დაკვირვებას.", [["გვ. 11", 12]]], ["რას ვაკეთებთ ახლა?", "მიგნებიდან გამომდინარე სკოლა პრიორიტეტს ირჩევს და გეგმავს ცვლილებას. შემდეგ ამოწმებს, რა შეიცვალა მოსწავლისთვის.", [["გვ. 9–10", 10]]]], [["მუდმივი პროცესია", "თვითშეფასება მთელი წლის ჩვეულებრივი საქმეა და არა ერთჯერადი ღონისძიება ან ზედმეტი საბუთი. მტკიცებულება ყოველდღიური მუშაობიდან გროვდება.", [["გვ. 12", 13]]], ["ყველა მონაწილეობს", "ჩართულნი არიან მასწავლებლები, მოსწავლეები და მშობლები. სკოლას შეუძლია აჩვენოს, რა შეიცვალა მათი აზრის გათვალისწინებით.", [["გვ. 20–21", 21]]], ["რეფლექსიისთვის დრო გამოყოფილია", "სკოლა იცავს დროს პროფესიული საუბრისთვის, კოლეგებთან სწავლისა და თვითშეფასებისთვის, რომ გეგმაში ყველამ შეიტანოს წვლილი.", [["გვ. 24", 25]]]]
HG_Q = [["რამდენად ესმის თითოეულ თანამშრომელს თავისი როლი სკოლის გაუმჯობესებაში?", "გვ. 21", 22], ["რამდენად ვრთავთ მოსწავლეებსა და მშობლებს თვითშეფასებასა და დაგეგმვაში?", "გვ. 21", 22], ["როგორ ვახალისებთ მასწავლებელს, დაფიქრდეს საკუთარ პრაქტიკაზე და გაუზიაროს კოლეგას?", "გვ. 21", 22], ["საიდან ვიცით, რომ ცვლილებამ მოსწავლეს უკეთესი შედეგი მოუტანა?", "გვ. 21", 22], ["ცვლილების ტემპი ისეა დაგეგმილი, რომ სიახლის დამკვიდრებას დრო ჰყოფნის?", "გვ. 25", 26]]
HG_W = [["assess", "სად ვართ ახლა"], ["focus-group", "რას ფიქრობენ მასწავლებლები, მოსწავლეები და მშობლები"], ["data-summary", "რას გვეუბნება შეგროვებული მონაცემები"], ["critical-friend", "რას ვხედავთ პრაქტიკაზე დაკვირვებით"], ["intervention-plan", "რა შევცვალოთ, ვინ და როდის"]]
def hg(ps): return '<p class="pages">' + "".join(f'<a href="{HG}#page={n}" target="_blank" rel="noopener">{a}</a>' for a, n in ps) + "</p>"
import sys; sys.path.insert(0, S); sys.dont_write_bytecode = True
from diagrams import DIAGRAMS, svg
HG_T = {"docs": [("school-sheets", "ქართული ადაპტირებული ვერსია", "სკოლის_თვითშეფასების_ფურცლები.docx")]}
def hgw(i, b):
    href, name = ("/assess.html", "სკოლის თვითშეფასება") if i == "assess" else (f"/tools/{i}.html", T[i]["name"])
    return f'<li><a href="{href}"><b>{esc(name)}</b><span>{b}</span></a></li>'
page("school-strategy", 'თვითშეფასებიდან სკოლის განვითარების გეგმამდე', 'როგორ აქციოს სკოლამ თვითშეფასება და რეფლექსია სტრატეგიის ნაწილად: მოკლე შეჯამება გვერდების მითითებით.',
 head("school-strategy", 'თვითშეფასებიდან სკოლის განვითარების გეგმამდე', 'როგორ აქციოს სკოლამ თვითშეფასება და რეფლექსია სტრატეგიის ნაწილად: მოკლე შეჯამება გვერდების მითითებით.') +
 f'''<section class="tight"><div class="wrap needblock">{e("h2", "hg.a", 'სამი კითხვა სკოლისთვის')}<div class="trio">{"".join(f'<div>{e("h3", f"hga{i}.a", a)}{e("p", f"hga{i}.b", b)}{hg(c)}</div>' for i, (a, b, c) in enumerate(HG_A))}</div></div></section>
<section class="lined"><div class="wrap needblock">{e("h2", "hg.d", "თვითშეფასება დიაგრამებში")}{e("p", "hg.dn", "დიაგრამები სახელმძღვანელოს იდეებს ეყრდნობა, ნახატები კი ჩვენია და ჩვენს სკოლებს მორგებულია.", "intro")}<div class="dias">{"".join(f'<figure>{e("h3", f"hgd{i}.a", a)}{svg(f, a)}<figcaption>{e("p", f"hgd{i}.b", c)}{hg([(l, n)])}</figcaption></figure>' for i, (f, a, c, l, n) in enumerate(DIAGRAMS))}</div></div></section>
<section class="tint tight" id="sheets"><div class="wrap split"><div>{e("h2", "hg.s", "სამუშაო ფურცლები ქართულად")}</div><div class="text">{e("p", "hg.sn", "სახელმძღვანელოს შემოკლებული ქართული ადაპტაცია: ოთხი ფურცელი თვითშეფასებაზე, რეფლექსიაზე, უკუკავშირსა და სტრატეგიაზე, ბოლოს კი განვითარების გეგმის ცხრილი. ერთი შეხვედრისთვის ერთი ფურცელი საკმარისია.")}<div class="files">{files(HG_T)}</div></div></div></section>
<section><div class="wrap needblock">{e("h2", "hg.b", 'როდის ხდება თვითშეფასება სტრატეგიის ნაწილი')}<div class="trio">{"".join(f'<div>{e("h3", f"hgb{i}.a", a)}{e("p", f"hgb{i}.b", b)}{hg(c)}</div>' for i, (a, b, c) in enumerate(HG_B))}</div></div></section>
<section class="tint tight"><div class="wrap split"><div>{e("h2", "hg.q", 'კითხვები სამუშაო ჯგუფისთვის')}{e("p", "hg.qn", 'აირჩიეთ ორი კითხვა და განიხილეთ ერთ შეხვედრაზე.')}</div><div class="text"><ol>{"".join(f'<li>{e("span", f"hgq{i}", q)}{hg([(a, n)])}</li>' for i, (q, a, n) in enumerate(HG_Q))}</ol></div></div></section>
<section class="tight"><div class="wrap split"><div>{e("h2", "hg.w", 'რომელი ინსტრუმენტი დაგვეხმარება')}{e("p", "hg.wn", 'ეს თანმიმდევრობა ჩვენი დამატებაა.', "tag")}</div><ul class="needs">{"".join(hgw(i, b) for i, b in HG_W)}</ul></div></section>
<section class="lined tight"><div class="wrap split"><h2>წყარო</h2><div class="text"><p lang="en">Education Scotland (2015). <a href="{HG}" target="_blank" rel="noopener">How good is our school? 4th edition</a>. Livingston. ISBN 978-0-7053-1889-1. © Crown copyright, 2015. <a href="http://www.nationalarchives.gov.uk/doc/open-government-licence" target="_blank" rel="noopener">Open Government Licence</a>.</p><p>ეს მოკლე შეჯამებაა ჩვენი სიტყვებით და არა სრული თარგმანი. დოკუმენტი შოტლანდიის სკოლებისთვის შეიქმნა. საქართველოს ავტორიზაციის სტანდარტებს ის არ ცვლის, თვითშეფასების პროცესის მოსაწყობად კი გამოგადგებათ.</p></div></div></section>
<section class="lined tight"><div class="wrap toolpage"><article id="read-school-sheets" class="doc">{view("school-sheets")}</article></div></section>''', "library")

# ---------- სამოქმედო გეგმა (ოფიციალური გეგმის ექვსი აქტივობა) ----------
ACT = [('მომზადება', 'შესრულებულია', [('არსებული გამოცდილების შესწავლა', 'რა მეთოდებს იყენებს სკოლა უკვე, რა მუშაობს და რა უშლის ხელს.', 'სკოლის საჭიროებების სურათი და პირველი რეკომენდაციები.', ['focus-group', 'questionnaire', 'swot']), ('ინსტრუმენტების შემუშავება', 'კრიტერიუმები, ფორმები და რუბრიკები, რომლებიც სკოლებთან ერთად განვიხილეთ და გავაუმჯობესეთ.', 'მზა ინსტრუმენტები გამოყენების ინსტრუქციით.', ['student-feedback', 'summative', 'critical-friend'])]), ('განხორციელება', 'დეკემბრიდან', [('სამუშაო შეხვედრა სკოლებთან', 'ვეცნობით ინსტრუმენტებს და ვარჩევთ, რა ადგილი ექნება მათ სკოლის ხარისხის განვითარების სისტემაში.', 'არჩეული ინსტრუმენტი, პასუხისმგებელი და ვადა.', ['intervention-plan', 'teacher-tips']), ('მონაცემების გაცნობა და კონსულტაცია', 'თითოეულ სკოლასთან ცალკე ვარჩევთ, რა აჩვენა გამოცდამ და რა უნდა შეიცვალოს.', 'შევსებული შემაჯამებელი ფურცელი და ნაბიჯი განვითარების გეგმაში.', ['data-summary', 'intervention-plan'])]), ('მონიტორინგი და რეფლექსია', 'სასწავლო წლის ბოლოს', [('ანალიზი და ანგარიში', 'სამი სკოლის შემაჯამებელი ფურცლები ერთიანდება: მიღწევები, გამოწვევები, რეკომენდაციები.', 'ანალიტიკური ანგარიში და მისი განხილვა.', ['data-summary']), ('საუკეთესო პრაქტიკის გაზიარება', 'სკოლები ერთმანეთს აცნობენ, რამ იმუშავა, და მსჯელობენ, როგორ მოარგონ თავისთან.', 'კარგი გამოცდილების ბარათები და სკოლებს შორის შეხვედრა.', ['practice-card', 'council-of-europe'])])]
def act(i, j, n, x):
    a, d, o, ts = x
    return f'''<li><span class="num" aria-hidden="true">{n}</span><div>{e("h3", f"act{n}.a", a)}{e("p", f"act{n}.b", d)}<p class="gain"><b>რა გვრჩება</b> {e("span", f"act{n}.c", o)}</p></div><div><p class="tag">რა დაგვჭირდება</p><ul class="uses">{"".join(f'<li><a class="withico" href="/tools/{k}.html">{ico(k, T[k]["k"])}<b>{esc(T[k]["name"])}</b></a></li>' for k in ts)}</ul></div></li>'''
page("plan", "სამოქმედო გეგმა ნაბიჯებად", "მენტორინგის სამოქმედო გეგმის ექვსი აქტივობა და თითოეულისთვის საჭირო ინსტრუმენტები.",
 head("plan", "სამოქმედო გეგმა ნაბიჯებად", "რეგიონალური მენტორინგის გეგმა ექვს აქტივობას აერთიანებს. აქ ჩანს, რას ვაკეთებთ თითოეულზე, რომელი ინსტრუმენტი გვჭირდება და რა გვრჩება შედეგად.") +
 f'''<section class="tight"><div class="wrap">{"".join(f'<div class="actstage"><div class="acthead"><h2>{esc(s)}</h2><p class="tag">{esc(w)}</p></div><ol class="acts">' + "".join(act(i, j, i * 2 + j + 1, x) for j, x in enumerate(xs)) + "</ol></div>" for i, (s, w, xs) in enumerate(ACT))}</div></section>
<section class="tint tight"><div class="wrap split">{e("h2", "act.next", "რას ველით სკოლისგან ახლა")}<div><ol class="text">{"".join(e("li", f"act.do{i}", x) for i, x in enumerate(['გამოსცადეთ ერთი ინსტრუმენტი ერთ კლასში.', 'შეავსეთ შემაჯამებელი ფურცელი.', 'მოიტანეთ ფურცელი კონსულტაციაზე და ერთად ავირჩიოთ შემდეგი ნაბიჯი.']))}</ol><p class="footlinks"><a class="more" href="/tools/data-summary.html">სკოლის მონაცემების შემაჯამებელი ფურცელი</a><a class="more" href="/schools.html#planner">დაგეგმეთ აქტივობა</a></p></div></div></section>''', "schools")

# ---------- მენტორი ----------
BIO = ["ევროპის საბჭოს ექსპერტ-ფასილიტატორი და ტრენერი, მათ შორის პროგრამის „დემოკრატია იწყება სკოლაში“ ფარგლებში.", "ავტორიზაციის ექსპერტი საზოგადოებრივ მეცნიერებებში: სკოლების მხარდაჭერა ავტორიზაციის პროცესში.",
 "სკოლების მხარდაჭერის გამოცდილება ეროვნული სასწავლო გეგმისა და ხარისხის განვითარების მიმართულებით.", "საერთაშორისო გზამკვლევებისა და მეთოდური სახელმძღვანელოების თანაავტორი; სასწავლო სიმულაციებისა და პრაქტიკული მეთოდური რესურსების ავტორი და თანაავტორი.", "საერთაშორისო სამართლის მაგისტრი, აკაკი წერეთლის სახელმწიფო უნივერსიტეტი."]
AW = [("New Learning Award 2026", "გამარჯვებული, ბრიუსელი"), ("მასწავლებლის ეროვნული ჯილდო 2024", "ფინალისტი, ტოპ 10"), ("15+ წელი", "პროფესიული გამოცდილება")]
page("about", "ნანა მარღანია", "მენტორი მასწავლებელი, ავტორიზაციის ექსპერტი, ევროპის საბჭოს ექსპერტ-ფასილიტატორი და ტრენერი.",
 f'''<section class="band"><div class="wrap person"><img src="/img/mentor.webp" width="177" height="177" alt="ნანა მარღანია"><div>{e("h1", "about.title", "ნანა მარღანია")}{e("p", "about.intro", "მენტორი მასწავლებელი. განათლების ხარისხის ავტორიზაციის ექსპერტი საზოგადოებრივ მეცნიერებებში, ევროპის საბჭოს ექსპერტ-ფასილიტატორი, ტრენერი.", "lead")}</div></div></section>
<section class="tight"><div class="wrap"><dl class="awards">{"".join(f'<div>{e("dt", f"aw{i}.a", a)}{e("dd", f"aw{i}.b", b)}</div>' for i, (a, b) in enumerate(AW))}</dl></div>
<div class="wrap split gap"><h2>საქმიანობა</h2><div class="text">{e("p", "about.p1", "ნანა მარღანია მუშაობს სკოლების პროფესიული განვითარების, დემოკრატიული კულტურისა და მონაწილეობითი სწავლების მიმართულებით. რეგიონული მენტორინგის ფარგლებში მისი საქმიანობის ფოკუსია სკოლების თვითშეფასებისა და რეფლექსიის პრაქტიკის გაძლიერება, მტკიცებულებებზე დაფუძნებული ანალიზი და განვითარებაზე ორიენტირებული უკუკავშირი.")}
{e("p", "about.p2", "სსიპ ბაღდათის მუნიციპალიტეტის სოფელ ვარციხის საჯარო სკოლისა და სსიპ ქ. ქუთაისის ავთანდილ დეკანოიძის სახელობის №32 საჯარო სკოლის მენტორი მასწავლებელი საგნებში: „მე და საზოგადოება“, „ჩვენი საქართველო“ და „მოქალაქეობა“.")}</div></div>
<div class="wrap split gap"><h2>გამოცდილება და განათლება</h2><ul>{"".join(e("li", f"bio{i}", b) for i, b in enumerate(BIO))}</ul></div></section>
<section class="tint tight" id="contact"><div class="wrap">{e("h2", "contact.title", "მოგვწერეთ")}{e("p", "contact.intro", "დაგვიტოვეთ კითხვა, იდეა ან მასალა. გთხოვთ, მოსწავლეების სახელები და ფოტოები არ გამოგზავნოთ.", "intro")}
<div class="row"><a class="btn" data-mail href="mailto:{MAIL}?subject={quote("შეტყობინება საიტიდან")}">წერილის მიწერა</a><a class="more" data-mail href="https://mail.google.com/mail/?view=cm&amp;fs=1&amp;to={MAIL}&amp;su={quote("შეტყობინება საიტიდან")}" target="_blank" rel="noopener">Gmail-ით მიწერა</a></div>
<p class="addr"><b id="mailAddr">{MAIL}</b> <button type="button" class="quiet" id="mailCopy">მისამართის კოპირება</button> <span role="status" id="mailStatus"></span></p></div></section>''', "about")

english_js()

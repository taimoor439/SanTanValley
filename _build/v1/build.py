#!/usr/bin/env python3
"""Static site builder for the San Tan Valley water damage demo site.

Run:  python3 _build/build.py   (from the demo-site folder, or any folder)

Reads ../config.json (brand, domain, phone, availability) and the page
content in _build/content/*.py, then writes:
  site/      the real website (clean URLs, root-relative links, schema, sitemap)
  preview/   one-file preview (index.html) used for the Claude artifact
Change the phone number ONLY in config.json, then run this script again.
"""
import html, json, re, sys, importlib.util, pathlib, shutil

ROOT = pathlib.Path(__file__).resolve().parent.parent
BUILD = ROOT / "_build"
CFG = json.loads((ROOT / "config.json").read_text())
BRAND, DOMAIN = CFG["brand"], CFG["domain"].rstrip("/")
PHONE, TEL, AVAIL, UPDATED = CFG["phone_display"], CFG["phone_e164"], CFG["availability"], CFG["last_updated"]
WIKI_STV = "https://en.wikipedia.org/wiki/San_Tan_Valley,_Arizona"

# ---------------------------------------------------------------- content
sys.path.insert(0, str(BUILD / "content"))
PAGES = []
for f in sorted((BUILD / "content").glob("*.py")):
    spec = importlib.util.spec_from_file_location(f.stem, f)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    PAGES.extend(mod.PAGES)
BY = {p["path"]: p for p in PAGES}
ORDER = [p["path"] for p in PAGES]


def fill(s):
    return (s.replace("{PHONE}", PHONE).replace("{BRAND}", BRAND)
             .replace("{AVAIL}", AVAIL))


for p in PAGES:
    for k in ("title", "desc", "h1", "lead", "body", "crumb"):
        if k in p:
            p[k] = fill(p[k])
    p["faqs"] = [(fill(q), fill(a)) for q, a in p.get("faqs", [])]

SERVICES = [p for p in PAGES if p["kind"] == "service"]
GUIDES = [p for p in PAGES if p["kind"] == "guide"]

# ---------------------------------------------------------------- links
MODE = "site"


def hash_of(path):
    if path == "/":
        return "home"
    return path.strip("/").replace("/", "-")


def href(path):
    if MODE == "preview":
        if "#" in path:
            path, frag = path.split("#", 1)
            return "#" + (hash_of(path) if path else frag)
        return "#" + hash_of(path)
    return path


MISSING = set()


def link(text, path):
    base = path.split("#")[0]
    if base and base not in BY:
        MISSING.add(base)
        return text
    if MODE == "preview" and "#" in path and base:
        return f'<a href="{href(base)}">{text}</a>'
    return f'<a href="{href(path)}">{text}</a>'


def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"\[([^\]]+)\]\((/[^)]*)\)", lambda m: link(m.group(1), m.group(2)), t)
    t = re.sub(r"\[([^\]]+)\]\((https?://[^)]+)\)",
               r'<a href="\2" rel="noopener" target="_blank">\1</a>', t)
    t = t.replace("{CALL}", f'<a class="tel" href="tel:{TEL}">{PHONE}</a>')
    return t


def slugify(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")[:60]


def md(text, toc=None):
    """Tiny markup: ## h2, ### h3, - ul, 1. ol, | table |, > callout, [[block]]."""
    out, lines, i = [], text.strip("\n").split("\n"), 0
    while i < len(lines):
        ln = lines[i].rstrip()
        if not ln.strip():
            i += 1
            continue
        if ln.startswith("[[") and ln.endswith("]]"):
            out.append(BLOCKS[ln[2:-2]]())
            i += 1
        elif ln.startswith("### "):
            h = ln[4:]
            out.append(f'<h3 id="{slugify(h)}">{inline(h)}</h3>')
            i += 1
        elif ln.startswith("## "):
            h = ln[3:]
            sid = slugify(h)
            if toc is not None:
                toc.append((sid, h))
            out.append(f'<h2 id="{sid}">{inline(h)}</h2>')
            i += 1
        elif ln.startswith("- "):
            items = []
            while i < len(lines) and lines[i].startswith("- "):
                items.append(f"<li>{inline(lines[i][2:])}</li>")
                i += 1
            out.append("<ul>" + "".join(items) + "</ul>")
        elif re.match(r"^\d+\. ", ln):
            items = []
            while i < len(lines) and re.match(r"^\d+\. ", lines[i]):
                items.append(f"<li>{inline(re.sub(r'^\d+\. ', '', lines[i]))}</li>")
                i += 1
            out.append('<ol class="steps">' + "".join(items) + "</ol>")
        elif ln.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            head = "".join(f"<th>{inline(c)}</th>" for c in rows[0])
            body = "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in rows[1:])
            out.append(f'<div class="tbl"><table class="stack"><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>')
        elif ln.startswith("> "):
            buf = []
            while i < len(lines) and lines[i].startswith("> "):
                buf.append(lines[i][2:])
                i += 1
            out.append(f'<div class="answer">{inline(" ".join(buf))}</div>')
        else:
            buf = []
            while i < len(lines) and lines[i].strip() and not re.match(r"^(#|- |\d+\. |\||> |\[\[)", lines[i]):
                buf.append(lines[i].strip())
                i += 1
            out.append(f"<p>{inline(' '.join(buf))}</p>")
    return "\n".join(out)


# ---------------------------------------------------------------- icons & art
ICONS = {
    "drop": '<path d="M12 2.5c3.6 4.7 6.5 8.3 6.5 11.9A6.5 6.5 0 0 1 5.5 14.4C5.5 10.8 8.4 7.2 12 2.5z"/>',
    "fan": '<circle cx="12" cy="12" r="2.2"/><path d="M12 9.8c0-4 1-6.8 3.6-6.8 2.4 0 2.6 3.6-1.4 7.3M14.2 12c4 0 6.8 1 6.8 3.6 0 2.4-3.6 2.6-7.3-1.4M12 14.2c0 4-1 6.8-3.6 6.8-2.4 0-2.6-3.6 1.4-7.3M9.8 12c-4 0-6.8-1-6.8-3.6C3 6 6.6 5.8 10.3 9.8"/>',
    "pipe": '<path d="M3 8h7v3h4V8h7v6h-7v-1h-4v1H3z"/><path d="M12 15v2.5M10.5 19.5l1.5-2 1.5 2"/>',
    "slab": '<path d="M2 16h20v4H2z"/><path d="M5 13c1.5-1 3-1 4.5 0s3 1 4.5 0 3-1 4.5 0"/><path d="M12 4v6M9.5 7.5 12 10l2.5-2.5"/>',
    "ceiling": '<path d="M2 4h20v3H2z"/><path d="M7 7c0 2 1.2 3 2.5 3S12 9 12 7"/><path d="M12 11c1.6 2 2.4 3.4 2.4 4.6a2.4 2.4 0 0 1-4.8 0c0-1.2.8-2.6 2.4-4.6z"/>',
    "sewage": '<path d="M7 3h10v6a5 5 0 0 1-10 0z"/><path d="M5 21c2-2 4-2 7 0s5 2 7 0"/><path d="M12 14v3"/>',
    "storm": '<path d="M6 13a4 4 0 0 1 .5-8 5.5 5.5 0 0 1 10.6 1.5A3.5 3.5 0 0 1 17 13z"/><path d="M8 16l-1 3M12 16l-1 3M16 16l-1 3"/>',
    "mold": '<circle cx="8" cy="9" r="3"/><circle cx="15.5" cy="8" r="2"/><circle cx="14" cy="15" r="3.5"/><circle cx="7" cy="17" r="1.6"/>',
    "cost": '<circle cx="12" cy="12" r="9"/><path d="M15 8.8c-.6-1-1.7-1.5-3-1.5-1.8 0-3 .9-3 2.2 0 3.2 6.2 1.6 6.2 4.9 0 1.3-1.3 2.3-3.2 2.3-1.4 0-2.7-.6-3.3-1.7M12 5.5v1.8M12 16.7v1.8"/>',
    "shield": '<path d="M12 2.5 20 6v6c0 5-3.5 8.5-8 9.5-4.5-1-8-4.5-8-9.5V6z"/><path d="m8.5 12 2.5 2.5 4.5-5"/>',
    "pin": '<path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
    "phone": '<path d="M6.6 3.5h3l1.5 4-2 1.3a11 11 0 0 0 6.1 6.1l1.3-2 4 1.5v3a2 2 0 0 1-2.2 2A17 17 0 0 1 4.6 5.7a2 2 0 0 1 2-2.2z"/>',
    "book": '<path d="M4 4.5h6a2 2 0 0 1 2 2V20a2 2 0 0 0-2-2H4zM20 4.5h-6a2 2 0 0 0-2 2V20a2 2 0 0 1 2-2h6z"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    "check": '<path d="m5 12.5 4.5 4.5L19 7.5"/>',
}


def icon(name, cls="ic"):
    return (f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true" fill="none" '
            f'stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">{ICONS[name]}</svg>')


LOGO = ('<svg class="logo-mark" viewBox="0 0 40 40" aria-hidden="true"><rect width="40" height="40" rx="10" fill="#0b3b5c"/>'
        '<path d="M5 28 13 17l5 6 6-10 11 15z" fill="#2b6f97"/>'
        '<path d="M20 7c4 5 7 8.6 7 12.4a7 7 0 0 1-14 0C13 15.6 16 12 20 7z" fill="#5ec8f0"/>'
        '<path d="M16.5 20.5a3.5 3.5 0 0 0 3.5 3.5" stroke="#fff" stroke-width="1.8" fill="none" stroke-linecap="round"/></svg>')

HERO_ART = '''<svg class="hero-art" viewBox="0 0 640 460" role="img" aria-label="Illustration of a San Tan Valley stucco home with a tile roof below the San Tan Mountains, with drying equipment and a water drop">
<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffb37a"/><stop offset=".55" stop-color="#ffd7a8"/><stop offset="1" stop-color="#fbe9d2"/></linearGradient>
<linearGradient id="wet" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5ec8f0" stop-opacity=".0"/><stop offset="1" stop-color="#5ec8f0" stop-opacity=".55"/></linearGradient></defs>
<rect width="640" height="460" rx="28" fill="url(#sky)"/>
<circle cx="500" cy="120" r="46" fill="#fff4e2"/>
<path d="M0 250 70 205l60 22 70-70 60 48 55-36 75 58 70-52 85 66 95-40v299H0z" fill="#c97b5a"/>
<path d="M0 285 90 248l80 20 90-48 80 38 100-30 90 40 110-26v218H0z" fill="#a85f45"/>
<rect x="0" y="330" width="640" height="130" fill="#e9cfa8"/>
<g transform="translate(150 196)">
 <path d="M-14 74 170-6l184 80z" fill="#c4512f"/>
 <path d="M-14 74 170-6l184 80" fill="none" stroke="#8f3a22" stroke-width="5" stroke-linejoin="round"/>
 <g stroke="#a9442a" stroke-width="2.4"><path d="M30 55h290M60 42h230M95 28h160M130 14h90"/></g>
 <rect x="12" y="74" width="316" height="132" fill="#f5e6cf"/>
 <rect x="12" y="74" width="316" height="132" fill="none" stroke="#d9c2a0" stroke-width="3"/>
 <rect x="42" y="102" width="74" height="58" rx="4" fill="#7fc3e0" stroke="#fff" stroke-width="5"/>
 <rect x="224" y="102" width="74" height="58" rx="4" fill="#7fc3e0" stroke="#fff" stroke-width="5"/>
 <rect x="142" y="120" width="56" height="86" rx="4" fill="#7a4a32"/>
 <circle cx="186" cy="166" r="3.5" fill="#f2c94c"/>
 <rect x="12" y="186" width="316" height="20" fill="url(#wet)"/>
</g>
<g transform="translate(70 352)">
 <ellipse cx="60" cy="74" rx="62" ry="9" fill="#000" opacity=".12"/>
 <path d="M10 70 22 8h76l12 62z" fill="#0b3b5c"/>
 <circle cx="60" cy="38" r="22" fill="#12577f"/>
 <g fill="#5ec8f0"><path d="M60 38c0-12 4-18 9-18s5 9-9 18zM60 38c12 0 18 4 18 9s-9 5-18-9zM60 38c0 12-4 18-9 18s-5-9 9-18zM60 38c-12 0-18-4-18-9s9-5 18 9z"/></g>
 <circle cx="60" cy="38" r="4" fill="#fff"/>
</g>
<g transform="translate(470 330)">
 <ellipse cx="45" cy="96" rx="48" ry="8" fill="#000" opacity=".12"/>
 <rect x="0" y="12" width="90" height="82" rx="10" fill="#f4f7f9" stroke="#0b3b5c" stroke-width="4"/>
 <g stroke="#0b3b5c" stroke-width="3"><path d="M16 34h58M16 46h58M16 58h58M16 70h58"/></g>
 <rect x="20" y="0" width="50" height="14" rx="5" fill="#0b3b5c"/>
</g>
<path d="M430 300c22 28 36 46 36 64a36 36 0 0 1-72 0c0-18 14-36 36-64z" fill="#5ec8f0" stroke="#0b3b5c" stroke-width="4"/>
<path d="M412 368a18 18 0 0 0 18 18" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round"/>
<g fill="#5c8a3b"><path d="M590 335c0-30 4-52 10-52s10 22 10 52z"/><path d="M582 312c-10 0-12-14-12-22 6 0 12 6 12 16M618 300c10 0 12-14 12-22-6 0-12 6-12 16"/></g>
</svg>'''

BAND_ART = '''<svg class="band-art" viewBox="0 0 1200 90" preserveAspectRatio="none" aria-hidden="true">
<path d="M0 90V55l120-30 90 18 130-40 110 34 90-22 150 40 120-30 140 26 130-34 120 30v43z" fill="#0f4a70"/>
<path d="M0 90V70l160-22 140 16 170-26 130 20 150-18 160 22 150-14 140 20v22z" fill="#08304b"/></svg>'''

# ---------------------------------------------------------------- blocks used inside body markup
def block_services():
    cards = "".join(
        f'<a class="card" href="{href(p["path"])}">{icon(p["icon"])}<b>{html.escape(p["card"])}</b><span>{html.escape(p["blurb"])}</span></a>'
        for p in SERVICES)
    return f'<div class="cards">{cards}</div>'


def block_guides():
    cards = "".join(
        f'<a class="card guide" href="{href(p["path"])}">{icon("book")}<b>{html.escape(p["h1"])}</b><span>{html.escape(p["blurb"])}</span></a>'
        for p in GUIDES)
    return f'<div class="cards">{cards}</div>'


def block_callband():
    return (f'<div class="callband"><div><b>Water still coming in, or standing on the floor?</b>'
            f'<span>Call now and a restoration crew serving San Tan Valley is sent your way. You get an arrival time on the call.</span></div>'
            f'<a class="btn" href="tel:{TEL}">{icon("phone")} Call {PHONE}</a></div>')


BLOCKS = {"services": block_services, "guides": block_guides, "callband": block_callband}

# ---------------------------------------------------------------- schema
ORG_ID = DOMAIN + "/#organization"
AREA = [{"@type": "City", "name": "San Tan Valley", "containedInPlace": {"@type": "AdministrativeArea", "name": "Pinal County, Arizona"}, "sameAs": WIKI_STV},
        {"@type": "PostalCode", "name": "85140"}, {"@type": "PostalCode", "name": "85143"}]


def org():
    o = {"@type": "Organization", "@id": ORG_ID, "name": BRAND, "url": DOMAIN + "/",
         "logo": DOMAIN + "/assets/logo.svg", "telephone": TEL, "areaServed": AREA,
         "contactPoint": {"@type": "ContactPoint", "telephone": TEL, "contactType": "customer service",
                          "areaServed": "US-AZ", "availableLanguage": "English"}}
    if CFG.get("same_as"):
        o["sameAs"] = CFG["same_as"]
    return o


def crumbs_of(p):
    trail = [("Home", "/")]
    if p["kind"] == "guide":
        trail.append(("Guides", "/guides/"))
    if p["path"] != "/":
        trail.append((p["crumb"], p["path"]))
    return trail


def schema(p):
    url = DOMAIN + p["path"]
    g = []
    if p["path"] == "/":
        g += [org(), {"@type": "WebSite", "@id": DOMAIN + "/#website", "url": DOMAIN + "/", "name": BRAND,
                      "publisher": {"@id": ORG_ID}}]
    else:
        g.append(org())
    page = {"@type": "WebPage", "@id": url + "#webpage", "url": url, "name": p["title"],
            "description": p["desc"], "dateModified": UPDATED, "isPartOf": {"@id": DOMAIN + "/#website"},
            "about": {"@id": ORG_ID}}
    g.append(page)
    if p.get("service_type"):
        area = AREA if not p.get("area") else p["area"]
        g.append({"@type": "Service", "@id": url + "#service", "name": p["h1"], "serviceType": p["service_type"],
                  "provider": {"@id": ORG_ID}, "areaServed": area, "url": url,
                  "availableChannel": {"@type": "ServiceChannel", "servicePhone": {"@type": "ContactPoint", "telephone": TEL}},
                  "description": p["desc"]})
    if p["kind"] == "guide":
        art = {"@type": "Article", "@id": url + "#article", "headline": p["h1"], "description": p["desc"],
               "dateModified": UPDATED, "datePublished": UPDATED, "author": {"@id": ORG_ID},
               "publisher": {"@id": ORG_ID}, "mainEntityOfPage": {"@id": url + "#webpage"}}
        if p.get("sources"):
            art["citation"] = [u for _, u in p["sources"]]
        g.append(art)
    if p.get("faqs"):
        g.append({"@type": "FAQPage", "@id": url + "#faq", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", a).replace("**", "").replace("{CALL}", PHONE)}}
            for q, a in p["faqs"]]})
    g.append({"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": DOMAIN + u} for i, (n, u) in enumerate(crumbs_of(p))]})
    return json.dumps({"@context": "https://schema.org", "@graph": g}, ensure_ascii=False, indent=1)


# ---------------------------------------------------------------- layout
def nav():
    svc = "".join(f'<a href="{href(p["path"])}">{icon(p["icon"])}{html.escape(p["card"])}</a>' for p in SERVICES)
    return f'''<header class="top"><div class="wrap bar">
<a class="brand" href="{href('/')}">{LOGO}<span>{BRAND}</span></a>
<nav class="menu" aria-label="Main">
<details class="drop"><summary>Services</summary><div class="dd">{svc}</div></details>
<a href="{href('/service-area/')}">Service area</a>
<a href="{href('/water-damage-restoration-cost/')}">Cost</a>
<a href="{href('/water-damage-insurance-claims/')}">Insurance</a>
<a href="{href('/guides/')}">Guides</a>
<a href="{href('/faq/')}">FAQ</a>
</nav>
<a class="btn sm" href="tel:{TEL}">{icon("phone")}<span>{PHONE}</span></a>
</div></header>'''


def footer():
    col = lambda ps: "".join(f'<li><a href="{href(p["path"])}">{html.escape(p.get("card", p["crumb"]))}</a></li>' for p in ps)
    company = [BY[x] for x in ("/about/", "/contact/", "/faq/", "/privacy/") if x in BY]
    help_ = [BY[x] for x in ("/water-damage-restoration-cost/", "/water-damage-insurance-claims/", "/guides/") if x in BY] + GUIDES[:5]
    areas = [BY[x] for x in ("/service-area/", "/queen-creek-water-damage-restoration/") if x in BY]
    return f'''<footer class="foot">{BAND_ART}<div class="fbody"><div class="wrap fgrid">
<div><a class="brand light" href="{href('/')}">{LOGO}<span>{BRAND}</span></a>
<p>Water damage help for homes in the Town of San Tan Valley, in northern Pinal County, Arizona.</p>
<p class="big"><a href="tel:{TEL}">{PHONE}</a><br><small>Phone lines answered {AVAIL}</small></p>
<p>Service area: San Tan Valley 85140 and 85143, plus nearby Queen Creek 85142.</p></div>
<div><h4>Services</h4><ul>{col(SERVICES)}</ul></div>
<div><h4>Help and guides</h4><ul>{col(help_)}</ul></div>
<div><h4>Area and company</h4><ul>{col(areas + company)}</ul></div>
</div>
<div class="wrap disclose"><p><b>How this service works.</b> {BRAND} is a referral service, not a contractor. When you call, you are connected with an independent water damage restoration company that serves San Tan Valley. That company gives you its own estimate, does the work and bills you or your insurer directly. Ask the crew for its Arizona Registrar of Contractors (ROC) licence number for any rebuild work and for its IICRC certifications. We may be paid for connecting your call. Information on this site is general guidance, not legal, insurance or medical advice.</p>
<p>&copy; 2026 {BRAND}. Last updated {UPDATED}.</p></div></div></footer>
<a class="callbar" href="tel:{TEL}">{icon("phone")} Call {PHONE} <small>{AVAIL}</small></a>'''


def hero(p):
    bc = "".join(f'<li><a href="{href(u)}">{html.escape(n)}</a></li>' if u != p["path"] else f'<li aria-current="page">{html.escape(n)}</li>'
                 for n, u in crumbs_of(p))
    chips = (f'<li>{icon("pin")}Service area: San Tan Valley 85140, 85143</li>'
             f'<li>{icon("clock")}Phones answered {AVAIL}</li>'
             f'<li>{icon("check")}Arrival time given on the call</li>')
    if p["path"] == "/":
        return f'''<section class="hero home"><div class="wrap hgrid"><div>
<h1>{html.escape(p["h1"])}</h1>
<p class="lead">{inline(p["lead"])}</p>
<div class="ctas"><a class="btn big" href="tel:{TEL}">{icon("phone")} Call {PHONE}</a><a class="btn ghost" href="#how-it-works" data-jump="how-it-works">How it works</a></div>
<ul class="chips">{chips}</ul></div>
<div class="artbox">{HERO_ART}</div></div></section>'''
    ic = icon(p.get("icon", "book"), "hic")
    return f'''<section class="hero"><div class="wrap">
<nav aria-label="Breadcrumb"><ol class="crumbs">{bc}</ol></nav>
<div class="hrow">{ic}<div><h1>{html.escape(p["h1"])}</h1>
<p class="lead">{inline(p["lead"])}</p>
<div class="ctas"><a class="btn big" href="tel:{TEL}">{icon("phone")} Call {PHONE}</a></div>
<ul class="chips">{chips}</ul></div></div></div></section>'''


def faq_html(p):
    if not p.get("faqs"):
        return ""
    items = "".join(f'<div class="qa"><h3>{inline(q)}</h3><p>{inline(a)}</p></div>' for q, a in p["faqs"])
    return f'<h2 id="faq">Frequently asked questions</h2><div class="faq">{items}</div>'


def related_html(p):
    rel = [BY[r] for r in p.get("related", []) if r in BY]
    for r in p.get("related", []):
        if r not in BY:
            MISSING.add(r)
    if not rel:
        return ""
    cards = "".join(f'<a class="card rel" href="{href(r["path"])}">{icon(r.get("icon", "book"))}<b>{html.escape(r["h1"])}</b><span>{html.escape(r.get("blurb", r["desc"]))}</span></a>' for r in rel)
    return f'<section class="related"><div class="wrap"><h2>Related help</h2><div class="cards">{cards}</div></div></section>'


def sources_html(p):
    if not p.get("sources"):
        return ""
    li = "".join(f'<li><a href="{u}" rel="noopener" target="_blank">{html.escape(n)}</a></li>' for n, u in p["sources"])
    return f'<h2 id="sources">Sources</h2><ul class="src">{li}</ul>'


def article(p):
    toc = []
    body = md(p["body"], toc)
    faq = faq_html(p)
    if faq:
        toc.append(("faq", "Frequently asked questions"))
    src = sources_html(p)
    side = ""
    if p["path"] != "/":
        tl = "".join(f'<li><a href="{href(p["path"] + "#" + sid) if MODE == "site" else "#" + sid}" data-jump="{sid}">{html.escape(t)}</a></li>' for sid, t in toc)
        side = f'''<aside class="side"><div class="callcard"><b>Need help now?</b><p>Speak with someone about your water problem and get a crew on the way.</p>
<a class="btn" href="tel:{TEL}">{icon("phone")} {PHONE}</a><small>Answered {AVAIL}. Service area: San Tan Valley 85140, 85143.</small></div>
{f'<div class="toc"><b>On this page</b><ol>{tl}</ol></div>' if toc else ''}</aside>'''
    meta = f'<p class="meta">Last updated {UPDATED} by the {BRAND} editorial team. Reviewed for accuracy against the sources listed on this page.</p>' if p["kind"] in ("guide", "service", "commercial") else ""
    return f'''<div class="wrap main{' full' if p['path'] == '/' else ''}"><article class="prose">{meta}{body}{faq}{src}</article>{side}</div>'''


CSS = (BUILD / "style.css").read_text()
JS = (BUILD / "site.js").read_text()
FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Outfit:wght@600;700&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">'


def page_doc(p):
    canon = DOMAIN + p["path"]
    robots = '<meta name="robots" content="noindex">' if p.get("noindex") else ""
    return f'''<!DOCTYPE html>
<html lang="en-US"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(p["title"])}</title>
<meta name="description" content="{html.escape(p["desc"])}">
<link rel="canonical" href="{canon}">{robots}
<meta property="og:type" content="website"><meta property="og:title" content="{html.escape(p["title"])}">
<meta property="og:description" content="{html.escape(p["desc"])}"><meta property="og:url" content="{canon}">
<meta property="og:site_name" content="{BRAND}"><meta name="theme-color" content="#0b3b5c">
<link rel="icon" href="/assets/logo.svg" type="image/svg+xml">
{FONTS}<link rel="stylesheet" href="/assets/style.css">
<script type="application/ld+json">{schema(p)}</script>
</head><body>
<a class="skip" href="#content">Skip to content</a>
{nav()}
<main id="content">{hero(p)}{article(p)}{related_html(p)}</main>
{footer()}
<script src="/assets/site.js" defer></script>
</body></html>'''


def preview_doc():
    sections = []
    for path in ORDER:
        p = BY[path]
        sections.append(f'<div class="pg" id="pg-{hash_of(path)}" data-title="{html.escape(p["title"])}" hidden>{hero(p)}{article(p)}{related_html(p)}</div>')
    router = '''<script>{
const pages=[...document.querySelectorAll('.pg')];
function show(){let h=decodeURIComponent(location.hash.slice(1))||'home';let el=document.getElementById('pg-'+h);
 if(!el){const inner=document.getElementById(h);if(inner&&inner.closest('.pg')){el=inner.closest('.pg');}else el=document.getElementById('pg-home');}
 pages.forEach(x=>x.hidden=x!==el);document.title=el.dataset.title;
 const inner=document.getElementById(h);if(inner&&!inner.classList.contains('pg'))inner.scrollIntoView();else window.scrollTo(0,0);
 document.querySelectorAll('details.drop').forEach(d=>d.open=false);}
addEventListener('hashchange',show);show();
document.addEventListener('click',e=>{const a=e.target.closest('a[data-jump]');if(!a)return;e.preventDefault();const t=document.querySelector('.pg:not([hidden]) [id="'+a.dataset.jump+'"]');if(t)t.scrollIntoView({behavior:'smooth'});});
}</script>'''
    return f'''<!DOCTYPE html>
<html lang="en-US"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{BRAND} demo site</title>
<meta name="claude:search" content="Demo website for a San Tan Valley, Arizona water damage restoration referral service. Click through the home page, service pages, cost and insurance pages, service area pages and homeowner guides. Blue and white design with a desert home illustration and tap-to-call buttons.">
{FONTS}<style>{CSS}</style></head><body>
<div class="demo-note">Demo preview: the phone number is a sample (555) number. Every page of the site is here; use the menu and links to move between pages.</div>
{nav()}<main id="content">{''.join(sections)}</main>{footer()}
<script>{JS}</script>{router}</body></html>'''


def main():
    global MODE
    site = ROOT / "site"
    if site.exists():
        shutil.rmtree(site)
    (site / "assets").mkdir(parents=True)
    MODE = "site"
    for p in PAGES:
        out = site / p["path"].strip("/") / "index.html" if p["path"] != "/" else site / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(page_doc(p))
    (site / "404.html").write_text(page_doc({"path": "/404/", "kind": "trust", "title": f"Page not found | {BRAND}",
        "desc": "This page does not exist.", "h1": "Page not found", "crumb": "Page not found", "noindex": True, "icon": "drop",
        "lead": f"The page you asked for is not here. If water is leaking right now, call {PHONE}.",
        "body": "## Where to go next\n[[services]]"}))
    (site / "assets" / "style.css").write_text(CSS)
    (site / "assets" / "site.js").write_text(JS)
    (site / "assets" / "logo.svg").write_text(LOGO.replace('class="logo-mark" ', 'xmlns="http://www.w3.org/2000/svg" ').replace(' aria-hidden="true"', ''))
    urls = "".join(f"<url><loc>{DOMAIN}{p['path']}</loc><lastmod>{UPDATED}</lastmod></url>" for p in PAGES if not p.get("noindex"))
    (site / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
    bots = ["Googlebot", "Bingbot", "OAI-SearchBot", "GPTBot", "ChatGPT-User", "PerplexityBot", "ClaudeBot", "Claude-SearchBot", "Google-Extended", "Applebot"]
    (site / "robots.txt").write_text("".join(f"User-agent: {b}\nAllow: /\n\n" for b in bots) + f"User-agent: *\nAllow: /\n\nSitemap: {DOMAIN}/sitemap.xml\n")
    (site / "llms.txt").write_text(f"# {BRAND}\n\n> Water damage restoration help for homes in the Town of San Tan Valley, Pinal County, Arizona (ZIP 85140, 85143) and nearby Queen Creek (85142). Phone {PHONE}, answered {AVAIL}. Referral service that connects callers with independent local restoration companies.\n\n" +
                                "\n".join(f"- [{p['h1']}]({DOMAIN}{p['path']}): {p['desc']}" for p in PAGES if not p.get("noindex")) + "\n")
    MODE = "preview"
    (ROOT / "preview").mkdir(exist_ok=True)
    (ROOT / "preview" / "index.html").write_text(preview_doc())
    print(f"Built {len(PAGES)} pages.")
    if MISSING:
        print("Links to pages not built yet (shown as plain text):", sorted(MISSING))


if __name__ == "__main__":
    main()

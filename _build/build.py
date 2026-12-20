#!/usr/bin/env python3
"""Static site builder for San Tan Water Restoration (version 2).

Run from anywhere:  python3 _build/build.py
Reads config.json (brand, domain, phone, availability, form email, reviews) and
_build/content/*.py (all page copy), then writes:
  site/      the real website: upload its contents to public_html on Hostinger or any host
  preview/   one-page preview (index.html + img/) used for the Claude artifact
Change the phone number only in config.json, then run this script again.
"""
import html, json, re, sys, importlib.util, pathlib, shutil

ROOT = pathlib.Path(__file__).resolve().parent.parent
BUILD = ROOT / "_build"
sys.path.insert(0, str(BUILD / "content"))
sys.path.insert(0, str(BUILD))
from art import ART  # noqa: E402
import sections as S  # noqa: E402

CFG = json.loads((ROOT / "config.json").read_text())
BRAND, DOMAIN = CFG["brand"], CFG["domain"].rstrip("/")
PHONE, TEL, AVAIL, UPDATED = CFG["phone_display"], CFG["phone_e164"], CFG["availability"], CFG["last_updated"]
WIKI_STV = "https://en.wikipedia.org/wiki/San_Tan_Valley,_Arizona"

# ------------------------------------------------------------------ content
PAGES, EXTRA = [], {}
for f in sorted((BUILD / "content").glob("*.py")):
    spec = importlib.util.spec_from_file_location(f.stem, f)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    PAGES.extend(getattr(mod, "PAGES", []))
    EXTRA.update(getattr(mod, "EXTRA", {}))
BY = {p["path"]: p for p in PAGES}
ORDER = [p["path"] for p in PAGES]


def fill(s):
    return s.replace("{PHONE}", PHONE).replace("{BRAND}", BRAND).replace("{AVAIL}", AVAIL) if isinstance(s, str) else s


for p in PAGES:
    p.update(EXTRA.get(p["path"], {}))
    for k in ("title", "desc", "h1", "lead", "body", "crumb", "definition", "local", "pitch"):
        if k in p and p[k]:
            p[k] = fill(p[k])
    p["faqs"] = [(fill(q), fill(a)) for q, a in p.get("faqs", [])]

GUIDE_META = {  # image and target keyword for guides (from the topical map)
    "/guides/water-damage-restoration-process/": ("plumber-pipe", "water damage restoration process"),
    "/guides/water-damage-categories-and-classes/": ("floor-splash", "water damage categories"),
    "/guides/how-long-does-water-damage-take-to-dry/": ("svg:drying", "how long does water damage take to dry"),
    "/guides/how-long-before-water-damage-causes-mold/": ("mold-wall", "how long before water damage causes mold"),
    "/guides/what-to-do-when-a-pipe-bursts/": ("plumber-hands", "what to do when a pipe bursts"),
    "/guides/slab-leak-signs/": ("svg:slab", "slab leak signs"),
    "/guides/hard-water-pinhole-leaks-san-tan-valley/": ("plumber-pipe", "san tan valley water hardness"),
    "/guides/high-water-bill-hidden-leak-san-tan-valley/": ("plumber-hands", "san tan valley water bill high"),
    "/guides/protect-pipes-from-freezing-pinal-county/": ("desert-rain", "how to protect pipes from freezing arizona"),
    "/guides/is-san-tan-valley-a-flood-zone/": ("desert-storm", "is san tan valley a flood zone"),
    "/guides/where-is-the-water-shut-off-valve-arizona-homes/": ("az-home", "where is the water shut off valve"),
}
for path, (img, kw) in GUIDE_META.items():
    if path in BY:
        BY[path].setdefault("img", img)
        BY[path].setdefault("kw", kw)
BY["/"]["kw"] = "water damage restoration san tan valley az"
BY["/"]["img"] = "aerial-neighborhood"

SERVICES = [p for p in PAGES if p["kind"] == "service"]
GUIDES = [p for p in PAGES if p["kind"] == "guide"]

ALT = {
    "az-home": "Stucco home with a tile roof, palm trees and desert landscaping in Arizona",
    "aerial-neighborhood": "Aerial view of a master-planned neighborhood in the Phoenix area with mountains on the horizon",
    "plumber-pipe": "Technician working on the pipes under a sink",
    "plumber-hands": "Technician tightening a drain fitting under a sink",
    "floor-splash": "Water dripping onto a wet wooden floor",
    "desert-rain": "Rain puddles on a desert trail with saguaro cactus after a storm",
    "desert-storm": "Monsoon storm with rain falling over the Arizona desert",
    "ceiling-damage": "Water-damaged ceiling with the drywall torn away",
    "mold-wall": "Black mold growing on a white painted wall",
}

# image sizes for width/height attributes
try:
    from PIL import Image
    DIMS = {f.stem: Image.open(f).size for f in (BUILD / "img").glob("*.webp")}
except Exception:  # pragma: no cover
    DIMS = {}

# ------------------------------------------------------------------ links and ids
MODE = "site"
CUR = "/"


def hash_of(path):
    return "home" if path == "/" else path.strip("/").replace("/", "-")


def hid(sid, page=None):
    """Element id: plain on the real site, page-prefixed in the one-file preview."""
    return sid if MODE == "site" else f"{hash_of(page or CUR)}--{sid}"


def href(path):
    base, _, frag = path.partition("#")
    if MODE == "site":
        return path
    if not base:
        return "#" + hid(frag)
    return "#" + (hid(frag, base) if frag else hash_of(base))


def asset(name):
    return ("/assets/img/" if MODE == "site" else "img/") + name


MISSING = set()


def link(text, path):
    base = path.split("#")[0]
    if base and base not in BY:
        MISSING.add(base)
        return text
    return f'<a href="{href(path)}">{text}</a>'


def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"\[([^\]]+)\]\((/[^)]*)\)", lambda m: link(m.group(1), m.group(2)), t)
    t = re.sub(r"\[([^\]]+)\]\((https?://[^)]+)\)", r'<a href="\2" rel="noopener" target="_blank">\1</a>', t)
    t = t.replace("{CALL}", f'<a class="tel" href="tel:{TEL}">{PHONE}</a>')
    return t


def plain(t):
    t = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", t).replace("**", "")
    return t.replace("{CALL}", PHONE)


def slugify(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")[:60]


def md(text, toc=None):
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
            out.append(f'<h3 id="{hid(slugify(h))}">{inline(h)}</h3>')
            i += 1
        elif ln.startswith("## "):
            h = ln[3:]
            sid = slugify(h)
            if toc is not None:
                toc.append((sid, h))
            out.append(f'<h2 id="{hid(sid)}">{inline(h)}</h2>')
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


def sections(body):
    """Split body markup into [(heading or None, text)]."""
    parts, cur, buf = [], None, []
    for ln in body.strip("\n").split("\n"):
        if ln.startswith("## "):
            if buf or cur:
                parts.append((cur, "\n".join(buf)))
            cur, buf = ln[3:], []
        else:
            buf.append(ln)
    parts.append((cur, "\n".join(buf)))
    return [(h, t) for h, t in parts if h or t.strip()]


def steps_of(text):
    """Ordered-list items as (title, text)."""
    out = []
    for ln in text.split("\n"):
        m = re.match(r"^\d+\. (.*)", ln)
        if not m:
            continue
        s = m.group(1)
        b = re.match(r"\*\*(.+?)\*\*\s*(.*)", s)
        if b:
            out.append((b.group(1).rstrip("."), b.group(2)))
        elif ": " in s[:70]:
            a, c = s.split(": ", 1)
            out.append((a, c[0].upper() + c[1:]))
        else:
            first = re.split(r"(?<=[.,])\s", s, maxsplit=1)
            out.append((first[0].rstrip(".,"), first[1] if len(first) > 1 else ""))
    return out


def bullets_of(text):
    out = []
    for ln in text.split("\n"):
        if ln.startswith("- "):
            s = ln[2:]
            b = re.match(r"\*\*(.+?)\*\*\s*(.*)", s)
            out.append((b.group(1).rstrip("."), b.group(2)) if b else (None, s))
    return out


def non_list(text):
    return "\n".join(l for l in text.split("\n") if not re.match(r"^(\d+\. |- )", l)).strip()


# ------------------------------------------------------------------ icons and pictures
ICONS = {
    "drop": '<path d="M12 2.5c3.6 4.7 6.5 8.3 6.5 11.9A6.5 6.5 0 0 1 5.5 14.4C5.5 10.8 8.4 7.2 12 2.5z"/>',
    "fan": '<circle cx="12" cy="12" r="2"/><ellipse cx="12" cy="6.5" rx="2.6" ry="4"/><ellipse cx="17.5" cy="12" rx="4" ry="2.6"/><ellipse cx="12" cy="17.5" rx="2.6" ry="4"/><ellipse cx="6.5" cy="12" rx="4" ry="2.6"/>',
    "pipe": '<path d="M3 8h7v3h4V8h7v6h-7v-1h-4v1H3z"/><path d="M12 15v2.5M10.5 19.5l1.5-2 1.5 2"/>',
    "slab": '<path d="M2 16h20v4H2z"/><path d="M5 13c1.5-1 3-1 4.5 0s3 1 4.5 0 3-1 4.5 0"/><path d="M12 4v6M9.5 7.5 12 10l2.5-2.5"/>',
    "ceiling": '<path d="M2 4h20v3H2z"/><path d="M7 7c0 2 1.2 3 2.5 3S12 9 12 7"/><path d="M12 11c1.6 2 2.4 3.4 2.4 4.6a2.4 2.4 0 0 1-4.8 0c0-1.2.8-2.6 2.4-4.6z"/>',
    "sewage": '<path d="M7 3h10v6a5 5 0 0 1-10 0z"/><path d="M5 21c2-2 4-2 7 0s5 2 7 0"/><path d="M12 14v3"/>',
    "storm": '<path d="M7 14h10a4 4 0 0 0 0-8 6 6 0 0 0-11 2 3 3 0 0 0 1 6z"/><path d="M8 17l-1 3M12 17l-1 3M16 17l-1 3"/>',
    "mold": '<circle cx="8" cy="9" r="3"/><circle cx="15.5" cy="8" r="2"/><circle cx="14" cy="15" r="3.5"/><circle cx="7" cy="17" r="1.6"/>',
    "cost": '<circle cx="12" cy="12" r="9"/><path d="M15 8.8c-.6-1-1.7-1.5-3-1.5-1.8 0-3 .9-3 2.2 0 3.2 6.2 1.6 6.2 4.9 0 1.3-1.3 2.3-3.2 2.3-1.4 0-2.7-.6-3.3-1.7M12 5.5v1.8M12 16.7v1.8"/>',
    "shield": '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="m8.5 12 2.5 2.5 4.5-5"/>',
    "pin": '<path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
    "phone": '<path d="M6.6 3.5h3l1.5 4-2 1.3a11 11 0 0 0 6.1 6.1l1.3-2 4 1.5v3a2 2 0 0 1-2.2 2A17 17 0 0 1 4.6 5.7a2 2 0 0 1 2-2.2z"/>',
    "book": '<path d="M4 4.5h6a2 2 0 0 1 2 2V20a2 2 0 0 0-2-2H4zM20 4.5h-6a2 2 0 0 0-2 2V20a2 2 0 0 1 2-2h6z"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    "check": '<path d="m5 12.5 4.5 4.5L19 7.5"/>',
    "doc": '<path d="M6 2.5h8l4 4V21H6z"/><path d="M14 2.5v4h4M9 12h6M9 16h6"/>',
    "meter": '<rect x="6" y="3" width="12" height="18" rx="3"/><path d="M9 7h6v4H9zM10 15h.01M14 15h.01"/>',
    "badge": '<circle cx="12" cy="9" r="6"/><path d="m8.5 14-1.5 7 5-3 5 3-1.5-7"/>',
    "home": '<path d="M3 11 12 4l9 7"/><path d="M5 10v10h14V10"/><path d="M10 20v-5h4v5"/>',
    "sun": '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M2 12h2M20 12h2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>',
    "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "star": '<path d="m12 3 2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9z"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
    "layers": '<path d="m12 3 9 5-9 5-9-5z"/><path d="m3 13 9 5 9-5"/>',
}


def icon(name, cls="ic"):
    return (f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" '
            f'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{ICONS[name]}</svg>')


def pic(name, eager=False, sizes="(max-width: 860px) 100vw, 50vw", alt=None):
    if not name:
        return ""
    if name.startswith("svg:"):
        return ART[name[4:]]
    w, h = DIMS.get(name, (1400, 1000))
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    return (f'<img src="{asset(name + ".webp")}" srcset="{asset(name + "-sm.webp")} 720w, {asset(name + ".webp")} {w}w" '
            f'sizes="{sizes}" width="{w}" height="{h}" alt="{html.escape(alt or ALT.get(name, ""))}" {load}>')


LOGO = ('<svg class="logo-mark" viewBox="0 0 48 48" aria-hidden="true"><defs><linearGradient id="lg" x1="0" y1="0" x2="1" y2="1">'
        '<stop offset="0" stop-color="#16b2e6"/><stop offset="1" stop-color="#072c48"/></linearGradient></defs>'
        '<rect width="48" height="48" rx="14" fill="url(#lg)"/><path d="M5 35 15 23l6 7 8-13 14 18z" fill="#04192b" opacity=".45"/>'
        '<path d="M24 8c5 6.4 8.6 11 8.6 15.6a8.6 8.6 0 0 1-17.2 0C15.4 19 19 14.4 24 8z" fill="#fff"/>'
        '<path d="M20 24.6a4 4 0 0 0 4 4" stroke="#16b2e6" stroke-width="2.4" fill="none" stroke-linecap="round"/></svg>')

WAVES = ('<div class="waves" aria-hidden="true"><svg class="w2" viewBox="0 0 2880 80" preserveAspectRatio="none"><path fill="#ffffff" opacity=".35" '
         'd="M0 40C240 10 480 10 720 40s480 30 720 0 480-30 720 0 480 30 720 0v40H0z"/></svg>'
         '<svg viewBox="0 0 2880 80" preserveAspectRatio="none"><path fill="#ffffff" d="M0 50C240 25 480 25 720 50s480 25 720 0 480-25 720 0 480 25 720 0v30H0z"/></svg></div>')

# ------------------------------------------------------------------ shared blocks
def svc_cards(limit=None, exclude=None):
    items = [p for p in SERVICES if p["path"] != exclude][:limit]
    return '<div class="cards stagger">' + "".join(
        f'<a class="scard" href="{href(p["path"])}"><div class="pic">{pic(p.get("img"), sizes="(max-width: 640px) 100vw, 33vw", alt=ALT.get(p.get("img") or "", p["h1"]))}</div>'
        f'<span class="tag">{icon(p["icon"])}{html.escape(p["card"])}</span>'
        f'<div class="body"><h3>{html.escape(p["h1"].replace(" in San Tan Valley", ""))}</h3><p>{html.escape(p.get("pitch", p["blurb"]))}</p><span class="more">Learn more</span></div></a>'
        for p in items) + "</div>"


def guide_cards(items):
    return '<div class="cards stagger">' + "".join(
        f'<a class="scard" href="{href(p["path"])}"><div class="pic">{pic(p.get("img"), sizes="(max-width: 640px) 100vw, 33vw")}</div>'
        f'<span class="tag">{icon("book")}Guide</span><div class="body"><h3>{html.escape(p["h1"])}</h3><p>{html.escape(p["blurb"])}</p><span class="more">Read the guide</span></div></a>'
        for p in items) + "</div>"


def block_services():
    return svc_cards()


def block_guides():
    return guide_cards(GUIDES)


def block_callband():
    return cta_band(inner=True)


BLOCKS = {"services": block_services, "guides": block_guides, "callband": block_callband}


def cta_band(inner=False, title="Water on the floor right now?", text=None):
    text = text or f"Shut off the main valve, then call. A restoration crew serving San Tan Valley 85140 and 85143 is sent your way, and you get an arrival time before you hang up."
    band = (f'<div class="ctaband rv z"><div><h2>{html.escape(title)}</h2><p>{html.escape(text)}</p></div>'
            f'<a class="btn big" href="tel:{TEL}">{icon("phone")} Call {PHONE}</a></div>')
    return band if inner else f'<section class="sec tight"><div class="wrap">{band}</div></section>'


def faq_block(faqs, center=False, title="Frequently asked questions", sub=None):
    if not faqs:
        return ""
    items = "".join(f'<details class="qa"><summary>{inline(q)}</summary><div class="a"><p>{inline(a)}</p></div></details>' for q, a in faqs)
    head = f'<div class="head{" center" if center else ""} rv"><h2 id="{hid("faq")}">{title}</h2>{f"<p>{sub}</p>" if sub else ""}</div>'
    return f'<section class="sec sand"><div class="wrap">{head}<div class="faq{" center" if center else ""} stagger">{items}</div></div></section>'


def related_block(p):
    rel = [BY[r] for r in p.get("related", []) if r in BY]
    for r in p.get("related", []):
        if r not in BY:
            MISSING.add(r)
    if not rel:
        return ""
    cards = "".join(f'<a class="tcard" href="{href(r["path"])}">{icon(r.get("icon", "book"))}<h3>{html.escape(r["h1"])}</h3><p>{html.escape(r.get("blurb", ""))}</p><span class="more">Read more</span></a>' for r in rel)
    return f'<section class="sec"><div class="wrap"><div class="head rv"><h2>Related help</h2></div><div class="cards stagger">{cards}</div></div></section>'


def sources_html(p):
    return ""  # source list removed on request (Dec 20); citations stay in schema only
    if not p.get("sources"):
        return ""
    li = "".join(f'<li><a href="{u}" rel="noopener" target="_blank">{html.escape(n)}</a></li>' for n, u in p["sources"])
    return f'<h2 id="{hid("sources")}">Sources</h2><ul class="src">{li}</ul>'


def reviews_block(where=None):
    revs = [r for r in CFG.get("reviews", []) if not where or where.lower() in (r.get("location", "") + r.get("text", "")).lower()]
    if not revs:
        return ""
    items = "".join(f'<div class="review"><div class="stars">{"&#9733;" * int(r.get("stars", 5))}</div><p>{html.escape(r["text"])}</p><b>{html.escape(r["name"])}</b> <small>{html.escape(r.get("location", ""))}, Google review</small></div>' for r in revs)
    return f'<section class="sec"><div class="wrap"><div class="head rv"><h2>What homeowners say on Google</h2></div><div class="reviews stagger">{items}</div></div></section>'


def rating_badge():
    if not (CFG.get("google_rating") and CFG.get("google_review_count") and CFG.get("google_profile_url")):
        return ""
    return (f'<a class="rating" href="{html.escape(CFG["google_profile_url"])}" rel="noopener" target="_blank"><span class="stars">&#9733;&#9733;&#9733;&#9733;&#9733;</span>'
            f'<span><b>{CFG["google_rating"]}</b> on Google from {CFG["google_review_count"]} reviews</span></a>')


def call_card(title="Get help in minutes", sub="One call connects you with a local water damage crew."):
    steps = ("Tell us what happened and your ZIP code.", "You are connected with a restoration crew that serves your area.", "You get an arrival time before you hang up.")
    li = "".join(f"<li><span>{i}</span>{html.escape(t)}</li>" for i, t in enumerate(steps, 1))
    return (f'<div class="qcard"><h2 class="qh">{html.escape(title)}</h2><p class="sub">{html.escape(sub)}</p>'
            f'<a class="callbig" href="tel:{TEL}"><span class="ring">{icon("phone")}</span><span><small>Call now, {AVAIL}</small><b>{PHONE}</b></span></a>'
            f'<div class="or">what happens when you call</div><ol class="callsteps">{li}</ol>'
            f'<a class="btn big full" href="tel:{TEL}">{icon("phone")} Call {PHONE}</a></div>')


def lead_form(fid, compact=False):
    opts = "".join(f"<option>{o}</option>" for o in ("Water on the floor now", "Burst pipe or leak", "Slab leak", "Ceiling leak", "Sewage or toilet overflow", "Monsoon or storm water", "Mold after a leak", "Other"))
    msg = "" if compact else f'<label>Anything else we should know<textarea name="message" id="{fid}-msg" rows="3"></textarea></label>'
    return f'''<form class="lead-form" id="{fid}" action="/contact.php" method="post" data-phone="{PHONE}">
<div class="row"><label>Your name<input id="{fid}-name" name="name" autocomplete="name" required></label>
<label>Phone<input id="{fid}-phone" name="phone" type="tel" autocomplete="tel" required inputmode="tel"></label></div>
<div class="row"><label>ZIP code<input id="{fid}-zip" name="zip" inputmode="numeric" pattern="[0-9]{{5}}" maxlength="5" required></label>
<label>What happened<select id="{fid}-issue" name="issue" required>{opts}</select></label></div>{msg}
<label class="hp" aria-hidden="true">Leave this empty<input name="company" tabindex="-1" autocomplete="off"></label>
<label class="consent"><input type="checkbox" id="{fid}-consent" name="consent" value="yes" required><span>I agree to be called or texted about this water damage request at the number above, including by a partner restoration company. Consent is not a condition of any purchase.</span></label>
<button class="btn" type="submit">{icon("phone")} Request a callback</button>
<div class="form-msg" role="status" aria-live="polite"></div></form>'''


# ------------------------------------------------------------------ schema
ORG_ID = DOMAIN + "/#organization"
AREA = [{"@type": "City", "name": "San Tan Valley", "containedInPlace": {"@type": "AdministrativeArea", "name": "Pinal County, Arizona"}, "sameAs": WIKI_STV},
        {"@type": "PostalCode", "name": "85140"}, {"@type": "PostalCode", "name": "85143"}]


def org():
    o = {"@type": "Organization", "@id": ORG_ID, "name": BRAND, "url": DOMAIN + "/", "logo": DOMAIN + "/assets/logo.svg",
         "telephone": TEL, "areaServed": AREA, "knowsAbout": ["Water damage restoration", "Structural drying", "Burst pipe water damage", "Slab leak water damage", "Mold after water damage"],
         "contactPoint": {"@type": "ContactPoint", "telephone": TEL, "contactType": "customer service", "areaServed": "US-AZ", "availableLanguage": "English"}}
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


def faq_pairs(p):
    if p["path"] == "/faq/":
        out, q = [], None
        for ln in p["body"].split("\n"):
            if ln.startswith("### "):
                q = ln[4:]
            elif q and ln.strip() and not ln.startswith("#"):
                out.append((q, ln.strip()))
                q = None
        return out
    return p.get("faqs", [])


def schema(p):
    url = DOMAIN + p["path"]
    g = [org()]
    if p["path"] == "/":
        g.append({"@type": "WebSite", "@id": DOMAIN + "/#website", "url": DOMAIN + "/", "name": BRAND, "publisher": {"@id": ORG_ID}})
    page = {"@type": "WebPage", "@id": url + "#webpage", "url": url, "name": p["title"], "description": p["desc"], "dateModified": UPDATED,
            "isPartOf": {"@id": DOMAIN + "/#website"}, "about": {"@id": ORG_ID}, "inLanguage": "en-US"}
    if p.get("img") and not p["img"].startswith("svg:"):
        page["primaryImageOfPage"] = DOMAIN + "/assets/img/" + p["img"] + ".webp"
    g.append(page)
    if p.get("service_type"):
        g.append({"@type": "Service", "@id": url + "#service", "name": p["h1"], "serviceType": p["service_type"], "provider": {"@id": ORG_ID},
                  "areaServed": p.get("area") or AREA, "url": url, "description": p["desc"],
                  "availableChannel": {"@type": "ServiceChannel", "servicePhone": {"@type": "ContactPoint", "telephone": TEL}}})
    if p["kind"] == "guide":
        art = {"@type": "Article", "@id": url + "#article", "headline": p["h1"], "description": p["desc"], "dateModified": UPDATED, "datePublished": "2026-12-19",
               "author": {"@id": ORG_ID}, "publisher": {"@id": ORG_ID}, "mainEntityOfPage": {"@id": url + "#webpage"}}
        if p.get("sources"):
            art["citation"] = [u for _, u in p["sources"]]
        g.append(art)
    pairs = faq_pairs(p)
    if pairs:
        g.append({"@type": "FAQPage", "@id": url + "#faq", "mainEntity": [{"@type": "Question", "name": plain(q), "acceptedAnswer": {"@type": "Answer", "text": plain(a)}} for q, a in pairs]})
    g.append({"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": DOMAIN + u} for i, (n, u) in enumerate(crumbs_of(p))]})
    return json.dumps({"@context": "https://schema.org", "@graph": g}, ensure_ascii=False)


# ------------------------------------------------------------------ header and footer
def nav():
    svc = "".join(f'<a href="{href(p["path"])}">{icon(p["icon"])}<span><b>{html.escape(p["card"])}</b><span>{html.escape(p["blurb"])}</span></span></a>' for p in SERVICES)
    drawer_svc = "".join(f'<a href="{href(p["path"])}">{icon(p["icon"])}{html.escape(p["card"])}</a>' for p in SERVICES)
    main = [("/service-area/", "Service area", "pin"), ("/queen-creek-water-damage-restoration/", "Queen Creek", "pin"), ("/water-damage-restoration-cost/", "Cost", "cost"),
            ("/water-damage-insurance-claims/", "Insurance", "shield"), ("/guides/", "Guides", "book"), ("/about/", "About", "home"), ("/contact/", "Contact", "phone")]
    top_links = "".join(f'<a href="{href(u)}">{t}</a>' for u, t, _ in main if u not in ("/queen-creek-water-damage-restoration/", "/about/"))
    drawer_links = "".join(f'<a href="{href(u)}">{icon(i)}{t}</a>' for u, t, i in main)
    return f'''<div class="progress" aria-hidden="true"></div>
<header class="top"><div class="wrap bar">
<a class="brand" href="{href('/')}">{LOGO}<span>{BRAND}<small>{html.escape(CFG.get("tagline", ""))}</small></span></a>
<nav class="menu" aria-label="Main">
<details class="drop"><summary>Services</summary><div class="dd">{svc}</div></details>{top_links}
</nav>
<a class="callnow" href="tel:{TEL}"><span class="ring">{icon("phone")}</span><span><small>Call {AVAIL}</small><b>{PHONE}</b></span></a>
<button class="burger" type="button" aria-label="Open menu" aria-expanded="false"><span></span><span></span><span></span></button>
</div></header>
<div class="drawer" aria-hidden="true"><div class="scrim"></div><div class="panel" role="dialog" aria-label="Menu">
<button class="close" type="button" aria-label="Close menu">&times;</button>
<a href="{href('/')}">{icon("home")}Home</a><p class="dh">Services</p>{drawer_svc}<p class="dh">More</p>{drawer_links}
<a class="btn" href="tel:{TEL}">{icon("phone")} Call {PHONE}</a></div></div>'''


def footer():
    col = lambda ps: "".join(f'<li><a href="{href(p["path"])}">{html.escape(p.get("card", p["crumb"]))}</a></li>' for p in ps)
    company = [BY[x] for x in ("/about/", "/contact/", "/faq/", "/privacy/") if x in BY]
    help_ = [BY[x] for x in ("/water-damage-restoration-cost/", "/water-damage-insurance-claims/", "/guides/") if x in BY] + GUIDES[:4]
    areas = [BY[x] for x in ("/service-area/", "/queen-creek-water-damage-restoration/") if x in BY]
    return f'''<footer class="foot"><svg class="wave-top" viewBox="0 0 1440 60" preserveAspectRatio="none" aria-hidden="true"><path fill="#04192b" d="M0 30C240 0 480 0 720 30s480 30 720 0v30H0z"/></svg>
<div class="fbody"><div class="wrap fgrid">
<div><a class="brand light" href="{href('/')}">{LOGO}<span>{BRAND}<small>{html.escape(CFG.get("tagline", ""))}</small></span></a>
<p style="margin-top:16px">Water damage help for homes in the Town of San Tan Valley, in northern Pinal County, Arizona.</p>
<p class="big"><a href="tel:{TEL}">{PHONE}</a><br><small>Phone lines answered {AVAIL}</small></p>
<p>Service area: San Tan Valley 85140 and 85143, plus nearby Queen Creek 85142.</p></div>
<div><h2 class="fh">Services</h2><ul>{col(SERVICES)}</ul></div>
<div><h2 class="fh">Help and guides</h2><ul>{col(help_)}</ul></div>
<div><h2 class="fh">Area and company</h2><ul>{col(areas + company)}</ul></div></div>
<div class="wrap disclose"><p><b>How this service works.</b> {BRAND} is a referral service, not a contractor. When you call, you are connected with an independent water damage restoration company that serves San Tan Valley. That company gives you its own estimate, does the work and bills you or your insurer directly. Ask the crew for its Arizona Registrar of Contractors (ROC) licence number for any rebuild work and for its IICRC certifications. We may be paid for connecting your call. Information on this site is general guidance, not legal, insurance or medical advice.</p>
<p>&copy; 2026 {BRAND}. Last updated {UPDATED}.</p></div></div></footer>
<a class="callbar" href="tel:{TEL}">{icon("phone")} Call {PHONE} <small>{AVAIL}</small></a>'''


def crumbs_html(p):
    return '<nav aria-label="Breadcrumb"><ol class="crumbs">' + "".join(
        f'<li><a href="{href(u)}">{html.escape(n)}</a></li>' if u != p["path"] else f'<li aria-current="page">{html.escape(n)}</li>'
        for n, u in crumbs_of(p)) + "</ol></nav>"


def badges():
    items = [("clock", f"Phones answered {AVAIL}"), ("pin", "Local to 85140 and 85143"), ("check", "Arrival time given on the call"), ("doc", "Insurance claim guide included")]
    return '<ul class="badges">' + "".join(f"<li>{icon(i)}{t}</li>" for i, t in items) + "</ul>"


def hero_inner(p, side=None, floaty=None):
    img = p.get("img")
    side = side if side is not None else (f'<div class="hcard"><div class="ph">{pic(img, eager=True, sizes="(max-width: 860px) 100vw, 45vw")}</div>{floaty or ""}</div>' if img else "")
    eyebrow = {"service": "Water damage service", "commercial": "Costs and insurance", "location": "Service area", "guide": "Homeowner guide"}.get(p["kind"], BRAND)
    return f'''<section class="hero inner"><div class="blob a"></div><div class="blob b"></div><div class="wrap in-wrap">{crumbs_html(p)}
<div class="hgrid"><div class="hin"><span class="eyebrow dark"><span class="dot"></span>{eyebrow} &middot; San Tan Valley, AZ</span>
<h1>{html.escape(p["h1"])}</h1><p class="lead">{inline(p["lead"])}</p>
<div class="ctas"><a class="btn big" href="tel:{TEL}">{icon("phone")} Call {PHONE}</a>{ghost_btn(p)}</div>{badges()}</div>
<div class="hside">{side}</div></div></div>{WAVES}</section>'''


def ghost_btn(p):
    if p["path"] == "/water-damage-restoration-cost/":
        t, u = "Insurance claims", "/water-damage-insurance-claims/"
    else:
        t, u = "What it costs", "/water-damage-restoration-cost/"
    return f'<a class="btn ghost" href="{href(u)}">{t}</a>'


def floaty(icon_name, big, small):
    return f'<div class="floaty">{icon(icon_name)}<div><b>{html.escape(big)}</b><small>{html.escape(small)}</small></div></div>'


def prose_main(p, body_html, toc):
    side_toc = "".join(f'<li><a href="{href("#" + sid)}">{html.escape(t)}</a></li>' for sid, t in toc)
    meta = (f'<div class="meta"><span>{icon("clock")}Updated {UPDATED}</span><span>{icon("pin")}Written for San Tan Valley homes</span></div>'
            if p["kind"] in ("guide", "service", "commercial", "location") else "")
    side = (f'<aside class="side"><div class="sticky"><div class="callcard"><b>Need help now?</b><p>Speak with someone about your water problem and get a crew on the way.</p>'
            f'<a class="btn" href="tel:{TEL}">{icon("phone")} {PHONE}</a><small>Answered {AVAIL}. San Tan Valley 85140, 85143 and Queen Creek.</small></div>'
            + (f'<div class="toc"><b>On this page</b><ol>{side_toc}</ol></div>' if toc else "") + "</div></aside>")
    return f'<section class="sec"><div class="wrap main"><article class="prose rv">{meta}{body_html}{sources_html(p)}</article>{side}</div></section>'


# ------------------------------------------------------------------ page templates
def page_service(p):
    secs = sections(p["body"])
    slots = p.get("slots", {})
    used = {v for v in slots.values() if v}
    get = lambda h: next((t for hh, t in secs if hh == h), "")
    if p.get("definition"):
        definition = f"<p>{inline(p['definition'])}</p>"
    elif slots.get("definition"):
        definition = md(get(slots["definition"]))
    else:
        definition = ""
    steps = p.get("steps") or (steps_of(get(slots["steps"])) if slots.get("steps") else [])
    steps_intro = non_list(get(slots["steps"])) if slots.get("steps") else ""
    out = [hero_inner(p, floaty=floaty("pin", "San Tan Valley 85140 · 85143", "Crews also cover Queen Creek 85142"))]
    # 1 definition
    out.append(f'''<section class="sec"><div class="wrap split"><div class="rv l"><span class="eyebrow">What it is</span><h2 id="{hid('what-it-is')}">What is {html.escape(p["card"].lower())}?</h2>
<div class="lede">{definition}</div><a class="btn line" href="{href('#how-it-works')}">See the step-by-step process</a></div>
<div class="frame rv r">{pic(p.get("img"), sizes="(max-width: 860px) 100vw, 50vw")}</div></div></section>''')
    # 2 problem -> solution
    if p.get("problems"):
        rows = "".join(f'<div class="ps-row"><div class="prob"><small>The problem</small>{html.escape(a)}</div><div class="arrow">{icon("arrow")}</div><div class="sol"><small>The fix</small>{html.escape(b)}</div></div>' for a, b in p["problems"])
        out.append(f'<section class="sec ice"><div class="wrap"><div class="head rv"><h2 id="{hid("problems")}">The problem, and how it gets fixed</h2><p>These are the situations San Tan Valley homeowners call about most, and what the crew does about each one.</p></div><div class="ps stagger">{rows}</div></div></section>')
    # 3 steps
    if steps:
        lis = "".join(f"<li><b>{inline(a)}</b><span>{inline(b)}</span></li>" for a, b in steps)
        intro = f"<p>{inline(steps_intro)}</p>" if steps_intro else "<p>The same order every time, so nothing is missed and your insurer gets a clear record.</p>"
        out.append(f'<section class="sec dark"><div class="wrap"><div class="head rv"><span class="eyebrow dark">Step by step</span><h2 id="{hid("how-it-works")}">How the service works</h2>{intro}</div><ol class="timeline stagger">{lis}</ol></div></section>')
    # 4 benefits
    if p.get("benefits"):
        icons = ["shield", "clock", "check", "doc"]
        cards = "".join(f'<div class="tcard">{icon(icons[i % 4])}<h3>{html.escape(a)}</h3><p>{html.escape(b)}</p></div>' for i, (a, b) in enumerate(p["benefits"]))
        out.append(f'<section class="sec"><div class="wrap"><div class="head rv"><h2 id="{hid("benefits")}">Why it matters</h2></div><div class="cards four stagger">{cards}</div></div></section>')
    # 5 local relevance
    if p.get("local"):
        chips = "".join(f'<a class="chip" href="{href("/service-area/#" + s)}">{icon("pin")}{n}</a>' for n, s in COMMUNITIES[:8])
        out.append(f'''<section class="sec sand"><div class="wrap split rev"><div class="rv r"><span class="eyebrow">Local service</span><h2 id="{hid('local')}">{html.escape(p["card"])} across San Tan Valley</h2>
<p class="lede">{inline(p["local"])}</p><div class="chips">{chips}<a class="chip" href="{href('/queen-creek-water-damage-restoration/')}">{icon("pin")}Queen Creek</a></div></div>
<div class="frame rv l">{pic("aerial-neighborhood", sizes="(max-width: 860px) 100vw, 50vw")}</div></div></section>''')
    # 6 pricing signals
    if p.get("pricing"):
        lis = "".join(f"<li>{icon('check')}<span>{inline(x)}</span></li>" for x in p["pricing"])
        txt = md(get(slots["pricing"])) if slots.get("pricing") else ""
        out.append(f'''<section class="sec"><div class="wrap price"><div class="rv l"><span class="eyebrow">Pricing</span><h2 id="{hid('pricing')}">What it costs, with no guesswork</h2>{txt}
<p><a href="{href('/water-damage-restoration-cost/')}">See the full water damage cost guide</a> or read <a href="{href('/water-damage-insurance-claims/')}">what insurance usually pays</a>.</p></div>
<div class="pbox rv r"><h3>Before any work starts</h3><ul>{lis}</ul></div></div></section>''')
    # 7 in-depth remaining sections
    rest = [(h, t) for h, t in secs if h and h not in used]
    if rest:
        toc = []
        body = md("\n".join(f"## {h}\n{t}" for h, t in rest), toc)
        out.append(prose_main(p, f'<h2 id="{hid("in-depth")}">{html.escape(p["card"])}: the full guide</h2>' + body, [("in-depth", "The full guide")] + toc))
    out.append(faq_block(p.get("faqs"), title=f"{p['card']} questions"))
    out.append(related_block(p))
    out.append(cta_band())
    return "".join(out)


COMMUNITIES = [("Johnson Ranch", "johnson-ranch"), ("Copper Basin", "copper-basin"), ("Pecan Creek", "pecan-creek-north-and-pecan-creek-south"),
               ("Rancho Bella Vista", "rancho-bella-vista-and-bella-vista-farms"), ("Bella Vista Farms", "rancho-bella-vista-and-bella-vista-farms"),
               ("San Tan Heights", "san-tan-heights"), ("Circle Cross Ranch", "circle-cross-ranch-and-skyline-ranch"), ("Skyline Ranch", "circle-cross-ranch-and-skyline-ranch"),
               ("Morning Sun Farms", "morning-sun-farms-castlegate-and-laredo-ranch"), ("Castlegate", "morning-sun-farms-castlegate-and-laredo-ranch"),
               ("Laredo Ranch", "morning-sun-farms-castlegate-and-laredo-ranch"), ("Wales Ranch", "wales-ranch-and-combs-ranch"), ("Combs Ranch", "wales-ranch-and-combs-ranch"),
               ("Superstition Vistas", "superstition-vistas")]
ZIPOF = {"Johnson Ranch": "85140", "San Tan Heights": "85140", "Pecan Creek": "85140", "Circle Cross Ranch": "85140", "Castlegate": "85140", "Skyline Ranch": "85140",
         "Copper Basin": "85143", "Rancho Bella Vista": "85143", "Bella Vista Farms": "85143", "Morning Sun Farms": "85143", "Laredo Ranch": "85143", "Wales Ranch": "85143",
         "Combs Ranch": "85143", "Superstition Vistas": "Northeast"}


def map_html():
    if MODE == "site":
        return f'<div class="map">{ART["map"]}<iframe title="Map of San Tan Valley, Arizona" src="https://www.google.com/maps?q=San+Tan+Valley,+AZ&amp;z=11&amp;output=embed" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div>'
    return f'<div class="map">{ART["map"]}</div>'


def jobs_block(p):
    if not p.get("jobs"):
        return ""
    cards = "".join(f'<div class="job"><span class="lab">Example scenario</span><h3>{html.escape(t)}</h3><span class="where">{icon("pin", "ic")}{html.escape(w)}</span><p>{html.escape(x)}</p></div>'.replace('class="ic"', 'class="ic" style="display:inline;width:15px;height:15px;vertical-align:-2px;margin-right:4px"') for w, t, x in p["jobs"])
    return f'<section class="sec sand"><div class="wrap"><div class="head rv"><span class="eyebrow">Local jobs</span><h2 id="{hid("local-jobs")}">What a typical job looks like here</h2></div><div class="jobs stagger">{cards}</div><p class="note">{html.escape(p["jobs_note"])}</p></div></section>'


def page_location(p):
    secs = sections(p["body"])
    first_h, first_t = secs[0]
    out = [hero_inner(p, floaty=floaty("pin", "ZIP 85142" if "queen" in p["path"] else "ZIP 85140 · 85143", "Phones answered " + AVAIL))]
    out.append(f'''<section class="sec"><div class="wrap split"><div class="rv l"><span class="eyebrow">Local service</span><h2 id="{hid(slugify(first_h))}">{inline(first_h)}</h2>{md(first_t)}</div>
<div class="rv r">{map_html()}</div></div></section>''')
    out.append(S.areas_map(p["path"], href, icon, PHONE, len(SERVICES)))
    if p.get("why"):
        icons = ["phone", "home", "drop", "storm"]
        cards = "".join(f'<div class="tcard">{icon(icons[i % 4])}<h3>{html.escape(a)}</h3><p>{html.escape(b)}</p></div>' for i, (a, b) in enumerate(p["why"]))
        place = "Queen Creek" if "queen" in p["path"] else "San Tan Valley"
        out.append(f'<section class="sec dark"><div class="wrap"><div class="head rv"><span class="eyebrow dark">Why call us</span><h2 id="{hid("why")}">Why {place} homeowners call this number</h2></div><div class="cards four stagger">{cards}</div></div></section>')
    if p.get("landmarks"):
        chips = "".join(f'<span class="chip">{icon("pin")}{html.escape(x)}</span>' for x in p["landmarks"])
        out.append(f'<section class="sec"><div class="wrap"><div class="head rv"><h2 id="{hid("landmarks")}">Landmarks and coverage</h2><p>Crews work along these roads and near these places every week.</p></div><div class="chips stagger">{chips}</div></div></section>')
    rest = secs[1:]
    toc = []
    body = md("\n".join(f"## {h}\n{t}" for h, t in rest), toc)
    out.append(prose_main(p, body, toc))
    out.append(jobs_block(p))
    out.append(reviews_block("queen creek" if "queen" in p["path"] else "san tan"))
    out.append(faq_block(p.get("faqs"), title=("Queen Creek" if "queen" in p["path"] else "San Tan Valley") + " water damage questions"))
    links = svc_cards(limit=4)
    out.append(f'<section class="sec"><div class="wrap"><div class="head rv"><h2>Services in this area</h2><p>Every service below is available here. Nearby: <a href="{href("/service-area/" if "queen" in p["path"] else "/queen-creek-water-damage-restoration/")}">{"San Tan Valley neighborhoods" if "queen" in p["path"] else "Queen Creek"}</a> and the <a href="{href("/")}">home page</a>.</p></div>{links}</div></section>')
    out.append(cta_band())
    return "".join(out)


def page_guide(p):
    toc = []
    body = md(p["body"], toc)
    key = f'<div class="answer"><b>Short answer:</b> {inline(p["lead"])}</div>'
    out = [hero_inner(p, floaty=floaty("book", "Homeowner guide", "Answer first, plain English"))]
    out.append(prose_main(p, key + body, toc))
    out.append(faq_block(p.get("faqs")))
    out.append(related_block(p))
    out.append(cta_band())
    return "".join(out)


def page_commercial(p):
    toc = []
    body = md(p["body"], toc)
    out = [hero_inner(p, floaty=floaty("cost" if "cost" in p["path"] else "shield", "Sourced figures", "HomeAdvisor 2025 and HomeGuide 2026" if "cost" in p["path"] else "Arizona DIFI guidance"))]
    out.append(prose_main(p, body, toc))
    out.append(faq_block(p.get("faqs")))
    out.append(related_block(p))
    out.append(cta_band())
    return "".join(out)


def page_faq(p):
    groups, cur = [], None
    for ln in p["body"].strip().split("\n"):
        if ln.startswith("## "):
            cur = [ln[3:], []]
            groups.append(cur)
        elif ln.startswith("### "):
            cur[1].append([ln[4:], ""])
        elif ln.strip() and cur and cur[1]:
            cur[1][-1][1] += (" " if cur[1][-1][1] else "") + ln.strip()
    out = [hero_inner(p, side=f'<div class="hcard"><div class="ph">{pic(p.get("img"), eager=True)}</div>{floaty("book", str(sum(len(g[1]) for g in groups)) + " answers", "Grouped by topic")}</div>')]
    chips = "".join(f'<a class="chip" href="{href("#" + slugify(g[0]))}">{html.escape(g[0])}</a>' for g in groups)
    out.append(f'<section class="sec tight"><div class="wrap"><div class="chips rv">{chips}</div></div></section>')
    for i, (g, qs) in enumerate(groups):
        items = "".join(f'<details class="qa"{" open" if j == 0 else ""}><summary>{inline(q)}</summary><div class="a"><p>{inline(a)}</p></div></details>' for j, (q, a) in enumerate(qs))
        out.append(f'<section class="sec{" sand" if i % 2 else ""} tight"><div class="wrap"><div class="head rv"><h2 id="{hid(slugify(g))}">{html.escape(g)}</h2></div><div class="faq stagger">{items}</div></div></section>')
    out.append(cta_band())
    return "".join(out)


def page_contact(p):
    nap = (f'<div class="cards four stagger">'
           f'<a class="tcard" href="tel:{TEL}">{icon("phone")}<h3>Phone</h3><p>{PHONE}<br>Answered {AVAIL}</p></a>'
           f'<div class="tcard">{icon("pin")}<h3>Service area</h3><p>Town of San Tan Valley, AZ 85140 and 85143, and Queen Creek 85142. Crews come to you, so there is no walk-in office.</p></div>'
           f'<div class="tcard">{icon("check")}<h3>Arrival time</h3><p>Given on the call, based on the nearest available crew.</p></div>'
           f'<div class="tcard">{icon("clock")}<h3>Hours</h3><p>Phones answered {AVAIL}. Call as soon as you see water so drying can start early.</p></div></div>')
    toc = []
    body = md(p["body"], toc)
    out = [hero_inner(p, side=call_card("Call for water damage help", "Calling is the fastest way to get a crew to your home."))]
    out.append(f'<section class="sec"><div class="wrap"><div class="head rv"><h2 id="{hid("contact-details")}">Contact details</h2><p>{BRAND} &middot; {PHONE} &middot; Serving San Tan Valley, Arizona</p></div>{nap}</div></section>')
    out.append(f'<section class="sec sand"><div class="wrap split"><div class="rv l prose">{body}</div><div class="rv r">{map_html()}</div></div></section>')
    out.append(cta_band())
    return "".join(out)


def page_about(p):
    toc = []
    body = md(p["body"], toc)
    stds = [("badge", "IICRC standards", "Water work is explained against ANSI/IICRC S500 and mold work against S520, the industry's restoration standards."),
            ("shield", "Licence you can check", "Rebuild work needs an Arizona ROC licence. Every page tells you to ask for the number and look it up."),
            ("meter", "Measured drying", "Daily moisture readings decide when a job is dry, and you get the log."),
            ("doc", "Sourced information", "Costs, insurance and local facts name their source, such as EPCOR, the NWS and Arizona DIFI.")]
    cards = "".join(f'<div class="tcard">{icon(i)}<h3>{t}</h3><p>{x}</p></div>' for i, t, x in stds)
    out = [hero_inner(p, floaty=floaty("shield", "Honest by design", "No invented reviews or credentials"))]
    out.append(f'<section class="sec dark"><div class="wrap"><div class="head rv"><span class="eyebrow dark">Expertise and trust</span><h2>What you can count on</h2></div><div class="cards four stagger">{cards}</div></div></section>')
    out.append(prose_main(p, body, toc))
    out.append(reviews_block())
    out.append(cta_band())
    return "".join(out)


def page_simple(p):
    toc = []
    body = md(p["body"], toc)
    out = [hero_inner(p)]
    out.append(f'<section class="sec"><div class="wrap"><article class="prose rv" style="margin:0 auto">{body}</article></div></section>')
    out.append(cta_band())
    return "".join(out)


def page_guides_hub(p):
    out = [hero_inner(p, floaty=floaty("book", f"{len(GUIDES)} guides", "Written for San Tan Valley homes"))]
    out.append(f'<section class="sec"><div class="wrap"><div class="head rv"><h2 id="{hid("all-guides")}">All guides</h2><p>Start with the one that matches what is happening in your home.</p></div>{guide_cards(GUIDES)}</div></section>')
    out.append(cta_band())
    return "".join(out)


def page_home(p):
    secs = dict((h, t) for h, t in sections(p["body"]) if h)
    steps = steps_of(secs["What water damage restoration includes"])
    probs = bullets_of(secs["Water damage problems we see most in San Tan Valley homes"])
    hero = f'''<section class="hero"><div class="bgimg">{pic("aerial-neighborhood", eager=True, sizes="100vw")}</div><div class="blob a"></div><div class="blob b"></div>
<div class="wrap in-wrap hgrid"><div class="hin"><span class="eyebrow dark"><span class="dot"></span>Phones answered {AVAIL} &middot; San Tan Valley 85140 &middot; 85143</span>
<h1>Water Damage Restoration in <span class="grad-text">San Tan Valley, AZ</span></h1>
<p class="lead">{inline(p["lead"])}</p>
<div class="ctas"><a class="btn big" href="tel:{TEL}">{icon("phone")} Call {PHONE}</a><a class="btn ghost" href="{href('#how-it-works')}">How it works</a></div>
{badges()}{rating_badge()}</div>
<div class="hside">{call_card()}</div></div>{WAVES}</section>'''
    stats = [("24", "48", " hrs", "Window before mold can start on wet materials", "US EPA guidance"),
             ("15", "18", " gpg", "Water hardness in EPCOR's San Tan system", "EPCOR 2025 report"),
             ("3", "5", " days", "Typical drying time with professional equipment", "Moisture readings decide"),
             (None, None, "Jun 15 to Sep 30", "Arizona monsoon season, when flash floods hit", "National Weather Service")]
    st = "".join((f'<div class="stat"><b data-count="{a}" data-to="{b}" data-suffix="{s}">{a}&ndash;{b}{s}</b><span>{t}</span><small>{src}</small></div>' if a
                  else f'<div class="stat"><b>{s}</b><span>{t}</span><small>{src}</small></div>') for a, b, s, t, src in stats)
    stats_html = f'<section class="sec tight" style="padding-top:0"><div class="wrap"><div class="stats stagger">{st}</div></div></section>'
    services = f'''<section class="sec"><div class="wrap"><div class="head center rv"><span class="eyebrow">Our core services</span><h2 id="{hid('services')}">Water damage services in San Tan Valley</h2>
<p>Pick the problem that matches what you see. Each service page explains the fix, the steps, what it costs and what insurance usually covers.</p></div>{svc_cards()}</div></section>'''
    tl = "".join(f"<li><b>{inline(a)}</b><span>{inline(b)}</span></li>" for a, b in steps)
    process = f'''<section class="sec dark"><div class="wrap"><div class="head rv"><span class="eyebrow dark">The process</span><h2 id="{hid('process')}">What water damage restoration includes</h2>
<p>Every job follows the same order, set out in the IICRC S500 standard that professional restorers train on. Skipping a step is how homes end up with mold or a second claim months later.</p></div><ol class="timeline stagger">{tl}</ol>
<p class="rv" style="margin-top:26px">{link("Read the full restoration process guide", "/guides/water-damage-restoration-process/")}</p></div></section>'''
    def prob_card(i, a, b):
        m = re.search(r"\s*See \[[^\]]+\]\((/[^)]+)\)\.?", b)
        target = m.group(1) if m else ("/emergency-water-removal/" if "heater" in (a or "").lower() else "/emergency-water-removal/")
        text = (b[:m.start()] + b[m.end():]).strip() if m else b
        label = BY[target]["card"] if target in BY else "Learn more"
        return (f'<div class="tcard">{icon(["pipe", "slab", "home", "fan", "storm", "sewage"][i % 6])}<h3>{inline(a or "")}</h3><p>{inline(text)}</p>'
                f'<a class="cbtn" href="{href(target)}">{html.escape(label)}</a></div>')
    pc = "".join(prob_card(i, a, b) for i, (a, b) in enumerate(probs))
    problems = f'''<section class="sec ice"><div class="wrap"><div class="head rv"><h2 id="{hid('local-problems')}">Water damage problems we see most in San Tan Valley homes</h2>
<p>San Tan Valley's housing is young (the median home was built in 2006), so most water damage here comes from plumbing, appliances and weather.</p></div><div class="cards stagger">{pc}</div></div></section>'''
    area_cards = "".join(f'<a class="area" href="{href("/service-area/#" + s)}"><b>{n}</b><span>San Tan Valley &middot; {ZIPOF[n]}</span></a>' for n, s in COMMUNITIES)
    area_cards = (f'<a class="area city" href="{href("/service-area/")}"><b>All of San Tan Valley</b><span>ZIP 85140, 85143 and 85142</span></a>'
                  f'<a class="area city" href="{href("/queen-creek-water-damage-restoration/")}"><b>Queen Creek, AZ</b><span>ZIP 85142 city page</span></a>') + area_cards
    names = [n for n, _ in COMMUNITIES] + ["Queen Creek", "Hunt Highway", "San Tan Heights", "Copper Basin"]
    marquee_inner = "".join(f"<span>{n}</span>" for n in names)
    areas = f'''<section class="sec"><div class="wrap"><div class="head rv"><span class="eyebrow">Areas we serve</span><h2 id="{hid('areas')}">San Tan Valley neighborhoods and nearby towns</h2>
<p>Crews serve the whole Town of San Tan Valley in northern Pinal County, plus Queen Creek. Tap your community to see the water problems common there.</p></div><div class="areas stagger">{area_cards}</div></div></section>
<div class="marquee paused" data-anim aria-hidden="true"><div class="track"><div>{marquee_inner}</div><div>{marquee_inner}</div></div></div>'''
    eeat_items = [("badge", "Restoration standards", "Water work follows the order in ANSI/IICRC S500, and mold work follows S520. Ask the technician for WRT and ASD certifications."),
                  ("shield", "Licence you can check", "Rebuild work such as drywall and flooring needs an Arizona ROC licence. Ask for the number and look it up on the ROC website."),
                  ("meter", "Drying you can see", "Moisture is read every day in the same spots, and the job ends only at the dry standard. You get the log for your insurer."),
                  ("doc", "Written before work", "You get a written estimate before work beyond emergency extraction, and you sign nothing you have not read.")]
    eeat_cards = "".join(f'<div class="tcard">{icon(i)}<h3>{t}</h3><p>{x}</p></div>' for i, t, x in eeat_items)
    eeat = f'''<section class="sec"><div class="wrap split"><div><div class="head rv l"><span class="eyebrow">Expertise and trust</span><h2 id="{hid('trust')}">Why San Tan Valley homeowners can trust the process</h2>
<p>No invented reviews, no borrowed badges. Here is what you can check for yourself before any work starts.</p></div><div class="cards stagger" style="grid-template-columns:repeat(auto-fill,minmax(230px,1fr))">{eeat_cards}</div></div>
<div class="frame tall rv r">{pic("az-home", sizes="(max-width: 860px) 100vw, 45vw")}</div></div></section>{reviews_block()}'''
    sa = BY["/service-area/"]
    landmarks = "".join(f'<span class="chip">{icon("pin")}{html.escape(x)}</span>' for x in sa.get("landmarks", []))
    jobs = "".join(f'<div class="job"><span class="lab">Example scenario</span><h3>{html.escape(t)}</h3><span class="where">{html.escape(w)}</span><p>{html.escape(x)}</p></div>' for w, t, x in sa.get("jobs", []))
    local = f'''<section class="sec sand"><div class="wrap"><div class="head rv"><span class="eyebrow">Local proof</span><h2 id="{hid('local-proof')}">Serving homes from Hunt Highway to Copper Basin</h2>
<p>Crews work near the Shops at Copper Basin, San Tan Mountain Regional Park, the AZ-24 corridor and every master-planned community in between.</p></div>
<div class="chips stagger" style="margin-bottom:30px">{landmarks}</div><div class="jobs stagger">{jobs}</div><p class="note">{html.escape(sa.get("jobs_note", ""))}</p></div></section>'''
    know_secs = ["Water categories and classes", "How long drying takes", "What water damage restoration costs in San Tan Valley", "Insurance claims", "How it works"]
    toc = []
    kb = md("\n".join(f"## {h}\n{secs[h]}" for h in know_secs), toc)
    know = prose_main(dict(p, kind="home", sources=p.get("sources")), kb, toc)
    faqs = faq_block(p["faqs"][:8], center=True, title="Water damage questions, answered", sub="Short answers to what San Tan Valley homeowners ask most.")
    blog = f'''<section class="sec"><div class="wrap"><div class="head rv"><span class="eyebrow">Guides</span><h2 id="{hid('guides')}">Homeowner guides for San Tan Valley</h2>
<p>Plain-English answers, written for slab homes, hard water and monsoon season.</p></div>{guide_cards(GUIDES[:3])}<p class="rv" style="margin-top:22px">{link("See all guides", "/guides/")}</p></div></section>'''
    gsrc = "/assets/vendor/gsap.min.js /assets/vendor/ScrollTrigger.min.js /assets/living.js" if MODE == "site" else ""
    living = S.living_water(PHONE, TEL, icon, href, gsrc)
    areas = S.areas_map("/", href, icon, PHONE, len(SERVICES))
    return hero + stats_html + living + services + process + problems + areas + eeat + local + know + faqs + blog + cta_band(title="Water damage won't wait. Neither should you.")


TEMPLATES = {"home": page_home, "service": page_service, "location": page_location, "guide": page_guide, "commercial": page_commercial}


def match_waves(main):
    """Colour the hero wave like the section under it (dark section -> dark wave)."""
    dark = WAVES.replace('#ffffff', '#04192b')
    return main.replace(WAVES + '</section><section class="sec dark"', dark + '</section><section class="sec dark"')


def render_main(p):
    S.HID = hid
    if p["path"] == "/faq/":
        return page_faq(p)
    if p["path"] == "/contact/":
        return page_contact(p)
    if p["path"] == "/about/":
        return page_about(p)
    if p["path"] == "/guides/":
        return page_guides_hub(p)
    return TEMPLATES.get(p["kind"], page_simple)(p)


CSS = (BUILD / "style.css").read_text() + "\n" + (BUILD / "extra.css").read_text() + "\n" + S.splash_css() + "\n"
JS = (BUILD / "site.js").read_text() + "\n" + (BUILD / "extra.js").read_text()
LIVING_JS = (BUILD / "living.js").read_text()
VENDOR = BUILD / "vendor"
def fonts_tags():
    base = "/assets/fonts/" if MODE == "site" else "fonts/"
    return "".join(f'<link rel="preload" href="{base}{f}" as="font" type="font/woff2" crossorigin>'
                   for f in ("inter-latin-400-normal.woff2", "fraunces-latin-700-normal.woff2"))


_UID = [0]
def uniq_svg_ids(doc):
    """Give every gradient id inside each inline <svg> a unique suffix, so repeated drawings never share ids."""
    def fix(m):
        svg = m.group(0)
        ids = re.findall(r'<(?:linearGradient|radialGradient|clipPath|mask|pattern|filter)[^>]*\sid="([^"]+)"', svg)
        if not ids:
            return svg
        _UID[0] += 1
        for i in ids:
            new = f"{i}-{_UID[0]}"
            svg = svg.replace(f'id="{i}"', f'id="{new}"').replace(f'url(#{i})', f'url(#{new})')
        return svg
    return re.sub(r'<svg\b.*?</svg>', fix, doc, flags=re.S)


def lcp_preload(p):
    name = "aerial-neighborhood" if p["path"] == "/" else p.get("img")
    if not name or name.startswith("svg:"):
        return ""
    w, _ = DIMS.get(name, (1400, 1000))
    sizes = "100vw" if p["path"] == "/" else "(max-width: 860px) 100vw, 45vw"
    return (f'<link rel="preload" as="image" href="{asset(name + ".webp")}" imagesrcset="{asset(name + "-sm.webp")} 720w, {asset(name + ".webp")} {w}w" '
            f'imagesizes="{sizes}" fetchpriority="high">')


def minify_css(css):
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    css = re.sub(r"\s*\n\s*", "", css)
    css = re.sub(r"\s*([{};,>])\s*", r"\1", css)
    return css.replace(";}", "}")


def gsap_tags(p):
    return ""  # GSAP now loads on demand when the Living Water section nears the screen (see extra.js)
    if p["path"] != "/":
        return ""
    return ('<script src="/assets/vendor/gsap.min.js" defer></script><script src="/assets/vendor/ScrollTrigger.min.js" defer></script>'
            '<script src="/assets/living.js" defer></script>')


def add_aurora(main):
    return main.replace('<section class="sec dark">', '<section class="sec dark aur paused" data-anim>' + S.aurora())


def page_doc(p):
    global CUR
    CUR = p["path"]
    canon = DOMAIN + p["path"]
    robots = '<meta name="robots" content="noindex">' if p.get("noindex") else ""
    ogimg = f'<meta property="og:image" content="{DOMAIN}/assets/img/{p["img"]}.webp">' if p.get("img") and not p["img"].startswith("svg:") else ""
    main = add_aurora(match_waves(render_main(p)))
    return f'''<!DOCTYPE html>
<html lang="en-US"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(p["title"])}</title>
<meta name="description" content="{html.escape(p["desc"])}">
<link rel="canonical" href="{canon}">{robots}
<meta property="og:type" content="website"><meta property="og:title" content="{html.escape(p["title"])}">
<meta property="og:description" content="{html.escape(p["desc"])}"><meta property="og:url" content="{canon}">{ogimg}
<meta property="og:site_name" content="{BRAND}"><meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#072c48">
<link rel="icon" href="/assets/logo.svg" type="image/svg+xml">
{fonts_tags()}{lcp_preload(p)}<link rel="stylesheet" href="/assets/style.css">
<script>document.documentElement.classList.add('js')</script>
<script type="application/ld+json">{schema(p)}</script>
</head><body>
<a class="skip" href="#content">Skip to content</a>
{nav()}
<main id="content">{main}</main>
{footer()}
<script src="/assets/site.js" defer></script>{gsap_tags(p)}
</body></html>'''


def preview_doc():
    global CUR
    secs = []
    for path in ORDER:
        p = BY[path]
        CUR = path
        secs.append(f'<div class="pg" id="pg-{hash_of(path)}" data-title="{html.escape(p["title"])}" hidden>{add_aurora(match_waves(render_main(p)))}</div>')
    CUR = "/"
    router = '''<script>{
const pages=[...document.querySelectorAll('.pg')];
function show(){let h=decodeURIComponent(location.hash.slice(1))||'home';let el=document.getElementById('pg-'+h),target=null;
 if(!el){target=document.getElementById(h);el=target&&target.closest('.pg')||document.getElementById('pg-home');}
 pages.forEach(x=>x.hidden=x!==el);document.title=el.dataset.title;
 if(target){requestAnimationFrame(()=>target.scrollIntoView())}else{window.scrollTo(0,0)}
 document.querySelectorAll('details.drop').forEach(d=>d.open=false);
 if(window.stvWatch)window.stvWatch(el);}
addEventListener('hashchange',show);show();
}</script>'''
    return f'''<!DOCTYPE html>
<html lang="en-US"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{BRAND} demo site</title>
<meta name="claude:search" content="Demo website for a San Tan Valley, Arizona water damage restoration referral service with photos, animations, service pages, area pages, cost and insurance guides and homeowner guides. Navy and aqua design with orange call buttons. Click through every page from the menu.">
{fonts_tags()}<style>{CSS.replace("/assets/fonts/", "fonts/")}</style><script>document.documentElement.classList.add('js');window.STV_PREVIEW=true</script></head><body>
<div class="demo-note">Demo preview. The phone number is a sample (555) number. Swap in your LeadSmart tracking number before going live.</div>
{nav()}<main id="content">{''.join(secs)}</main>{footer()}
<script>{JS}</script>{router}<script>{(VENDOR / "gsap.min.js").read_text()}</script><script>{(VENDOR / "ScrollTrigger.min.js").read_text()}</script><script>{LIVING_JS}</script></body></html>'''


PHP = r'''<?php
// Callback form handler for San Tan Water Restoration. Works on Hostinger and most PHP hosting.
// Change $to to the mailbox that should receive callback requests.
$to = '__TO__';
$site = '__BRAND__';
header('Content-Type: application/json; charset=utf-8');
if ($_SERVER['REQUEST_METHOD'] !== 'POST') { http_response_code(405); echo json_encode(['ok' => false, 'error' => 'Please use the form.']); exit; }
if (!empty($_POST['company'])) { echo json_encode(['ok' => true]); exit; } // spam trap
$clean = function ($k, $max = 500) { return trim(mb_substr(strip_tags((string)($_POST[$k] ?? '')), 0, $max)); };
$name = $clean('name', 100); $phone = $clean('phone', 30); $zip = $clean('zip', 10); $issue = $clean('issue', 80); $msg = $clean('message', 2000);
$consent = ($_POST['consent'] ?? '') === 'yes';
if ($name === '' || !preg_match('/^[0-9+().\-\s]{7,30}$/', $phone) || !preg_match('/^[0-9]{5}$/', $zip) || !$consent) {
  http_response_code(422); echo json_encode(['ok' => false, 'error' => 'Please fill in your name, a valid phone number and ZIP code, and tick the consent box.']); exit;
}
$body = "New callback request from the website\n\nName: $name\nPhone: $phone\nZIP: $zip\nIssue: $issue\nConsent to call or text: yes\n\nMessage:\n$msg\n\nSent: " . date('c') . "\nIP: " . ($_SERVER['REMOTE_ADDR'] ?? '');
$host = preg_replace('/[^a-z0-9.\-]/i', '', $_SERVER['HTTP_HOST'] ?? 'localhost');
$headers = "From: $site <no-reply@" . preg_replace('/^www\./', '', $host) . ">\r\nContent-Type: text/plain; charset=utf-8";
$sent = @mail($to, "Callback request: $issue ($zip)", $body, $headers);
if (!empty($_SERVER['HTTP_ACCEPT']) && strpos($_SERVER['HTTP_ACCEPT'], 'application/json') !== false) {
  echo json_encode($sent ? ['ok' => true] : ['ok' => false, 'error' => 'The message could not be sent. Please call us instead.']);
} else { header('Content-Type: text/html; charset=utf-8'); header('Location: /contact/?sent=' . ($sent ? '1' : '0')); }
'''


def main():
    global MODE
    site = ROOT / "site"
    if site.exists():
        shutil.rmtree(site)
    (site / "assets" / "img").mkdir(parents=True)
    MODE = "site"
    for p in PAGES:
        out = site / p["path"].strip("/") / "index.html" if p["path"] != "/" else site / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(uniq_svg_ids(page_doc(p)))
    nf = {"path": "/404/", "kind": "trust", "title": f"Page not found | {BRAND}", "desc": "This page does not exist.", "h1": "Page not found", "crumb": "Page not found",
          "noindex": True, "icon": "drop", "img": "floor-splash", "lead": f"The page you asked for is not here. If water is leaking right now, call {PHONE}.", "body": "## Where to go next\n[[services]]"}
    (site / "404.html").write_text(uniq_svg_ids(page_doc(nf)))
    for f in (BUILD / "img").glob("*.webp"):
        shutil.copy(f, site / "assets" / "img" / f.name)
    (site / "assets" / "style.css").write_text(minify_css(CSS))
    (site / "assets" / "site.js").write_text(JS)
    (site / "assets" / "living.js").write_text(LIVING_JS)
    shutil.copytree(VENDOR / "fonts", site / "assets" / "fonts")
    (site / "assets" / "vendor").mkdir()
    for f in ("gsap.min.js", "ScrollTrigger.min.js"):
        shutil.copy(VENDOR / f, site / "assets" / "vendor" / f)
    (site / "assets" / "logo.svg").write_text(LOGO.replace('class="logo-mark" ', 'xmlns="http://www.w3.org/2000/svg" ').replace(' aria-hidden="true"', ""))
    if False: (site / "contact.php").write_text(PHP.replace("__TO__", CFG["form_to_email"]).replace("__BRAND__", BRAND))
    urls = "".join(f"<url><loc>{DOMAIN}{p['path']}</loc><lastmod>{UPDATED}</lastmod></url>" for p in PAGES if not p.get("noindex"))
    (site / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
    bots = ["Googlebot", "Bingbot", "OAI-SearchBot", "GPTBot", "ChatGPT-User", "PerplexityBot", "ClaudeBot", "Claude-SearchBot", "Google-Extended", "Applebot"]
    (site / "robots.txt").write_text("".join(f"User-agent: {b}\nAllow: /\n\n" for b in bots) + f"User-agent: *\nAllow: /\n\nSitemap: {DOMAIN}/sitemap.xml\n")
    (site / "llms.txt").write_text(f"# {BRAND}\n\n> Water damage restoration help for homes in the Town of San Tan Valley, Pinal County, Arizona (ZIP 85140, 85143) and nearby Queen Creek (85142). Phone {PHONE}, answered {AVAIL}. Referral service that connects callers with independent local restoration companies.\n\n"
                                   + "\n".join(f"- [{p['h1']}]({DOMAIN}{p['path']}): {p['desc']}" for p in PAGES if not p.get("noindex")) + "\n")
    (site / ".htaccess").write_text("ErrorDocument 404 /404.html\nDirectoryIndex index.html index.php\nOptions -Indexes\n<IfModule mod_expires.c>\nExpiresActive On\nExpiresByType image/webp \"access plus 1 year\"\nExpiresByType font/woff2 \"access plus 1 year\"\nExpiresByType text/css \"access plus 1 month\"\nExpiresByType application/javascript \"access plus 1 month\"\n</IfModule>\n<IfModule mod_deflate.c>\nAddOutputFilterByType DEFLATE text/html text/css application/javascript image/svg+xml application/json\n</IfModule>\n")
    MODE = "preview"
    prev = ROOT / "preview"
    if prev.exists():
        shutil.rmtree(prev)
    (prev / "img").mkdir(parents=True)
    for f in (BUILD / "img").glob("*.webp"):
        shutil.copy(f, prev / "img" / f.name)
    shutil.copytree(VENDOR / "fonts", prev / "fonts")
    (prev / "index.html").write_text(uniq_svg_ids(preview_doc()))
    print(f"Built {len(PAGES)} pages.")
    if MISSING:
        print("Links to pages not built yet (shown as plain text):", sorted(MISSING))


if __name__ == "__main__":
    main()

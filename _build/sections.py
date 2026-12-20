"""Two premium animated sections (Dec 20, 2026):
1. living_water(): hand-built SVG scene where water flows through pipes, drips, ripples and splashes.
2. areas_map(current): stylised SVG map of the service areas with roads that draw in, pins, hover cards,
   area cards, a marquee and counters.
Positions come from OpenStreetMap (Nominatim search, Dec 20, 2026); roads are simplified.
No invented numbers: there is no measured response time, so cards say the arrival time is given on the call.
"""
import html

HID = lambda sid: sid  # set by build.py (page-prefixed ids in the preview)

# ------------------------------------------------------------------ Section 1: Living Water scene
_DROP = "M0 -14C6 -4 10 2 10 8A10 10 0 0 1 -10 8C-10 2 -6 -4 0 -14Z"
_STAR = "M0 -9L2.2 -2.2L9 0L2.2 2.2L0 9L-2.2 2.2L-9 0L-2.2 -2.2Z"
_SPLASH = [(-46, -34), (-22, -54), (4, -62), (27, -48), (50, -30)]
_SPARKS = [(176, 598, 0.0, 2.6), (488, 606, 0.9, 2.2), (240, 694, 1.7, 3.0), (430, 702, 0.4, 2.8),
           (128, 664, 1.3, 2.4), (540, 662, 2.1, 2.6), (92, 250, 0.7, 3.2), (520, 300, 1.9, 2.9)]


def living_water_svg():
    flows = [("M-10 150H400Q440 150 440 190", "0s", 8), ("M440 190V420", "-0.55s", 8),
             ("M414 448H362Q330 448 330 480V506", "-1.1s", 6)]
    core = "".join(f'<path class="lw-flow" d="{d}" stroke-width="{w}" style="animation-delay:{dl}"/>' for d, dl, w in flows)
    glow = "".join(f'<path class="lw-flow" d="{d}" stroke-width="{w + 10}" style="animation-delay:{dl}"/>' for d, dl, w in flows)
    rings_h = "".join(f'<rect x="{x}" y="122" width="20" height="56" rx="6" fill="url(#lwMetalV)"/>' for x in (130, 270))
    rings_v = "".join(f'<rect x="412" y="{y}" width="56" height="20" rx="6" fill="url(#lwMetalH)"/>' for y in (250, 345))
    splash = "".join(f'<circle class="lw-sp lw-sp{i}" cx="330" cy="640" r="3.6"/>' for i, (dx, dy) in enumerate(_SPLASH))
    ripples = "".join(f'<ellipse class="lw-rip" cx="330" cy="640" rx="46" ry="10" style="animation-delay:{0.912 + i * 0.15:.3f}s"/>' for i in range(3))
    sparks = "".join(f'<g transform="translate({x} {y})"><path class="lw-star" d="{_STAR}" style="animation-delay:{dl}s;animation-duration:{du}s"/></g>' for x, y, dl, du in _SPARKS)
    return f'''<svg class="lw-svg" viewBox="0 0 600 720" role="img" aria-labelledby="{HID('lw-title')} {HID('lw-desc')}">
<title id="{HID('lw-title')}">Water flowing through household pipes</title>
<desc id="{HID('lw-desc')}">An illustration of water moving through a pipe, out of a tap and dripping into a pool, with ripples and small splashes.</desc>
<defs>
<linearGradient id="lwBg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0b3c60"/><stop offset=".55" stop-color="#072c48"/><stop offset="1" stop-color="#04192b"/></linearGradient>
<radialGradient id="lwSun" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#62d5f7" stop-opacity=".55"/><stop offset="1" stop-color="#62d5f7" stop-opacity="0"/></radialGradient>
<linearGradient id="lwMetalH" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e9f1f6"/><stop offset=".35" stop-color="#a9bccb"/><stop offset=".6" stop-color="#6f8597"/><stop offset="1" stop-color="#c3d2dd"/></linearGradient>
<linearGradient id="lwMetalV" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#c3d2dd"/><stop offset=".4" stop-color="#eef5f9"/><stop offset=".65" stop-color="#8ea3b4"/><stop offset="1" stop-color="#5f7486"/></linearGradient>
<linearGradient id="lwMetalD" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#eef5f9"/><stop offset=".5" stop-color="#9fb3c3"/><stop offset="1" stop-color="#5f7486"/></linearGradient>
<linearGradient id="lwPool" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#62d5f7"/><stop offset="1" stop-color="#0b6fb0"/></linearGradient>
<filter id="lwShadow" x="-20%" y="-20%" width="140%" height="160%"><feDropShadow dx="0" dy="12" stdDeviation="10" flood-color="#000814" flood-opacity=".45"/></filter>
<filter id="lwBlur" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="5"/></filter>
<clipPath id="lwPoolClip"><ellipse cx="330" cy="648" rx="176" ry="36"/></clipPath>
<clipPath id="lwClip"><rect width="600" height="720" rx="36"/></clipPath>
</defs>
<g clip-path="url(#lwClip)">
<rect width="600" height="720" fill="url(#lwBg)"/>
<g class="lw-bg">
<circle cx="470" cy="110" r="120" fill="url(#lwSun)"/>
<circle cx="470" cy="110" r="34" fill="#62d5f7" opacity=".22"/>
<path d="M0 548C90 512 170 530 250 506S420 470 600 510V760H0Z" fill="#0b3c60" opacity=".75"/>
<path d="M0 600C120 570 230 590 330 572S500 556 600 580V760H0Z" fill="#0d4a73" opacity=".55"/>
<path d="M60 548v-38m0 14h-10m10-6h10" stroke="#0e5482" stroke-width="7" stroke-linecap="round" fill="none"/>
<path d="M536 520v-44m0 16h-11m11-8h11" stroke="#0e5482" stroke-width="8" stroke-linecap="round" fill="none"/>
</g>
<g class="lw-fg">
<ellipse cx="330" cy="652" rx="196" ry="44" fill="#04192b" opacity=".55"/>
<ellipse cx="330" cy="648" rx="176" ry="36" fill="url(#lwPool)" opacity=".9"/>
<g clip-path="url(#lwPoolClip)"><g class="lw-surface"><path d="M140 640q24-7 48 0t48 0 48 0 48 0 48 0 48 0 48 0 48 0 48 0" fill="none" stroke="#bff0ff" stroke-width="2.5" stroke-linecap="round" opacity=".7"/></g></g>
{ripples}
<g class="lw-pipes" filter="url(#lwShadow)">
<path d="M-10 150H400" stroke="url(#lwMetalH)" stroke-width="44" fill="none"/>
<path d="M400 150Q440 150 440 190" stroke="url(#lwMetalD)" stroke-width="44" fill="none"/>
<path d="M440 190V422" stroke="url(#lwMetalV)" stroke-width="44" fill="none"/>
{rings_h}{rings_v}
<rect x="384" y="122" width="20" height="56" rx="6" fill="url(#lwMetalV)"/>
<rect x="412" y="186" width="56" height="20" rx="6" fill="url(#lwMetalH)"/>
<path d="M414 448H362Q330 448 330 480V500" stroke="url(#lwMetalH)" stroke-width="28" fill="none"/>
<rect x="410" y="418" width="60" height="60" rx="12" fill="url(#lwMetalD)"/>
<rect x="468" y="440" width="34" height="14" rx="7" fill="url(#lwMetalH)"/>
<circle cx="510" cy="447" r="14" fill="#ff7433"/><circle cx="510" cy="447" r="5" fill="#ffd7c2"/>
<rect x="312" y="498" width="36" height="14" rx="5" fill="url(#lwMetalV)"/>
<path d="M-10 136H398" stroke="#fff" stroke-width="3" opacity=".35"/>
<path d="M428 196V420" stroke="#fff" stroke-width="3" opacity=".3"/>
</g>
<g class="lw-glow" filter="url(#lwBlur)">{glow}</g>
<g class="lw-core">{core}</g>
<g transform="translate(330 522)"><g class="lw-drop lw-d1"><path d="{_DROP}" fill="#9fe8ff"/><path d="M-3 0a3 4 0 0 1 3-4" stroke="#fff" stroke-width="2" fill="none" opacity=".8"/></g></g>
<g transform="translate(330 522)"><g class="lw-drop lw-d2"><path d="{_DROP}" fill="#9fe8ff"/><path d="M-3 0a3 4 0 0 1 3-4" stroke="#fff" stroke-width="2" fill="none" opacity=".8"/></g></g>
{splash}
{sparks}
</g>
</g>
</svg>'''


def living_water(phone, tel, icon, href, gsap_src=""):
    li = [(icon("drop"), "Standing water is pulled out first, before it wicks into walls and cabinets."),
          (icon("meter"), "Drying is checked with moisture readings every day until the home is dry."),
          (icon("clock"), "Mold can start on wet materials within 24 to 48 hours, according to the US EPA.")]
    items = "".join(f'<li class="ln" style="--i:{3 + k}">{ic}<span>{t}</span></li>' for k, (ic, t) in enumerate(li))
    text = (f'<span class="eyebrow dark ln" style="--i:0">Why water damage can\'t wait</span>'
            f'<h2 class="ln" style="--i:1" id="{HID('living-water')}">Water keeps moving. <span class="grad-text">So do we.</span></h2>'
            f'<p class="ln" style="--i:2">Water spreads under tile, into drywall and along concrete slabs long after a leak stops. Most San Tan Valley homes sit on a slab, so hidden water is common.</p>'
            f'<ul class="lw-list">{items}</ul>'
            f'<div class="ctas ln" style="--i:6"><a class="btn big" href="tel:{tel}">{icon("phone")} Call {phone}</a>'
            f'<a class="btn ghost" href="{href("#services")}">See all services</a></div>')
    return f'''<section class="sec dark aur lw-sec paused" data-anim{f' data-gsap="{gsap_src}"' if gsap_src else ""} aria-labelledby="{HID('living-water')}">{aurora()}
<div class="wrap lw-grid"><div class="lw-stage"><div class="lw-tilt">{living_water_svg()}</div></div>
<div class="lw-text">{text}</div></div></section>'''


def aurora():
    return '<div class="aurora" aria-hidden="true"><i></i><i></i><i></i></div>'


# ------------------------------------------------------------------ Section 2: Areas We Serve map
LON0, LON1, LAT0, LAT1 = -111.665, -111.490, 33.115, 33.268
W, H = 1000, 1040


def X(lon):
    return round((lon - LON0) / (LON1 - LON0) * W, 1)


def Y(lat):
    return round((LAT1 - lat) / (LAT1 - LAT0) * H, 1)


def _pts(points):
    return " ".join(f"{X(a)},{Y(b)}" for a, b in points)


# Simplified road lines (lon, lat), read off OpenStreetMap on Dec 20, 2026.
ROADS = [
    ("Hunt Hwy", [(-111.616, 33.201), (-111.6041, 33.1937), (-111.5968, 33.1886), (-111.5779, 33.1753), (-111.5700, 33.1705), (-111.5507, 33.1481), (-111.5357, 33.1294), (-111.522, 33.115)], (0.30, -34)),
    ("Gantzel Rd", [(-111.5634, 33.268), (-111.5634, 33.232), (-111.5653, 33.205), (-111.556, 33.188), (-111.546, 33.172), (-111.5439, 33.157), (-111.5435, 33.125)], (0.08, 90)),
    ("Ocotillo Rd", [(-111.665, 33.2491), (-111.490, 33.2491)], (0.04, 0)),
    ("Combs Rd", [(-111.600, 33.2213), (-111.490, 33.2213)], (0.04, 0)),
    ("Empire Blvd", [(-111.615, 33.2054), (-111.560, 33.2054)], (0.05, 0)),
    ("Skyline Dr", [(-111.598, 33.1908), (-111.552, 33.1908)], (0.30, 0)),
    ("Bella Vista Rd", [(-111.640, 33.1618), (-111.495, 33.1618)], (0.36, 0)),
    ("Magma Rd", [(-111.640, 33.1326), (-111.495, 33.1326)], (0.06, 0)),
    ("Gary Rd", [(-111.581, 33.215), (-111.581, 33.120)], (0.86, 90)),
    ("Schnepf Rd", [(-111.527, 33.268), (-111.527, 33.190)], (0.80, 90)),
]
WATER = [
    ("Queen Creek wash", [(-111.660, 33.2290), (-111.630, 33.2300), (-111.600, 33.2312), (-111.565, 33.2318), (-111.530, 33.2335), (-111.490, 33.2360)], (0.06, -12)),
    ("CAP canal", [(-111.5057, 33.268), (-111.5057, 33.205), (-111.496, 33.190)], (0.50, 90)),
]
PARK = [(-111.665, 33.188), (-111.640, 33.190), (-111.622, 33.182), (-111.610, 33.170), (-111.612, 33.150), (-111.626, 33.136), (-111.648, 33.128), (-111.665, 33.130)]

SVC = {
    "water": "/emergency-water-removal/", "burst": "/burst-pipe-water-damage/", "slab": "/slab-leak-water-damage/",
    "ceiling": "/ceiling-water-damage/", "flood": "/flood-cleanup/", "dry": "/structural-drying/",
}
# name, lon, lat, label side, url, landmarks, typical calls (from the area page copy)
AREAS = [
    ("Queen Creek", -111.634, 33.254, "r", "/queen-creek-water-damage-restoration/", ["Encanterra", "Ironwood Crossing", "Queen Creek wash"], "Appliance hose leaks, water heaters and monsoon runoff"),
    ("Castlegate", -111.5188, 33.2452, "l", "/service-area/#morning-sun-farms-castlegate-and-laredo-ranch", ["Villages at Castlegate", "Cottages at Castlegate"], "Supply line leaks, toilet overflows and water heaters"),
    ("Pecan Creek", -111.5551, 33.2366, "l", "/service-area/#pecan-creek-north-and-pecan-creek-south", ["Pecan Creek North", "Pecan Creek South", "Gantzel Road"], "Slab leaks and water running under tile"),
    ("Laredo Ranch", -111.5202, 33.2280, "t", "/service-area/#morning-sun-farms-castlegate-and-laredo-ranch", ["Schnepf Road", "Ocotillo Road"], "Supply line leaks, toilet overflows and water heaters"),
    ("Wales Ranch", -111.5374, 33.2240, "b", "/service-area/#wales-ranch-and-combs-ranch", ["Combs Ranch", "Combs Road", "Schnepf Road"], "Appliance hoses, plumbing fittings and AC condensate lines"),
    ("Circle Cross Ranch", -111.5741, 33.2008, "r", "/service-area/#circle-cross-ranch-and-skyline-ranch", ["Circle Cross Ranch park", "Empire Boulevard"], "Ceiling leaks from upstairs bathrooms and AC units"),
    ("Morning Sun Farms", -111.5883, 33.1974, "l", "/service-area/#morning-sun-farms-castlegate-and-laredo-ranch", ["Gary Road", "Skyline Drive"], "Supply line leaks, toilet overflows and water heaters"),
    ("Skyline Ranch", -111.5768, 33.1835, "r", "/service-area/#circle-cross-ranch-and-skyline-ranch", ["Skyline Ranch Marketplace", "Skyline Drive"], "Ceiling leaks from upstairs bathrooms and AC units"),
    ("San Tan Heights", -111.6009, 33.1802, "b", "/service-area/#san-tan-heights", ["San Tan Mountain Regional Park", "Pavilions at San Tan Heights"], "Monsoon runoff and storm flooding"),
    ("Bella Vista Farms", -111.5298, 33.1716, "l", "/service-area/#rancho-bella-vista-and-bella-vista-farms", ["Gateway", "Horizon", "Destiny"], "Garage water heaters and laundry room leaks"),
    ("Rancho Bella Vista", -111.5400, 33.1574, "r", "/service-area/#rancho-bella-vista-and-bella-vista-farms", ["Rancho Bella Vista South park", "Bella Vista Road"], "Garage water heaters and laundry room leaks"),
    ("Johnson Ranch", -111.5662, 33.1529, "l", "/service-area/#johnson-ranch", ["The Crossings", "Rosewalk", "Solera at Johnson Ranch"], "Water heater and supply hose leaks, burst pipes"),
    ("Copper Basin", -111.5260, 33.1362, "r", "/service-area/#copper-basin", ["The Village at Copper Basin", "Shops at Copper Basin"], "Slab leaks that reach several rooms"),
    ("Superstition Vistas", None, None, "L", "/service-area/#superstition-vistas", ["AZ-24 Gateway Freeway", "Toward the Superstition Mountains"], "Leaks in newer homes and storm water"),
]


def areas_count():
    return len(AREAS)


def _label(x, y, side, name):
    if side == "r":
        return f'<text x="{x + 20}" y="{y + 8}" class="am-lab">{html.escape(name)}</text>'
    if side == "l":
        return f'<text x="{x - 20}" y="{y + 8}" class="am-lab" text-anchor="end">{html.escape(name)}</text>'
    if side == "t":
        return f'<text x="{x}" y="{y - 24}" class="am-lab" text-anchor="middle">{html.escape(name)}</text>'
    if side == "L":
        return f'<text x="{x - 44}" y="{y + 8}" class="am-lab" text-anchor="end">{html.escape(name)}</text>'
    return f'<text x="{x}" y="{y + 42}" class="am-lab" text-anchor="middle">{html.escape(name)}</text>'


def slug(name):
    return name.lower().replace(" ", "-")


def areas_map(current_path, href, icon, phone, services_count, here_hash=None):
    """current_path decides which pins are 'here' (the page's own area)."""
    is_qc = "queen-creek" in current_path
    is_stv = current_path == "/service-area/"
    roads, names = [], []
    for i, (name, pts, (t, rot)) in enumerate(ROADS):
        cls = "am-road hwy" if name in ("Hunt Hwy", "Gantzel Rd") else "am-road"
        roads.append(f'<polyline class="{cls}" points="{_pts(pts)}" pathLength="1" style="--i:{i}"/>')
        # label near fraction t along the polyline
        a, b = pts[0], pts[-1]
        lx, ly = X(a[0] + (b[0] - a[0]) * t), Y(a[1] + (b[1] - a[1]) * t)
        if name == "Hunt Hwy":
            lx, ly, rot = X(-111.5885), Y(33.1846) - 12, 35
        if name == "Gantzel Rd":
            lx, ly = X(-111.5634) - 10, Y(33.262)
        if rot == 90:
            names.append(f'<text class="am-road-lab" x="{lx}" y="{ly}" transform="rotate(90 {lx} {ly})">{name}</text>')
        elif rot:
            names.append(f'<text class="am-road-lab" x="{lx}" y="{ly}" transform="rotate({rot} {lx} {ly})">{name}</text>')
        else:
            names.append(f'<text class="am-road-lab" x="{lx}" y="{ly - 9}">{name}</text>')
    water = []
    for name, pts, (t, rot) in WATER:
        water.append(f'<polyline class="am-water" points="{_pts(pts)}"/>')
        a, b = pts[0], pts[1]
        lx, ly = X(a[0] + (b[0] - a[0]) * t), Y(a[1] + (b[1] - a[1]) * t)
        if rot == 90:
            water.append(f'<text class="am-water-lab" x="{lx + 12}" y="{ly}" transform="rotate(90 {lx + 12} {ly})">{name}</text>')
        else:
            water.append(f'<text class="am-water-lab" x="{lx}" y="{ly + rot}">{name}</text>')
    park = f'<polygon class="am-park" points="{_pts(PARK)}"/><text class="am-park-lab" x="{X(-111.643)}" y="{Y(33.178)}" text-anchor="middle"><tspan x="{X(-111.643)}">San Tan Mountain</tspan><tspan x="{X(-111.643)}" dy="28">Regional Park</tspan></text>'

    pins, cards, chips, tips = [], [], [], []
    for i, (name, lon, lat, side, url, marks, calls) in enumerate(AREAS):
        if lon is None:
            x, y = 958, 62
        else:
            x, y = X(lon), Y(lat)
        here = (is_qc and name == "Queen Creek") or (is_stv and name != "Queen Creek")
        cls = "am-pin" + (" here" if here else "")
        sid = slug(name)
        aria = f"{name}: view water damage services"
        arrow = '<path class="am-arrow" d="M-26 -2l18-18M-22 -20h14v14" fill="none"/>' if lon is None else ""
        pins.append(f'<a class="{cls}" href="{href(url)}" data-area="{sid}" aria-label="{html.escape(aria)}" style="--i:{i};--px:{x}px;--py:{y}px">'
                    f'<g transform="translate({x} {y})"><g class="am-pinbody">{arrow}<circle class="am-pulse" r="10" style="animation-delay:{(i * 0.19) % 2.6:.2f}s"/>'
                    f'<circle class="am-dot" r="10"/></g></g>{_label(x, y, side, name)}</a>')
        tips.append(f'<div class="am-tip" data-tip="{sid}" hidden><b>{html.escape(name)}</b><span>Common calls: {html.escape(calls)}.</span>'
                    f'<span>Arrival time: given on the call.</span></div>')
        lm = "".join(f"<li>{html.escape(m)}</li>" for m in marks)
        cards.append(f'<a class="am-card{" here" if here else ""}" href="{href(url)}" data-area="{sid}"><span class="am-card-name">{icon("pin")}{html.escape(name)}</span>'
                     f'<ul>{lm}</ul><span class="am-more">View services</span></a>')
        chips.append(f"<span>{html.escape(name)}</span>")
    chips_html = "".join(chips)
    zips = 3
    stats = (f'<div class="am-stats">'
             f'<div class="am-stat"><b data-cnt="{len(AREAS)}">{len(AREAS)}</b><span>Areas covered</span></div>'
             f'<div class="am-stat"><b data-cnt="{services_count}">{services_count}</b><span>Services offered</span></div>'
             f'<div class="am-stat"><b data-cnt="{zips}">{zips}</b><span>ZIP codes: 85140, 85143, 85142</span></div></div>')
    town = (f'<text class="am-town{" here" if is_stv else ""}" x="{X(-111.553)}" y="{Y(33.212)}" text-anchor="middle">TOWN OF SAN TAN VALLEY</text>'
            f'<text class="am-town qc" x="{X(-111.640)}" y="{Y(33.262)}" text-anchor="middle">QUEEN CREEK</text>')
    svg = f'''<svg class="am-svg" viewBox="0 0 {W} {H}" role="group" aria-label="Map of San Tan Valley and Queen Creek service areas">
<rect class="am-land" x="0" y="0" width="{W}" height="{H}" rx="28"/>
<rect class="am-stv{" here" if is_stv else ""}" x="{X(-111.612)}" y="{Y(33.252)}" width="{X(-111.497) - X(-111.612)}" height="{Y(33.120) - Y(33.252)}" rx="40"/>
{park}{"".join(water)}<g class="am-roads">{"".join(roads)}</g><g class="am-road-labs">{"".join(names)}</g>{town}
<g class="am-pins">{"".join(pins)}</g></svg>'''
    intro = (f"Crews serve the Town of San Tan Valley and nearby Queen Creek: {len(AREAS)} areas across ZIP codes 85140, 85143 and 85142. "
             "Tap an area to see its page.")
    return f'''<section class="sec dark aur am-sec paused" data-anim aria-labelledby="{HID('areas-we-serve')}">{aurora()}<div class="wrap">
<div class="head center rv"><span class="eyebrow dark">Service areas</span><h2 id="{HID('areas-we-serve')}">Areas We Serve</h2><p>{intro}</p></div>
{stats}
<div class="am-mapwrap rv">{svg}{"".join(tips)}<p class="am-note">{icon("clock")} Arrival time is given on the call, based on the nearest available crew. Map based on &copy; OpenStreetMap contributors, simplified.</p></div>
<div class="am-cards">{"".join(cards)}</div></div>
<div class="am-marquee" aria-hidden="true"><div class="am-track"><div>{chips_html}</div><div>{chips_html}</div></div></div></section>'''


def splash_css():
    """One keyframe group per splash droplet."""
    out = []
    for i, (dx, dy) in enumerate(_SPLASH):
        out.append(f"@keyframes lwSp{i}{{0%{{transform:translate(0,0);opacity:0;animation-timing-function:cubic-bezier(.22,1,.36,1)}}"
                   f"4%{{opacity:1}}30%{{transform:translate({dx * .55:.1f}px,{dy}px);animation-timing-function:cubic-bezier(.55,0,1,.45)}}"
                   f"62%{{transform:translate({dx}px,10px);opacity:0}}100%{{transform:translate({dx}px,10px);opacity:0}}}}"
                   f".lw-sp{i}{{animation-name:lwSp{i}}}")
    return "".join(out)

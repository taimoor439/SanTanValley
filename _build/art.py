"""Inline SVG illustrations used where no photo fits (drying, slab leak, claims, service-area map)."""

DRYING = '''<svg viewBox="0 0 800 600" role="img" aria-label="Illustration of an air mover and a dehumidifier drying a wet wall, with a moisture meter reading">
<defs><linearGradient id="dw" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#5fc9ef"/><stop offset=".35" stop-color="#bfe9f8"/><stop offset=".36" stop-color="#f3ede4"/></linearGradient>
<linearGradient id="dbg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0b3c60"/><stop offset="1" stop-color="#04192b"/></linearGradient></defs>
<rect width="800" height="600" fill="url(#dbg)"/>
<rect x="60" y="70" width="680" height="380" rx="10" fill="url(#dw)"/>
<g stroke="#d9cdbd" stroke-width="2" opacity=".7"><path d="M60 180h680M60 290h680"/></g>
<rect x="60" y="420" width="680" height="30" fill="#e7dccd"/>
<rect x="0" y="450" width="800" height="150" fill="#c9b79f"/>
<g fill="none" stroke="#16b2e6" stroke-width="5" stroke-linecap="round" opacity=".85">
<path d="M330 360c40-30 80-30 120 0"><animate attributeName="opacity" values=".2;1;.2" dur="2.4s" repeatCount="indefinite"/></path>
<path d="M310 330c55-42 105-42 160 0"><animate attributeName="opacity" values=".2;1;.2" dur="2.4s" begin=".4s" repeatCount="indefinite"/></path>
<path d="M290 300c70-54 130-54 200 0"><animate attributeName="opacity" values=".2;1;.2" dur="2.4s" begin=".8s" repeatCount="indefinite"/></path></g>
<g transform="translate(120 360)"><ellipse cx="90" cy="150" rx="100" ry="14" fill="#000" opacity=".2"/>
<path d="M10 140 30 20h120l20 120z" fill="#072c48"/><circle cx="90" cy="78" r="46" fill="#0b6fb0"/>
<g transform="translate(90 78)"><g fill="#62d5f7"><path d="M0 0c0-26 8-38 18-38s10 20-18 38z"/><path d="M0 0c26 0 38 8 38 18s-20 10-38-18z"/><path d="M0 0c0 26-8 38-18 38s-10-20 18-38z"/><path d="M0 0c-26 0-38-8-38-18s20-10 38 18z"/><animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="1.2s" repeatCount="indefinite"/></g><circle r="8" fill="#fff"/></g></g>
<g transform="translate(560 330)"><ellipse cx="60" cy="180" rx="76" ry="12" fill="#000" opacity=".2"/>
<rect x="0" y="20" width="120" height="160" rx="16" fill="#f4f7f9" stroke="#072c48" stroke-width="5"/>
<g stroke="#072c48" stroke-width="4"><path d="M20 60h80M20 80h80M20 100h80M20 120h80"/></g>
<rect x="30" y="0" width="60" height="22" rx="7" fill="#072c48"/><circle cx="96" cy="150" r="9" fill="#15b98a"><animate attributeName="opacity" values="1;.3;1" dur="1.6s" repeatCount="indefinite"/></circle></g>
<g transform="translate(470 120)"><rect width="150" height="96" rx="16" fill="#fff" stroke="#16b2e6" stroke-width="4"/>
<text x="75" y="40" text-anchor="middle" font-family="Inter,Arial" font-size="18" fill="#4b5d6c">Moisture</text>
<text x="75" y="76" text-anchor="middle" font-family="Inter,Arial" font-weight="800" font-size="30" fill="#072c48">DRY<animate attributeName="opacity" values="0;1;1" dur="3s" repeatCount="indefinite"/></text></g>
</svg>'''

SLAB = '''<svg viewBox="0 0 800 600" role="img" aria-label="Cross-section illustration of a slab-on-grade home with a leaking water line under the floor">
<defs><linearGradient id="ssky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffb37a"/><stop offset="1" stop-color="#fde3c4"/></linearGradient>
<radialGradient id="leak" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#16b2e6" stop-opacity=".75"/><stop offset="1" stop-color="#16b2e6" stop-opacity="0"/></radialGradient></defs>
<rect width="800" height="600" fill="url(#ssky)"/>
<path d="M120 250 400 90l280 160z" fill="#c4512f"/><path d="M120 250 400 90l280 160" fill="none" stroke="#8f3a22" stroke-width="8" stroke-linejoin="round"/>
<rect x="150" y="250" width="500" height="190" fill="#f5e6cf"/>
<rect x="210" y="290" width="110" height="80" rx="6" fill="#7fc3e0" stroke="#fff" stroke-width="6"/>
<rect x="480" y="290" width="110" height="80" rx="6" fill="#7fc3e0" stroke="#fff" stroke-width="6"/>
<rect x="100" y="440" width="600" height="34" fill="#9aa4ab"/>
<rect x="0" y="474" width="800" height="126" fill="#b98f62"/>
<g fill="none" stroke="#7a5a3c" stroke-width="2" opacity=".5"><path d="M0 520h800M0 560h800"/></g>
<path d="M140 500h520" stroke="#d48b45" stroke-width="12" stroke-linecap="round"/>
<circle cx="430" cy="500" r="90" fill="url(#leak)"><animate attributeName="r" values="40;100;40" dur="3s" repeatCount="indefinite"/></circle>
<g fill="#16b2e6"><circle cx="430" cy="488" r="7"><animate attributeName="cy" values="494;470;494" dur="1.4s" repeatCount="indefinite"/></circle><circle cx="414" cy="492" r="5"><animate attributeName="cy" values="496;476;496" dur="1.7s" repeatCount="indefinite"/></circle><circle cx="446" cy="492" r="5"><animate attributeName="cy" values="496;474;496" dur="1.2s" repeatCount="indefinite"/></circle></g>
<g transform="translate(430 420)"><rect x="-70" y="-34" width="140" height="44" rx="12" fill="#04192b"/><text x="0" y="-5" text-anchor="middle" font-family="Inter,Arial" font-weight="700" font-size="18" fill="#fff">Slab leak</text></g>
<path d="M430 392v40" stroke="#04192b" stroke-width="3" stroke-dasharray="5 5"/>
</svg>'''

CLAIMS = '''<svg viewBox="0 0 800 600" role="img" aria-label="Illustration of an insurance claim checklist with a shield and a water drop">
<defs><linearGradient id="cbg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e8f7fd"/><stop offset="1" stop-color="#cdeefb"/></linearGradient></defs>
<rect width="800" height="600" fill="url(#cbg)"/>
<circle cx="640" cy="120" r="140" fill="#16b2e6" opacity=".12"/>
<g transform="translate(200 90)"><rect width="330" height="420" rx="26" fill="#fff" stroke="#072c48" stroke-width="6"/>
<rect x="105" y="-22" width="120" height="44" rx="12" fill="#072c48"/>
<g font-family="Inter,Arial" font-size="20" fill="#0e1d2b">
<g transform="translate(40 80)"><rect width="30" height="30" rx="8" fill="#15b98a"/><path d="m7 15 6 6 11-12" stroke="#fff" stroke-width="4" fill="none" stroke-linecap="round"/><text x="46" y="22">Photos and video</text></g>
<g transform="translate(40 150)"><rect width="30" height="30" rx="8" fill="#15b98a"/><path d="m7 15 6 6 11-12" stroke="#fff" stroke-width="4" fill="none" stroke-linecap="round"/><text x="46" y="22">Plumber's report</text></g>
<g transform="translate(40 220)"><rect width="30" height="30" rx="8" fill="#15b98a"/><path d="m7 15 6 6 11-12" stroke="#fff" stroke-width="4" fill="none" stroke-linecap="round"/><text x="46" y="22">Moisture logs</text></g>
<g transform="translate(40 290)"><rect width="30" height="30" rx="8" fill="#fff" stroke="#16b2e6" stroke-width="3"/><text x="46" y="22">Itemized estimate</text></g>
<g transform="translate(40 360)"><rect width="30" height="30" rx="8" fill="#fff" stroke="#16b2e6" stroke-width="3"/><text x="46" y="22">Contents list</text></g></g></g>
<g transform="translate(560 330)"><path d="M70 0 140 30v60c0 60-40 100-70 116C40 190 0 150 0 90V30z" fill="#072c48"/>
<path d="M70 50c18 24 30 40 30 56a30 30 0 0 1-60 0c0-16 12-32 30-56z" fill="#62d5f7"><animate attributeName="opacity" values=".6;1;.6" dur="2.4s" repeatCount="indefinite"/></path></g>
</svg>'''

MAP = '''<svg viewBox="0 0 800 500" role="img" aria-label="Map illustration of the San Tan Valley service area with ZIP codes 85140, 85143 and 85142 and nearby towns">
<rect width="800" height="500" fill="#e8f2ec"/>
<g fill="none" stroke="#fff" stroke-width="10" stroke-linecap="round"><path d="M40 300C220 290 420 330 760 300"/><path d="M500 0C520 140 540 300 560 500"/><path d="M0 120C200 150 360 130 800 160"/></g>
<g fill="none" stroke="#f6c76b" stroke-width="7" stroke-linecap="round"><path d="M40 300C220 290 420 330 760 300"/></g>
<path d="M60 360c60-80 120-120 170-110s70 70 30 120-150 60-200-10z" fill="#b9a58a" opacity=".55"/>
<path d="M300 130c90-30 260-20 330 40s40 210-60 250-230 20-280-60-80-200 10-230z" fill="#16b2e6" opacity=".18" stroke="#16b2e6" stroke-width="3" stroke-dasharray="8 8"/>
<g font-family="Inter,Arial" text-anchor="middle">
<g transform="translate(400 200)"><circle r="10" fill="#ff7433"><animate attributeName="r" values="10;16;10" dur="2s" repeatCount="indefinite"/></circle><text y="-20" font-size="22" font-weight="800" fill="#072c48">San Tan Valley</text></g>
<text x="400" y="260" font-size="16" font-weight="700" fill="#0b6fb0">85140</text>
<text x="470" y="360" font-size="16" font-weight="700" fill="#0b6fb0">85143</text>
<text x="290" y="120" font-size="16" font-weight="700" fill="#0b6fb0">85142</text>
<text x="230" y="80" font-size="15" fill="#4b5d6c">Queen Creek</text>
<text x="600" y="470" font-size="15" fill="#4b5d6c">Florence</text>
<text x="690" y="70" font-size="15" fill="#4b5d6c">Apache Junction</text>
<text x="150" y="410" font-size="14" fill="#4b5d6c">San Tan Mountains</text>
<text x="640" y="290" font-size="13" fill="#8a6a2a">Hunt Highway</text></g>
</svg>'''

ART = {"drying": DRYING, "slab": SLAB, "claims": CLAIMS, "map": MAP}

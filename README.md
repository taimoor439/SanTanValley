# San Tan Water Restoration: website (v2, premium rebuild)

Version 2 built Dec 20, 2026 from san-tan-valley-water-damage-plan.xlsx (Topical map tab, 26 launch pages)
plus the /guides/ hub, /privacy/, a shut-off valve guide and a 404 page = 29 pages.
Version 1 files are kept in _build/v1/ for reference.

## Folders
- site/        the real website. This is what you upload to your hosting.
- preview/     a one-file preview (all pages in one index.html, hash links) used for the private Claude preview. Do not upload it.
- config.json  brand, domain, phone, availability label, Google reviews.
- _build/      build.py (generator), style.css + extra.css, site.js + extra.js, living.js, sections.py (Living Water scene and Areas We Serve map),
               art.py (drawn SVG pictures), img/ (photos), vendor/ (GSAP, ScrollTrigger and the two fonts, self-hosted), content/*.py (all page copy).

## Publish on Hostinger (about 10 minutes)
1. Buy or point the domain in Hostinger and add it as a website (hPanel > Websites > Add website > Empty site / custom).
2. Open hPanel > Files > File Manager and go into public_html for that domain. Delete the default index.php or default.php if Hostinger put one there.
3. Upload everything INSIDE the site/ folder (not the folder itself) into public_html. The quickest way: zip the contents of site/, upload the zip, then right-click > Extract.
   Make sure the hidden file .htaccess is included (it sets the 404 page, caching and compression).
4. hPanel > Security > SSL: turn SSL on, then turn on Force HTTPS.
5. Open the site and click through a few pages. Links are root-relative, so the site must sit at the root of the domain, not in a subfolder.
6. Test the phone buttons on your own phone: every button dials the number in config.json.
7. Search Console and Bing Webmaster Tools: add the domain and submit https://YOUR-DOMAIN/sitemap.xml.

Any other host works too (Cloudflare Pages, Netlify): the site is plain HTML, CSS and JS with no forms and no PHP.
The site is call-only on purpose (rank and rent): there is no contact or callback form anywhere.

## Change the phone number (one place)
1. Edit config.json: "phone_display" (for example "(480) 123-4567") and "phone_e164" (for example "+14801234567").
2. Run: python3 _build/build.py
3. Upload site/ again (uploading everything is simplest).
Without Python: find and replace "(480) 555-0199" and "+14805550199" in every file in site/.

## Add real Google reviews later
The review sections stay hidden until real data is in config.json, so nothing fake ever shows.
- "google_rating" (for example 4.9), "google_review_count" (for example 23), "google_profile_url": shows a rating badge in the hero.
- "reviews": a list like {"name": "Maria G.", "location": "Johnson Ranch, San Tan Valley", "text": "...", "date": "2027-02"}.
  Copy real Google reviews only, word for word, with the reviewer's name as Google shows it.
Then run python3 _build/build.py and upload site/ again.

## Before going live
- Domain: set "domain" in config.json (used in canonical tags, schema, sitemap, robots.txt, llms.txt) and rebuild.
- Phone: swap in the LeadSmart tracking number. LeadSmart pays for calls, so the phone is the main button everywhere; form leads are not paid by LeadSmart.
- "availability": keep "24/7" only if your LeadSmart routing takes calls nights and weekends. Many buyers answer 8am to 5pm Central on weekdays. Otherwise change it (for example "Mon to Fri, 7am to 4pm") and rebuild.
- Privacy page says calls go through call tracking and may be recorded: match it to LeadSmart's publisher terms.
- Brand: no Arizona water damage company used "San Tan Water Restoration" on Dec 19. Check the domain and the Arizona Corporation Commission name search before you buy.
- Schema uses Organization + Service (no street address). Switch to LocalBusiness only with a real partner's real address.
- Add sameAs profile links in config.json "same_as" once Facebook, YouTube or LinkedIn pages exist.
- Job examples on the homepage and city pages are labelled "Example scenario". Replace them with real jobs (with the partner's permission) when you have them.

## Animated sections (Dec 20)
- Living Water scene (homepage, under the stats): hand-built SVG. Water flows through the pipes, drops fall every 2.4 s (two drops, 1.2 s apart),
  ripples and splashes fire when a drop lands, sparkles twinkle. GSAP + ScrollTrigger add parallax, a glow that brightens toward the middle of
  the screen and a mouse tilt of at most 6 degrees on desktop. GSAP loads only when the visitor scrolls near this section.
- Areas We Serve map (homepage, Service area page, Queen Creek page): roads draw in one by one (150 ms apart), then pins drop in with a small
  bounce. Hover or keyboard focus shows the area name, common calls and "Arrival time: given on the call"; the matching card below lights up.
  On the Queen Creek page its pin is orange with a yellow pulse; on the Service area page the San Tan Valley pins and town outline are highlighted.
- Pin positions come from OpenStreetMap searches on Dec 20, 2026 (Combs Ranch had no OSM entry, so it shares the Wales Ranch pin and card;
  Superstition Vistas is a northeast edge marker). Roads are simplified. Edit positions in _build/sections.py (AREAS, ROADS).
- No made-up numbers: the counters are areas covered (14), services offered (8) and ZIP codes (3). There is no measured response time, so the
  site says the arrival time is given on the call. If your LeadSmart buyer gives you a real average, it can be added later.
- Visitors with "reduce motion" turned on get a still version: no flowing, dripping, drifting or drawing.
- Fonts: Fraunces (headings) and Inter (body), self-hosted from site/assets/fonts. Licences: SIL Open Font License. GSAP 3.15: standard no-charge licence.

## Photos
All photos are from Unsplash under the Unsplash License (free for commercial use, no credit required). Credits are in _build/img/CREDITS.txt.
The drying, slab and map pictures are drawn SVGs (_build/art.py), so they cost nothing and load fast.

## Checks run on Dec 20, 2026 (after the animated sections)
- Lighthouse mobile, served with gzip like Hostinger: homepage 94, inner pages 94 to 99; accessibility, best practices and SEO 100.
  (Hostinger's own speed depends on the plan; .htaccess turns on gzip and long caching.)

## Earlier checks
- 29 pages, 1,882 internal links and every image and #anchor link resolve; no 404s.
- JSON-LD on every page parses; one h1 per page; no leftover template tokens.
- Every page loaded in Chromium at 1440 px and 390 px: no console errors, no failed requests, no sideways scrolling.
- Dec 20 changes: Sources heading and source links removed from every page, callback form removed everywhere (call buttons only), button added to every problem and service card linking to its service page.

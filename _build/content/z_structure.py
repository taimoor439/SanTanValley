"""Structured sections that follow the page formulas:
- Service pages: definition, problem -> solution, step-by-step, benefits, local relevance, pricing signals, FAQs.
- Location pages: local intro, why choose, landmarks and coverage, example local jobs, reviews (when real ones exist), city FAQs, links.
The builder merges EXTRA[path] into the page with the same path.
"slots" names body sections (by their ## heading) that move into a formula slot, so nothing is said twice.
"""
PAGES = []

EXTRA = {
"/emergency-water-removal/": {
 "img": "floor-splash", "kw": "water removal san tan valley az",
 "pitch": "Standing water pulled out of carpet, tile and laminate within hours, before it wicks into drywall, cabinets and the slab.",
 "slots": {"definition": "What emergency water removal is", "steps": "Steps on the first visit", "pricing": "Cost of water extraction"},
 "problems": [
  ("Water spreads under tile and baseboards within minutes.", "Extractors and squeegee wands pull it out of the floor, and moisture meters show where it went next."),
  ("Wet carpet pad holds gallons and starts to smell within a day.", "Weighted extraction presses water out of carpet and pad, and pad that cannot dry is lifted the same visit."),
  ("Drywall wicks water upward and swells.", "Baseboards come off so the wall can breathe, and drying equipment is set up before the crew leaves."),
 ],
 "benefits": [("Saves flooring", "Fast extraction is the difference between drying carpet in place and replacing it."), ("Stops mold early", "Removing liquid water in hours keeps materials out of the 24 to 48 hour mold window."), ("Shorter drying", "Every gallon pulled out by machine is a gallon the dehumidifiers do not have to remove."), ("Claim-ready records", "Photos and moisture readings from the first visit support your insurance claim.")],
 "local": "Crews handle emergency water removal across the Town of San Tan Valley, from Johnson Ranch and San Tan Heights in 85140 to Copper Basin, Rancho Bella Vista and Bella Vista Farms in 85143, and on into Queen Creek. Most homes here are slab-built with tile in wet areas and carpet in bedrooms, so the crew checks how far water ran under tile into the carpeted rooms next to it.",
 "pricing": ["Written estimate before work beyond emergency extraction", "Ask on the call about direct insurance billing", "National range: $4 to $6 per sq ft for clean water extraction and drying (HomeGuide, 2026)", "Arrival time given before the call ends"],
},
"/structural-drying/": {
 "img": "svg:drying", "kw": "water damage drying san tan valley",
 "pitch": "Air movers and LGR dehumidifiers run until walls, floors and cabinets read dry, so mold, odor and swelling never follow.",
 "slots": {"definition": "What structural drying means", "pricing": None},
 "problems": [
  ("Walls look dry but the drywall core is still wet.", "Moisture meters read inside materials every day, and drying continues until the readings match a dry wall."),
  ("Water is trapped under tile, vinyl plank and cabinets.", "Wall and cabinet drying systems push dry air into cavities and toe-kicks where room air never reaches."),
  ("Arizona heat speeds mold in closed, damp rooms.", "Dehumidifiers pull moisture out of the air so it cannot settle back into warm materials."),
 ],
 "steps": [("Map the moisture", "Thermal camera and meters show every wet wall, floor and cabinet."), ("Open the structure", "Baseboards come off and small holes are drilled where cavities need air."), ("Set the equipment", "Air movers, LGR dehumidifiers and cavity drying are placed for the room."), ("Read every day", "Readings are logged in the same spots and equipment is moved where needed."), ("Confirm the dry standard", "Equipment comes out only when wet materials read the same as dry ones.")],
 "benefits": [("No hidden moisture", "Daily readings prove the inside of the wall is dry, not just the paint."), ("Less tear-out", "Clean water drywall caught early can often dry in place."), ("Mold prevention", "Fast, measured drying keeps materials out of the mold window."), ("Insurance proof", "The drying log shows your adjuster what was wet and when it was dry.")],
 "local": "San Tan Valley homes have stucco exteriors, drywall interiors and concrete slab floors, and the median home was built in 2006. Drying works the same way in Johnson Ranch, Pecan Creek, Skyline Ranch, Copper Basin and every other community in 85140 and 85143, in July heat or a January cold snap.",
 "pricing": ["Equipment is billed per unit per day, so ask for the expected drying days", "Daily readings show why equipment stays", "Some policies reimburse the extra electricity, so keep your bill", "Written estimate before work starts"],
},
"/burst-pipe-water-damage/": {
 "img": "plumber-pipe", "kw": "burst pipe water damage san tan valley",
 "pitch": "Water stopped, extracted and dried after a burst supply line, failed fitting or hard water pinhole leak.",
 "slots": {"definition": None, "steps": "Cleanup steps", "pricing": "Cost range"},
 "definition": "Burst pipe water damage cleanup is the restoration work that follows a plumbing failure: a plumber repairs the pipe, and a restoration crew removes the water and dries the walls, floors, ceilings and cabinets it reached. In San Tan Valley the most common causes are worn supply hoses, failed fittings, high water pressure and pinhole leaks linked to very hard water.",
 "problems": [
  ("A supply line fails and releases water at full pressure.", "Close the main valve, then extraction starts within hours while the plumber makes the repair."),
  ("A pinhole leak sprays inside a wall for days before anyone notices.", "Thermal imaging and meters find the wet cavity, and the wall is opened only where it must be."),
  ("Water reaches the ceiling below an upstairs bathroom.", "The ceiling is drained safely, wet insulation is removed, and the cavity is dried before it is closed up."),
 ],
 "benefits": [("Damage stays small", "Drying within hours keeps a burst pipe from becoming a rebuild."), ("Sudden loss, clear claim", "Photos and logs help show the damage was sudden and accidental."), ("Walls opened only where needed", "Moisture mapping avoids cutting drywall that can be dried."), ("Root cause noted", "The crew records the failed part so you can stop it happening again.")],
 "local": "Pinhole leaks and failed hoses come up often in San Tan Valley because EPCOR's San Tan system lists water hardness of 15 to 18 grains per gallon. Crews cover burst pipe calls in Johnson Ranch, San Tan Heights, Pecan Creek, Copper Basin, Bella Vista Farms and every community in 85140 and 85143, plus Queen Creek.",
 "pricing": ["Burst pipe repair: $1,000 to $4,000 for typical jobs (HomeAdvisor, 2025)", "Sudden pipe bursts are usually covered by homeowners insurance, minus the deductible", "Written estimate for the water damage side", "Plumbing repair quoted separately by the plumber"],
},
"/slab-leak-water-damage/": {
 "img": "svg:slab", "kw": "slab leak repair san tan valley",
 "pitch": "Leak under the slab found by a plumber, then tile, carpet, baseboards and walls dried from below.",
 "slots": {"definition": None, "steps": "Drying floors and walls after the repair", "pricing": "Cost range"},
 "definition": "Slab leak water damage repair has two parts. A licensed plumber finds the leaking line under or inside the concrete slab with electronic leak detection and repairs it, and a restoration crew dries the concrete, flooring, baseboards and walls the water soaked from below. Warm floor spots, running water sounds and a sudden jump in the water bill are the usual signs.",
 "problems": [
  ("A hot water line leaks under tile and warms the floor.", "The plumber locates it electronically, so nobody breaks up the floor to look."),
  ("Water travels along the slab into carpeted bedrooms.", "Moisture mapping follows the water path, and carpet and pad are extracted before they sour."),
  ("Concrete holds water long after the leak is fixed.", "Dehumidifiers and drying mats run until the slab reaches the dry standard, often a week or more."),
 ],
 "benefits": [("No guesswork", "Electronic detection finds the leak before anything is cut."), ("Safe with post-tension slabs", "Cables are located before any cutting, as Phoenix-area builders require."), ("Floors saved where possible", "Vinyl plank can often be lifted, dried and reinstalled."), ("Two-part claim help", "Access and water damage are often covered even when the pipe repair is not.")],
 "local": "Most San Tan Valley tract homes sit on a concrete slab, and homes with copper lines under the slab are where these leaks show up most. Crews handle slab leak drying in Pecan Creek, Johnson Ranch, Rancho Bella Vista, Castlegate, Laredo Ranch and across 85140 and 85143.",
 "pricing": ["Plumber gives a written quote for spot repair, reroute or repipe", "Extraction and drying: $4 to $6 per sq ft for clean water (HomeGuide, 2026)", "Access and water damage often covered, pipe repair often not", "Ask how many drying days the slab is likely to need"],
},
"/ceiling-water-damage/": {
 "img": "ceiling-damage", "kw": "ceiling water damage repair san tan valley",
 "pitch": "Stained or sagging ceilings drained, dried and repaired, from attic AC overflows to monsoon roof leaks.",
 "slots": {"definition": None, "pricing": "Cost range"},
 "definition": "Ceiling and drywall water damage repair means finding why the ceiling is wet, stopping the source, drying the drywall, insulation and framing above it, then patching or replacing the damaged section and matching the texture. In San Tan Valley the usual sources are AC condensate lines in the attic, plumbing above the ceiling and monsoon rain under roof tiles.",
 "problems": [
  ("An attic AC condensate line clogs and drips through the ceiling.", "The source is stopped, the attic and insulation are dried, and the stain is sealed before paint."),
  ("A ceiling bulges with trapped water.", "The crew drains it with a small controlled hole, then removes and replaces only the failed section."),
  ("Monsoon rain gets under cracked roof tiles.", "Once the roof is repaired, the ceiling, insulation and framing are dried and checked for hidden moisture."),
 ],
 "steps": [("Make it safe", "Power to the light circuit is cut and a sagging ceiling is drained."), ("Find the source", "Attic, roof, plumbing and AC are checked to stop the water."), ("Dry above and below", "Insulation is removed or dried and the cavity gets airflow."), ("Repair and match", "Drywall is patched or replaced, texture matched, stain sealed and painted.")],
 "benefits": [("Safety first", "A sagging ceiling is drained before it can fall."), ("No ghost stains", "Stain-blocking primer stops the mark bleeding through new paint."), ("Texture matched", "Knockdown and orange-peel textures common here can be matched."), ("Attic checked", "Wet insulation is found before it feeds mold.")],
 "local": "Two-story homes in Circle Cross Ranch, Skyline Ranch and newer San Tan Valley communities often have bathrooms and attic air handlers above living space, so ceiling leaks are a common call in 85140 and 85143.",
 "pricing": ["Ceiling water damage repair: $450 to $1,600 (HomeAdvisor, 2025)", "Drywall: $1.50 to $3.50 per sq ft (HomeGuide, 2026)", "Texture and full-ceiling paint quoted separately", "Written estimate before repairs"],
},
"/sewage-cleanup/": {
 "img": "plumber-hands", "kw": "sewage cleanup san tan valley",
 "pitch": "Category 3 water removed with protective gear, contaminated materials taken out and every surface disinfected.",
 "slots": {"definition": "Why sewage water is Category 3", "steps": "Cleanup steps", "pricing": "Cost range"},
 "problems": [
  ("A main line backs up through a tub or floor drain.", "The plumber clears the line, then the crew contains the area and removes the sewage."),
  ("A toilet overflow soaks carpet and drywall.", "Porous materials the water touched are removed and bagged, and surfaces are disinfected."),
  ("A septic tank backs up into the house.", "The tank is pumped first, then cleanup and drying follow under containment."),
 ],
 "benefits": [("Health protection", "Containment and HEPA air scrubbers keep contamination out of clean rooms."), ("Done to standard", "Category 3 work follows the IICRC S500 approach."), ("Clear disposal list", "Photos and a list of removed items support your claim."), ("Ready to rebuild", "Moisture and cleanliness are checked before new materials go in.")],
 "local": "Much of San Tan Valley is on EPCOR's San Tan wastewater district, while some older and rural properties use septic systems. Crews handle sewer and septic backups across 85140 and 85143 and in Queen Creek.",
 "pricing": ["Category 3 extraction and drying: $9 to $12 per sq ft (HomeGuide, 2026)", "Sewer backup cover often needs a water backup endorsement", "Disposal and rebuild quoted separately", "Written estimate before tear-out"],
},
"/flood-cleanup/": {
 "img": "desert-storm", "kw": "flood cleanup san tan valley az",
 "pitch": "Monsoon runoff and storm leaks cleaned up, dried and documented, with straight answers on flood insurance.",
 "slots": {"definition": "Flood vs water damage, and why it matters for insurance", "steps": "Cleanup steps for storm water", "pricing": "Cost range"},
 "problems": [
  ("Runoff pushes under garage and patio doors.", "Water and mud are pumped and extracted, and soaked porous materials are removed."),
  ("Wind-driven rain gets under roof tiles.", "After the roof repair, the ceiling, insulation and walls are dried and checked."),
  ("Stucco-backed walls hide water.", "Meters and a thermal camera find moisture behind the finish before anything is closed up."),
 ],
 "benefits": [("Safe cleanup", "Storm runoff is treated as Category 3 water."), ("Hidden water found", "Walls are checked behind the stucco line."), ("Insurance clarity", "You learn early whether flood or storm cover applies."), ("Ready for next season", "Prep steps cut the risk before the next monsoon.")],
 "local": "Monsoon season runs June 15 to September 30. In San Tan Valley, hard desert ground sheds water fast, so runoff collects in washes, streets and low lots near the San Tan Mountains, and garage doors are the usual entry point.",
 "pricing": ["Category 3 extraction and drying: $9 to $12 per sq ft (HomeGuide, 2026)", "Ground-level flood needs a flood policy, per Arizona DIFI", "Roof storm damage is often covered by homeowners insurance", "Written estimate before tear-out"],
},
"/mold-after-water-damage/": {
 "img": "mold-wall", "kw": "mold remediation san tan valley az",
 "pitch": "Mold from a leak that was not dried in time, removed under containment, with the water source fixed first.",
 "slots": {"definition": "How fast mold grows after a leak", "steps": "Remediation steps", "pricing": "Cost range"},
 "problems": [
  ("A musty smell comes from a sink cabinet or closet.", "The hidden moisture source is found and fixed before any removal starts."),
  ("Dark spots spread along a baseboard after a leak.", "Moldy drywall is cut out under containment and the framing is cleaned and dried."),
  ("Mold comes back after it was painted over.", "Porous materials holding mold are removed, because paint only hides it."),
 ],
 "benefits": [("Source fixed first", "Remediation only lasts when the water problem is gone."), ("Contained work", "Negative air and HEPA filtration protect the rest of the home."), ("Standard-based", "Work follows the IICRC S520 mold remediation standard."), ("Proof of clearance", "Visual checks, and testing when needed, confirm the job is finished.")],
 "local": "Warm indoor temperatures in a San Tan Valley summer help mold grow on anything left wet. Crews handle water-caused mold across 85140 and 85143. If water is still leaking, the drying comes first.",
 "pricing": ["Mold remediation: $1,500 to $15,000+, or $15 to $30 per sq ft (HomeGuide, 2026)", "Mold inspection: $300 to $650 (HomeGuide, 2026)", "Mold from a covered water loss is often covered up to a limit", "Small, early jobs cost far less"],
},
"/water-damage-restoration-cost/": {"img": "az-home", "kw": "water damage restoration cost"},
"/water-damage-insurance-claims/": {"img": "svg:claims", "kw": "does homeowners insurance cover water damage"},
"/about/": {"img": "az-home", "kw": "san tan water restoration"},
"/contact/": {"img": "aerial-neighborhood", "kw": "san tan water restoration phone"},
"/faq/": {"img": "floor-splash", "kw": "water damage questions"},
"/privacy/": {"img": None, "kw": "privacy policy"},
"/guides/": {"img": "desert-rain", "kw": "water damage guides san tan valley"},
"/service-area/": {
 "img": "aerial-neighborhood", "kw": "water damage 85140",
 "why": [("One number for the whole town", "Call from any community in 85140 or 85143 and the call reaches a crew that covers your street."), ("Built for slab homes", "Crews here deal every week with water under tile, slab leaks and garage water heaters."), ("Hard water know-how", "Pinhole leaks and failed hoses tied to EPCOR's 15 to 18 grain water are a known pattern here."), ("Monsoon ready", "Storm runoff calls from June 15 to September 30 are handled as Category 3 water.")],
 "landmarks": ["Hunt Highway corridor", "Shops at Copper Basin", "San Tan Mountain Regional Park", "AZ-24 Gateway Freeway", "Circle Cross Ranch park", "Skyline Ranch park", "Gantzel Road", "Combs Road"],
 "jobs": [("Johnson Ranch, 85140", "Water heater leak in the garage", "A tank that has run on hard water for years starts leaking at the base overnight. Water spreads across the garage floor and wicks into the drywall shared with the laundry room. The crew extracts the water, pulls the baseboard, and dries the shared wall in about three days."),
          ("Copper Basin, 85143", "Supply hose burst under a kitchen sink", "A braided hose fails while the family is out. Water runs under the cabinets and tile into the dining room carpet. Extraction saves the carpet, the pad is replaced, and cabinet toe-kicks are opened for drying."),
          ("San Tan Heights, 85140", "Monsoon runoff at the garage door", "A late-August storm sends runoff under the garage door and into a bedroom next to it. The water is treated as Category 3, so carpet, pad and the lower drywall are removed and the room is disinfected and dried.")],
},
"/queen-creek-water-damage-restoration/": {
 "img": "desert-rain", "kw": "water damage restoration queen creek az",
 "why": [("Same crews, next door", "Crews working the San Tan Valley side also cover Queen Creek and ZIP 85142."), ("Answered on the first call", "Phones are answered and you get an arrival time before you hang up."), ("Newer-home experience", "PEX fittings, appliance hoses and attic AC lines are the usual sources in newer Queen Creek homes."), ("Insurance-ready records", "Photos and daily moisture logs are kept for your adjuster.")],
 "landmarks": ["Queen Creek Wash", "Encanterra", "Ironwood Crossing", "Banner Ironwood Medical Center area", "San Tan Mountain Regional Park", "ZIP 85142"],
 "jobs": [("Encanterra area, 85142", "Upstairs laundry leak", "A washing machine hose fails on the second floor and water comes through the family room ceiling. The ceiling is drained, wet insulation removed, and the drywall replaced after three days of drying."),
          ("Ironwood Crossing, 85142", "Slab leak under tile", "A warm spot in the kitchen floor turns out to be a hot water line under the slab. After the plumber's repair, drying mats and dehumidifiers dry the slab and the carpet in the next room."),
          ("Queen Creek, 85142", "Monsoon roof leak", "Wind-driven rain gets under slipped roof tiles. After the roofer's repair, the crew dries the attic insulation and the bedroom ceiling below.")],
},
}

for k, v in EXTRA.items():
    if "jobs" in v:
        v["jobs_note"] = "Example scenarios: these describe typical jobs in this area to show how the work goes. They are not records of specific completed jobs."

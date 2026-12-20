from a_home import SRC

ZIPS = ("zip-codes.com: San Tan Valley, AZ ZIP codes", "https://www.zip-codes.com/city/az-san-tan-valley.asp")
EPCOR_BUY = ("EPCOR USA completes Johnson Utilities acquisition (January 29, 2021)", "https://www.epcor.com/us/en/news/media-releases/2021-01-29-epcor-usa-completes-johnson-utilities-acquisition.html")
BALLOT = ("Ballotpedia: San Tan Valley Proposition 495, town incorporation (August 2025)", "https://ballotpedia.org/San_Tan_Valley,_Arizona,_Proposition_495,_Town_Incorporation_Initiative_(August_2025)")
HOMES = ("homes.com: San Tan Valley local guide", "https://www.homes.com/local-guide/san-tan-valley-az/")

STV_AREA = [
    {"@type": "City", "name": "San Tan Valley", "sameAs": "https://en.wikipedia.org/wiki/San_Tan_Valley,_Arizona"},
    {"@type": "PostalCode", "name": "85140"}, {"@type": "PostalCode", "name": "85143"}, {"@type": "PostalCode", "name": "85142"},
] + [{"@type": "Place", "name": n + ", San Tan Valley, AZ"} for n in (
    "Johnson Ranch", "Copper Basin", "Pecan Creek", "Rancho Bella Vista", "Bella Vista Farms", "Circle Cross Ranch",
    "Skyline Ranch", "San Tan Heights", "Morning Sun Farms", "Castlegate", "Laredo Ranch", "Wales Ranch", "Combs Ranch", "Superstition Vistas")]

QC_AREA = [
    {"@type": "City", "name": "Queen Creek", "sameAs": "https://en.wikipedia.org/wiki/Queen_Creek,_Arizona"},
    {"@type": "PostalCode", "name": "85142"},
    {"@type": "Place", "name": "Encanterra, Queen Creek, AZ"}, {"@type": "Place", "name": "Ironwood Crossing, Queen Creek, AZ"},
]

PAGES = [
{
"path": "/service-area/", "kind": "location", "icon": "pin",
"card": "Service area", "crumb": "Service area",
"blurb": "Every San Tan Valley community and ZIP code, with the water problems common there.",
"title": "San Tan Valley Neighborhoods & ZIP Codes We Serve | Water Damage",
"desc": "Water damage help across San Tan Valley, AZ: ZIP codes 85140, 85143 and 85142, and communities from Johnson Ranch and Copper Basin to San Tan Heights. Call {PHONE}.",
"h1": "San Tan Valley Neighborhoods and ZIP Codes We Serve",
"service_type": "Water damage restoration", "area": STV_AREA,
"lead": "Water damage crews serve the whole Town of San Tan Valley in northern Pinal County, Arizona: ZIP codes 85140 and 85143, the San Tan Valley side of 85142, and every master-planned community along Hunt Highway, Gantzel Road, Combs Road and the AZ-24 corridor. Call {PHONE} from any of them.",
"body": """
## ZIP codes we cover
| ZIP code | Part of town | Notes |
| 85140 | North and central San Tan Valley | Johnson Ranch, San Tan Heights, Pecan Creek and nearby communities |
| 85143 | South and east San Tan Valley | Copper Basin, Rancho Bella Vista, Bella Vista Farms and nearby communities |
| 85142 | Northwest edge | Shared with the Town of Queen Creek, see [Water Damage Restoration in Queen Creek, AZ](/queen-creek-water-damage-restoration/) |
| 85144 | Post office ZIP | No residential addresses |
San Tan Valley became Arizona's newest incorporated town after voters approved Proposition 495 on August 5, 2025. The town covers about 76 square miles and had 99,894 residents at the 2020 census.

## Water service in San Tan Valley
Most homes get water from **EPCOR**, which bought the former Johnson Utilities system in January 2021 and now runs it as its San Tan water and wastewater districts. Some homes near the Queen Creek border are on the **Town of Queen Creek** water system. EPCOR's 2025 water quality report for its San Tan system lists hardness of 15 to 18 grains per gallon, from groundwater, which is why pinhole leaks, water heater sediment and failing supply hoses come up so often here. Read [San Tan Valley Hard Water and Pinhole Leaks](/guides/hard-water-pinhole-leaks-san-tan-valley/).

## Communities we serve
Most San Tan Valley homes are master-planned tract homes built since 2000, with stucco walls, concrete or clay tile roofs, attached garages and concrete slab floors. The median home was built in 2006. Those features shape the water damage we see: slab leaks under tile, water heater leaks in garages, AC condensate overflows in attics and monsoon runoff at garage doors.
### Johnson Ranch
Central San Tan Valley, built around a golf course along Hunt Highway, with neighborhoods including The Crossings, Rosewalk, Stonegate, The Greens, The Links, Lakeview Gardens, Rodeo Ridge and the 55-plus Solera at Johnson Ranch. Homes here that are 20 years old or more are reaching the age when original water heaters and supply hoses tend to fail. See [Burst Pipe Water Damage Cleanup in San Tan Valley](/burst-pipe-water-damage/).
### Copper Basin
At the southern end of town, home to The Village at Copper Basin, the Shops at Copper Basin and EPCOR's Copper Basin Water Reclamation Facility. Homes here are typically 1,300 to 1,700 square feet on slab foundations, so one leak can reach several rooms quickly.
### Pecan Creek North and Pecan Creek South
Two neighboring communities in the north and central part of town. Single-story slab homes are common, so slab leaks and water running under tile into carpeted bedrooms are typical calls. See [Slab Leak Water Damage Repair in San Tan Valley](/slab-leak-water-damage/).
### Rancho Bella Vista and Bella Vista Farms
Large communities in the south and east, with Bella Vista Farms neighborhoods including Gateway, Horizon, Destiny, Signature and Meridian. Garage water heaters and laundry rooms next to living space are common sources of water damage.
### San Tan Heights
On the west side toward the San Tan Mountains and San Tan Mountain Regional Park. Homes near the mountain foothills can see fast storm runoff during monsoon season. See [Monsoon and Storm Flood Cleanup in San Tan Valley](/flood-cleanup/).
### Circle Cross Ranch and Skyline Ranch
Neighborhoods built around their community parks. Two-story homes here can have bathrooms and AC air handlers above living spaces, so ceiling leaks are a common call. See [Ceiling and Drywall Water Damage Repair in San Tan Valley](/ceiling-water-damage/).
### Morning Sun Farms, Castlegate and Laredo Ranch
Established neighborhoods with Villages and Cottages at Castlegate among them. Typical calls are supply line leaks, toilet overflows and water heater failures.
### Wales Ranch and Combs Ranch
Newer communities, including a Lennar development at Wales Ranch. Newer homes still get water damage from appliance hoses, plumbing fittings and AC condensate lines.
### Superstition Vistas
The northeast part of the area toward the Superstition Mountains, reached by the AZ-24 Gateway Freeway. Growing with new construction.
### Other communities
Archer Meadows, Wildera, Quail Ranch, The Preserve at San Tan, Promenade, Borgata, Sun Valley Farms, Ware Farms, Edgewood Estates, The Meadows, Ovation at Meridian and Cimarron Trails are covered too.

## Nearby towns
- **Queen Creek**, to the north and west: [Water Damage Restoration in Queen Creek, AZ](/queen-creek-water-damage-restoration/).
- **Florence**, to the south, including Magic Ranch.
- **Apache Junction**, Gilbert, Mesa and Chandler, to the north. Call {CALL} to check whether a crew covers your address.

[[callband]]
""",
"faqs": [
("Do you cover all of San Tan Valley?", "Yes. Crews serve every part of the Town of San Tan Valley, including ZIP codes 85140 and 85143 and the San Tan Valley side of 85142, from Johnson Ranch and San Tan Heights to Copper Basin and Superstition Vistas."),
("Is San Tan Valley a town now?", "Yes. Voters approved incorporation through Proposition 495 on August 5, 2025, and San Tan Valley became Arizona's newest town. Before that it was an unincorporated census-designated place in Pinal County."),
("Who provides water in San Tan Valley?", "Most homes are served by EPCOR, which bought the former Johnson Utilities system in 2021. Some homes near the Queen Creek border are served by the Town of Queen Creek water utility. Your water bill shows which one you have."),
("How hard is the water in San Tan Valley?", "EPCOR's 2025 water quality report for its San Tan system lists hardness of 15 to 18 grains per gallon, which is very hard water. It comes only from groundwater."),
("Do you serve Queen Creek and Florence?", "Queen Creek, yes. For Florence, Apache Junction and other nearby towns, call and the person who answers will check whether a crew covers your address."),
],
"related": ["/queen-creek-water-damage-restoration/", "/burst-pipe-water-damage/", "/slab-leak-water-damage/", "/guides/hard-water-pinhole-leaks-san-tan-valley/"],
"sources": [SRC["wiki"], BALLOT, ZIPS, EPCOR_BUY, SRC["epcor"], HOMES],
},
{
"path": "/queen-creek-water-damage-restoration/", "kind": "location", "icon": "pin",
"card": "Queen Creek", "crumb": "Queen Creek water damage",
"blurb": "Water removal and drying for Queen Creek homes, including 85142.",
"title": "Water Damage Restoration Queen Creek, AZ | {AVAIL} | {BRAND}",
"desc": "Water damage restoration in Queen Creek, AZ 85142: water removal, structural drying, burst pipes and slab leaks. Phones answered {AVAIL}. Call {PHONE}.",
"h1": "Water Damage Restoration in Queen Creek, AZ",
"service_type": "Water damage restoration", "area": QC_AREA,
"lead": "Water damage restoration in Queen Creek means getting the water stopped, extracted and dried out of floors, walls and cabinets before mold starts, usually within 24 to 48 hours. Crews that serve San Tan Valley also cover Queen Creek, including ZIP 85142 and communities such as Encanterra and Ironwood Crossing. Call {PHONE}.",
"body": """
## Water damage restoration in Queen Creek
Queen Creek sits just north and west of San Tan Valley and shares ZIP code 85142 with it. Restoration work here follows the same steps as anywhere: stop the water, map the moisture, extract, remove what cannot be saved, dry to the dry standard and rebuild. Services available in Queen Creek:
- [Emergency Water Removal and Extraction in San Tan Valley](/emergency-water-removal/), also offered across Queen Creek.
- [Structural Drying and Dehumidification in San Tan Valley](/structural-drying/), with daily moisture readings.
- [Burst Pipe Water Damage Cleanup in San Tan Valley](/burst-pipe-water-damage/) and slab leak water damage.
- Ceiling leaks, sewage and toilet overflows, monsoon flooding and mold after water damage.

## Local causes of water damage in Queen Creek
- **Water service.** The Town of Queen Creek runs its own water utility, and EPCOR also serves parts of the area. Arizona groundwater is hard, which wears water heaters, supply hoses and copper fittings.
- **Newer homes, newer problems.** Much of Queen Creek was built in the last two decades. Newer homes still flood from failed appliance hoses, PEX fittings, water heaters and AC condensate lines.
- **Monsoon runoff.** Washes such as Queen Creek Wash carry storm water during monsoon season, June 15 to September 30. Runoff that enters at ground level counts as flood for insurance purposes.
- **Larger homes and two-story plans.** Upstairs bathrooms, laundry rooms and attic air handlers mean leaks often show up first as ceiling stains.

## Neighborhoods
Crews cover Queen Creek ZIP code 85142, including communities such as Encanterra on the San Tan Valley border and Ironwood Crossing. Next door, the [San Tan Valley Neighborhoods and ZIP Codes We Serve](/service-area/) page lists every San Tan Valley community.

## Costs and insurance
National cost guides put the average water damage job at $3,833 (HomeAdvisor, 2025), with clean water extraction and drying at $4 to $6 per square foot (HomeGuide, 2026). Sudden events such as burst pipes are usually covered by homeowners insurance, while ground-level flooding is not. See [Water Damage Restoration Cost in San Tan Valley](/water-damage-restoration-cost/) and [Water Damage Insurance Claims in San Tan Valley](/water-damage-insurance-claims/), which apply equally in Queen Creek.

[[callband]]
""",
"faqs": [
("Do you provide water damage restoration in Queen Creek, AZ?", "Yes. Crews serving San Tan Valley also cover Queen Creek, including ZIP 85142 and communities such as Encanterra and Ironwood Crossing. Call and you get an arrival time for your address."),
("How fast can someone get to my Queen Creek home?", "It depends on where the nearest available crew is when you call. You are told the expected arrival time on the phone. Close your main water valve while you wait."),
("Is Queen Creek water hard?", "Arizona groundwater is generally hard, and hard water wears water heaters, supply lines and copper fittings. Your water provider's annual water quality report lists the hardness for your system."),
("Does homeowners insurance cover water damage in Queen Creek?", "Sudden and accidental damage, such as a burst pipe or failed supply line, is usually covered. Gradual leaks and flood water from outside usually are not. Arizona's Department of Insurance says flood needs a separate policy."),
("What should I do while I wait for the crew?", "Shut off the water at the main valve, switch off breakers for wet rooms if it is safe, move belongings off wet floors and take photos and video for your insurance claim."),
],
"related": ["/service-area/", "/emergency-water-removal/", "/burst-pipe-water-damage/", "/water-damage-insurance-claims/"],
"sources": [SRC["ha"], SRC["hg"], SRC["difi"], SRC["nws"]],
},
]

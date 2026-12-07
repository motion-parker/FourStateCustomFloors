"""Generate the five service pages for fourstatecustomfloors from one template.
Usage (from the repo root): python3 tools/build_services.py .
Edit the SERVICES data here and re-run; it overwrites each <slug>/index.html.

Copy rules (StoryBrand): the homeowner is the hero, we are the guide.
Say "we" in body copy. Name Tim only in the answer block (so search and AI
tools can tie the owner to the business). Keep the business name written out
in full: "Four State Custom Floors". Anything Tim has not confirmed stays in
[brackets] or is listed in docs/for-tim-to-confirm.md.
"""
import html, json, os, sys

REPO = sys.argv[1]
SITE = "https://www.fourstatecustomfloors.com"
UPDATED = "November 2026"
# Bump when styles.css or main.js changes (also in index.html) so phones fetch the new files
ASSET_VERSION = "20261117b"
GA_TAG = """  <!-- Google Analytics (GA4) -->
  <script async src="https://www.googletagmanager.com/gtag/js?id=G-JN1SCW7LQX"></script>
  <script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}gtag('js',new Date());gtag('config','G-JN1SCW7LQX');</script>
"""
STATES = ["Missouri", "Kansas", "Oklahoma", "Arkansas"]

SERVICES = [
  {
    "slug": "custom-tile-showers", "h1_accent": "showers", "nav": "Custom Tile Showers", "short": "Custom tile showers",
    "projects_sub": "Real showers we've built around the Four State area.",
    "case_study": [("projects/walk-in-shower-grove-ok/", "A walk-in shower in Grove, OK"), ("projects/tile-shower-and-bathroom-floor-joplin-mo/", "A shower and bathroom floor in Joplin, MO"), ("projects/three-bathrooms-rogers-ar/", "Three bathrooms in Rogers, AR")],
    "title": "Custom Tile Showers | Four State Custom Floors",
    "desc": "Walk-in showers and tub-to-shower conversions, $4,000 to $12,000, fully waterproofed with Schluter. Done in 7 to 14 working days. Call 417-825-8240.",
    "eyebrow": "Our specialty",
    "h1": "Custom tile showers in the Four State area.",
    "sub": "Get the shower you've been picturing, built by a tile setter with 28 years in the trade and waterproofed to stay dry for decades. No leaks, no surprises, no dust through the house.",
    "hero_ph": "Hero: finished custom shower, straight on",
    "answer": "Four State Custom Floors builds custom tile showers across Missouri, Kansas, Oklahoma and Arkansas. Most showers run $4,000 to $12,000 and take 7 to 14 working days, depending on the size and details.",
    "included_h": "What's included.",
    "included": [
      ("Dust-controlled demo", "Your old shower or tub comes out with the room sealed off from the rest of the house."),
      ("Waterproofing", "The Schluter waterproofing system goes on the walls and floor before any tile goes up."),
      ("Sloped pan and drain", "Water runs to the drain instead of sitting in the corners."),
      ("Tile install", "We plan the layout with you before the first cut."),
      ("Niches and benches", "Built in and waterproofed along with the rest of the shower."),
      ("Grout and cleanup", "You get your bathroom back clean and ready to use."),
    ],
    "options_h": "What your shower could look like.",
    "options_sub": "A few of the styles homeowners ask us for most.",
    "options": [
      ("Walk-in showers", "Easy to step into, with no tub to climb over."),
      ("Curbless showers", "Level with the bathroom floor, so there's nothing to trip on."),
      ("Tub-to-shower conversions", "Trade the tub you never use for a shower you'll use every day."),
      ("Niches and benches", "A place for your shampoo and a place to sit."),
      ("Tile patterns", "Mosaics, herringbone, stacked or offset layouts."),
      ("Drain styles", "Linear or square drains to match your tile."),
    ],
    "steps_h": "How your shower gets built.",
    "steps": [
      ("Send us a photo.", "Text or call with a picture of your current shower. We'll get back to you the same day."),
      ("Get a design and written quote.", "We measure, help you choose the layout and tile, and put the price in writing."),
      ("Demo and waterproofing.", "The old shower comes out, the room stays sealed off, and the waterproofing goes in."),
      ("Tile, grout and cleanup.", "The tile goes up, the grout goes in, and we clean up before we leave."),
    ],
    "steps_ph": "Tall: waterproofing going on before tile",
    "projects": ["Walk-in shower with niche and bench", "Curbless shower with linear drain", "Tub-to-shower conversion"],
    "faqs": [
      ("How much does a custom tile shower cost?", "Most custom tile showers we build across the Four State area run $4,000 to $12,000, with larger custom showers costing more. That includes the setting and Schluter waterproofing materials. Size, tile choice, niches, benches and glass drive the price. You get a written quote before any work starts."),
      ("How long does a tile shower take?", "Most showers take 7 to 14 working days, depending on the size and details of the shower. You get the schedule in writing with your quote."),
      ("What waterproofing system do you use?", "Every shower gets the Schluter waterproofing system behind the tile, so water stays away from the studs and subfloor."),
      ("Can you turn my tub into a walk-in shower?", "Yes. The tub comes out and a tile shower is built in its place. We can make minor adjustments to the drain, and a plumber moves any water lines."),
      ("Can I use my bathroom during the job?", "Not the shower being rebuilt. If you have another bathroom, plan to use it while the job is underway."),
      ("Do you install the glass?", "We can install over-the-counter shower doors. For custom glass, most homeowners hire a glass company once the tile is done."),
      ("Do I have to pick out and buy the tile?", "You pick out and buy the tile, so you get exactly the look you want. Our price covers the setting and Schluter waterproofing materials, and we're happy to help you choose."),
    ],
    "related": ["tile-flooring", "backsplashes", "dust-free-tile-removal"],
    "cta_h": "Ready for a shower you love walking into?",
    "cta_sub": "Send us a photo of the one you have now and we'll tell you what it takes.",
  },
  {
    "slug": "tile-flooring", "h1_accent": "floors", "nav": "Tile Floors", "short": "Tile floors",
    "projects_sub": "Real tile floors we've laid around the Four State area.",
    "case_study": [("projects/tile-floors-and-fireplace-neosho-mo/", "Floors and a fireplace in Neosho, MO"), ("projects/tile-shower-and-bathroom-floor-joplin-mo/", "A shower and bathroom floor in Joplin, MO"), ("projects/three-bathrooms-rogers-ar/", "Three bathrooms in Rogers, AR")],
    "title": "Tile Floor Installation | Four State Custom Floors",
    "desc": "Tile floors from $10 to $25 per sq ft, set over Schluter DITRA so they don't crack. Serving the Four State area for 28 years. Call 417-825-8240.",
    "eyebrow": "Tile floors",
    "h1": "Tile floors in the Four State area.",
    "sub": "A tile floor that looks great on day one and still looks great in year twenty. 28 years of setting tile taught us it all starts under the tile.",
    "hero_ph": "Hero: large format tile floor, wide shot",
    "answer": "Four State Custom Floors installs tile floors in kitchens, bathrooms and whole homes across Missouri, Kansas, Oklahoma and Arkansas. Most tile floors run $10 to $25 per square foot installed, with large format tile at the high end.",
    "included_h": "What's included.",
    "included": [
      ("Old floor removal", "Your old tile, vinyl or carpet comes out with dust control."),
      ("Subfloor prep", "We level and repair the floor so your tile sits flat."),
      ("Underlayment", "Schluter DITRA goes down under every tile floor to protect it from cracking."),
      ("Layout first", "We plan the layout so cuts land where you won't notice them."),
      ("Install and grout", "Even grout lines, sealed when the tile calls for it."),
      ("Transitions and cleanup", "Clean edges into the next room and a clean house when we leave."),
    ],
    "options_h": "Floors homeowners ask for.",
    "options_sub": "Every one starts with a flat, solid base. That's the part 28 years taught us never to rush.",
    "options": [
      ("Large format porcelain", "Bigger tiles and fewer grout lines for a clean look."),
      ("Wood-look tile", "The look of hardwood in rooms that get wet."),
      ("Patterned layouts", "Herringbone, chevron and offset patterns."),
      ("Bathroom floors", "Often done along with a new tile shower."),
      ("Kitchens and entries", "Hard-wearing floors for your busiest rooms."),
      ("Polished porcelain", "Glossy marble-look tile that makes a bathroom feel bigger and brighter."),
    ],
    "steps_h": "How your new floor goes in.",
    "steps": [
      ("Send us a photo.", "Text or call with a picture of the room and rough measurements if you have them."),
      ("Get a written quote.", "We check the subfloor, talk through tile and layout, and put the price in writing."),
      ("Tear-out and prep.", "Your old floor comes out with dust control and the subfloor gets prepped."),
      ("Tile, grout and cleanup.", "The tile goes down, the grout goes in, and we clean up before we leave."),
    ],
    "steps_ph": "Tall: large format tile being set",
    "projects": ["Large format porcelain kitchen floor", "Wood-look tile living room", "Herringbone bathroom floor"],
    "faqs": [
      ("How much does tile flooring cost?", "Most tile floors we install run $10 to $25 per square foot, with large format tile at the high end. That includes setting materials like thinset and Schluter DITRA. Tile choice, layout and subfloor repairs change the price. You get a written quote first."),
      ("How long does a tile floor take?", "It depends on the square footage, so there's no one-size answer. You get the schedule in writing with your quote, plus time for the grout to cure before heavy use."),
      ("Can you tile over my existing floor?", "Usually not. We check what's there first, because tiling over a bad floor is one of the main reasons tile cracks later."),
      ("Do you install heated floors?", "Yes. The heating goes in under the tile, so the floor is warm underfoot in bathrooms and showers."),
      ("Will large tiles be uneven?", "Not on a flat floor with the tile set right. We prep the subfloor first, then use a tile leveling system when the tile calls for it. Leveling clips help, but they can't fix a floor that wasn't prepped right."),
      ("Do you move appliances and toilets?", "Yes. We pull and reset toilets and move appliances as part of the job, so you don't have to line up anyone else."),
      ("Do I have to pick out and buy the tile?", "You pick out and buy the tile, so you get exactly the look you want. Our price covers the setting and Schluter waterproofing materials, and we're happy to help you choose."),
    ],
    "related": ["custom-tile-showers", "vinyl-plank-and-hardwood", "dust-free-tile-removal"],
    "cta_h": "Ready for a floor you never have to think about?",
    "cta_sub": "Send us a photo of the room and we'll tell you what it takes.",
  },
  {
    "slug": "backsplashes", "h1_accent": "backsplashes", "nav": "Backsplashes", "short": "Backsplashes",
    "projects_sub": "Real backsplashes we've installed around the Four State area.",
    "title": "Kitchen Backsplash Installation | Four State Custom Floors",
    "desc": "Kitchen backsplashes from $800 to $2,000, usually done in 2 days. Clean cuts, finished edges and a written quote up front. Call 417-825-8240.",
    "eyebrow": "Kitchen backsplashes",
    "h1": "Kitchen backsplashes in the Four State area.",
    "sub": "Finish your kitchen with a backsplash that looks like it was always meant to be there: straight lines, clean cuts and edges that look finished, set by hands with 28 years of experience.",
    "hero_ph": "Hero: kitchen backsplash, straight on",
    "answer": "Four State Custom Floors installs kitchen tile backsplashes across Missouri, Kansas, Oklahoma and Arkansas. Most backsplashes run $800 to $2,000 and usually take about 2 days.",
    "included_h": "What's included.",
    "included": [
      ("Counter and cabinet protection", "Everything gets covered before we start."),
      ("Old backsplash removal", "If you have one, it comes out with dust control."),
      ("Wall prep", "We patch and flatten the wall so your tile sits straight."),
      ("Clean cuts", "Around outlets, switches and windows."),
      ("Finished edges", "Clean trim or finished edges where the tile stops."),
      ("Grout, caulk and cleanup", "Your kitchen is cleaned up before we leave."),
    ],
    "options_h": "Backsplash styles.",
    "options_sub": "A few of the looks homeowners ask for most.",
    "options": [
      ("Subway tile", "Classic, clean and easy to live with, from glossy to stone-look."),
      ("Handmade-look tile", "Glossy tile with natural color variation and a hand-crafted look."),
      ("Mosaics", "Small tiles on sheets for a detailed look."),
      ("Full-height backsplash", "Tile from the counter to the ceiling or up to the hood."),
      ("Patterns and shapes", "Arabesque, diamond and other shaped tile that makes the wall stand out."),
      ("Range feature wall", "A standout section behind your stove."),
    ],
    "steps_h": "How your backsplash goes in.",
    "steps": [
      ("Send us a photo.", "Text or call with a picture of the wall and your counters."),
      ("Get a written quote.", "We measure, talk through tile and layout, and put the price in writing."),
      ("Install day.", "Your counters get covered, the tile goes up, and every outlet gets a clean cut."),
      ("Grout and cleanup.", "We grout, caulk and leave your kitchen clean."),
    ],
    "steps_ph": "Tall: backsplash detail around an outlet",
    "projects": ["Subway tile backsplash", "Full-height backsplash to the hood", "Herringbone backsplash"],
    "faqs": [
      ("How much does a backsplash cost?", "Most kitchen backsplashes we install run $800 to $2,000. The size of the wall, the tile and the number of outlets and windows change the price."),
      ("How long does a backsplash take?", "Usually about 2 days. Bigger or patterned jobs can take a little longer."),
      ("Do I need to clear off my counters?", "Yes, clear the counters along the wall being tiled. We cover them and your cabinets before we start."),
      ("What happens with the outlets?", "We cut clean around every outlet and switch so the covers sit right on the new tile."),
      ("Can you remove my old backsplash?", "Yes. The old tile comes out with dust control and the wall gets patched before the new tile goes up."),
      ("Do I have to pick out and buy the tile?", "You pick out and buy the tile, so you get exactly the look you want. Our price covers the setting and Schluter waterproofing materials, and we're happy to help you choose."),
    ],
    "related": ["custom-tile-showers", "tile-flooring", "vinyl-plank-and-hardwood"],
    "cta_h": "Ready to finish your kitchen?",
    "cta_sub": "Send us a photo of the wall and we'll get back to you with next steps.",
  },
  {
    "slug": "vinyl-plank-and-hardwood", "h1_accent": "floors", "nav": "LVP and Hardwood", "short": "LVP and hardwood",
    "projects_sub": "Real LVP and hardwood jobs from around the Four State area.",
    "title": "LVP and Hardwood Installation | Four State Custom Floors",
    "desc": "LVP from about $3 per sq ft and prefinished hardwood from $4 to $6, installed with baseboards and trim across the Four State area. Call 417-825-8240.",
    "eyebrow": "LVP and hardwood",
    "h1": "LVP and hardwood floors in the Four State area.",
    "sub": "New floors that lie flat, lock tight and don't bounce, gap or squeak. Same 28 years of care we put into every tile job.",
    "hero_ph": "Hero: LVP living room, wide shot",
    "answer": "Four State Custom Floors installs luxury vinyl plank (LVP) and hardwood floors across Missouri, Kansas, Oklahoma and Arkansas. LVP runs about $3 per square foot and prefinished hardwood $4 to $6 per square foot installed.",
    "included_h": "What's included.",
    "included": [
      ("Old floor removal", "Carpet, vinyl or tile comes out with dust control."),
      ("Subfloor prep", "We fix high and low spots so the floor lies flat."),
      ("Underlayment", "The right underlayment for your floor and subfloor."),
      ("Install", "Seams staggered so the room looks right."),
      ("Trim and transitions", "Baseboards and quarter round installed, plus clean edges at doorways and where your new floor meets tile."),
      ("Cleanup", "Scraps hauled off and your floor cleaned."),
    ],
    "options_h": "Floors homeowners ask for.",
    "options_sub": "Pick the look you want and how much water it needs to handle.",
    "options": [
      ("Whole-house LVP", "One floor through your main living areas."),
      ("LVP in kitchens and baths", "Water-resistant floors where you need them most."),
      ("Engineered hardwood", "Real wood on top with a stable core underneath."),
      ("Prefinished hardwood", "Real hardwood that arrives finished, so it's ready to walk on as soon as it's down."),
      ("Stairs", "Treads and risers covered in LVP to match the floors around them."),
      ("Transitions to tile", "Clean lines where your new floor meets tile."),
    ],
    "steps_h": "How your new floor goes in.",
    "steps": [
      ("Send us a photo.", "Text or call with pictures of the rooms and a rough square footage if you know it."),
      ("Get a written quote.", "We measure, check the subfloor and put the price in writing."),
      ("Tear-out and prep.", "Your old floor comes out and the subfloor gets flattened."),
      ("Install, trim and cleanup.", "The new floor goes down, the trim goes on, and we clean up before we leave."),
    ],
    "steps_ph": "Tall: LVP being installed",
    "projects": ["Whole-house LVP", "Engineered hardwood living room", "LVP kitchen and dining room"],
    "faqs": [
      ("Should I pick LVP or hardwood?", "LVP handles water, pets and kids better and usually costs less. Hardwood is real wood and can be refinished. We'll help you decide what fits each room."),
      ("Is LVP waterproof?", "Most LVP is water-resistant on the surface, but water can still get under it at the edges. That's why the install and transitions matter in kitchens and baths."),
      ("How long does it take?", "It depends on the square footage and how much subfloor prep is needed. You get the schedule in writing with your quote."),
      ("How much does it cost?", "LVP runs about $3 per square foot and prefinished hardwood $4 to $6 per square foot installed. Flooring, subfloor repairs and stairs change the price. You get a written quote first."),
      ("Do you move furniture?", "You move the small stuff, and we can move the furniture."),
      ("Do I buy the flooring?", "You buy the flooring, so you get exactly the look you want. Our price covers the install."),
    ],
    "related": ["tile-flooring", "dust-free-tile-removal", "custom-tile-showers"],
    "cta_h": "Ready for floors that feel solid underfoot?",
    "cta_sub": "Send us photos of the rooms and we'll get back to you with next steps.",
  },
  {
    "slug": "dust-free-tile-removal", "h1_accent": "without dust", "nav": "Dust-Controlled Removal", "short": "Dust-controlled removal",
    "projects_sub": "Real removal jobs from around the Four State area.",
    "title": "Dust-Controlled Tile Removal | Four State Custom Floors",
    "desc": "Old tile out for about $4 per sq ft, usually 1 to 2 days a room. Work area sealed off with HEPA dust control. Call 417-825-8240.",
    "eyebrow": "Dust-controlled removal",
    "h1": "Your old tile out, without dust through the house.",
    "sub": "We seal off the room so the dust stays where the work is, not on your furniture, vents and floors. Your house stays livable while the old tile comes out.",
    "hero_ph": "Hero: sealed-off room during tile removal",
    "answer": "Four State Custom Floors removes old tile floors, shower walls and backsplashes across Missouri, Kansas, Oklahoma and Arkansas. Most removals run about $4 per square foot. We seal off the work area, so the dust that normally covers a whole house stays in one room.",
    "included_h": "What's included.",
    "included": [
      ("Sealed work area", "The room gets closed off from the rest of your house."),
      ("Protected path", "We cover the floor from your door to the work area."),
      ("Dust control equipment", "HEPA-filtered vacuums and an air scrubber vented outside run the whole time."),
      ("Tile and adhesive removal", "Your old tile and what's holding it down come up."),
      ("Floor left ready", "The slab or subfloor is cleaned up and ready for what's next."),
      ("Haul-off and cleanup", "Debris is hauled away and the room is cleaned."),
    ],
    "options_h": "What we remove.",
    "options_sub": "Dust control on every one.",
    "options": [
      ("Tile floors", "Kitchens, bathrooms, entries and whole homes."),
      ("Shower walls and pans", "The first step toward a new tile shower."),
      ("Backsplashes", "Old tile off the wall without damaging your counters."),
      ("Mortar beds", "Thick mortar floors broken up and hauled out."),
      ("Tile on slab", "Removed and cleaned up, ready for new flooring."),
      ("Tile on wood subfloor", "Removed and checked for damage underneath."),
    ],
    "steps_h": "How dust-controlled removal works.",
    "steps": [
      ("Send us a photo.", "Text or call with a picture of the tile that needs to come out."),
      ("Get a written quote.", "We look at the floor or wall and put the price in writing."),
      ("Seal and remove.", "The room gets sealed off, dust control runs, and your old tile comes out."),
      ("Clean up.", "Debris is hauled away and the space is ready for your new floor or shower."),
    ],
    "steps_ph": "Tall: sealed-off room during removal",
    "projects": ["Kitchen tile floor removal", "Shower tear-out before rebuild", "Whole-house tile removal on slab"],
    "faqs": [
      ("Is it really dust-free?", "No removal is completely dust-free, which is why we call it dust-controlled. With the room sealed and HEPA vacuums and an air scrubber running, the dust stays in the work area instead of spreading through your house."),
      ("Can I stay home during removal?", "Yes. The work area is sealed off, so most homeowners stay home. It is loud while the tile is coming up."),
      ("How long does tile removal take?", "Most rooms take 1 to 2 days, depending on the floor and what's under it. Whole-house removal and thick mortar beds take longer."),
      ("Do you haul the old tile away?", "Yes. Debris is hauled off and the work area is cleaned before we leave."),
      ("Can you remove tile without installing new flooring?", "Yes. We'll take out the old tile even if you have someone else installing the new floor, or you're doing it yourself."),
      ("What does removal cost?", "Most removals run about $4 per square foot. Thick mortar beds and glued-down tile can cost more. You get a written quote first."),
    ],
    "related": ["tile-flooring", "custom-tile-showers", "vinyl-plank-and-hardwood"],
    "cta_h": "Ready to get the old tile out?",
    "cta_sub": "Send us a photo and we'll tell you what it takes.",
  },
]
BY_SLUG = {s["slug"]: s for s in SERVICES}
CARD_PH = {
  "custom-tile-showers": "Custom tile shower", "tile-flooring": "Tile floor",
  "backsplashes": "Backsplash", "vinyl-plank-and-hardwood": "LVP / hardwood",
  "dust-free-tile-removal": "Dust-controlled demo",
}
CARD_LINE = {
  "custom-tile-showers": "A walk-in shower or a tub-to-shower conversion, waterproofed so it lasts.",
  "tile-flooring": "Mosaic, porcelain, natural stone and large format tile, set flat and level.",
  "backsplashes": "Kitchen backsplashes with clean cuts around every outlet and edge.",
  "vinyl-plank-and-hardwood": "Vinyl plank and hardwood for the rest of your home, from the first row to the last cut.",
  "dust-free-tile-removal": "Your old tile comes out. The dust stays in that room.",
}

e = html.escape

# ---------- Real photos (see tools/photos.py) ----------
# Each entry: photo name, alt text, object-position. Anything not listed keeps its labeled placeholder.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from photos import img
import nav
PROJECT_TOWNS = {
  "Slate-look tile living room floor": "Neosho, MO",
  "LVP stairs and upstairs hallway": "Noel, MO",
  "Wood-look plank bedroom floor": "Grove, OK",
  "LVP kitchen floor": "Joplin, MO",
  "Subway tile shower with penny mosaic niche": "Noel, MO",
  "Marble-look shower with corner bench and niche": "Grove, OK",
  "Black hex mosaic shower floor": "Pineville, MO",
  "Travertine backsplash with butcher block counters": "Noel, MO",
  "Linear stone mosaic backsplash": "Grove, OK",
  "Marble-look subway backsplash": "Grove, OK",
  "River pebble stone floor": "Joplin, MO",
  "Hand-set floral mosaic medallion": "Grove, OK",
  "Subway tile shower with teak seat and grab bar": "Noel, MO",
  "Gray tile shower with niche and teak seat": "Noel, MO",
  "Hex mosaic tub surround with brass accents": "Rogers, AR",
}
CARD_IMG = {
  "custom-tile-showers": ("penny-tile-shower-floor-marble-look-walls", "Custom walk-in shower with a penny tile floor sloped to a square drain, marble-look wall tile and a tiled curb", "50% 22%"),
  "tile-flooring": ("hex-mosaic-bathroom-floor-walk-in-shower", "Bathroom floor in white and gray hex mosaic with brass accent tiles", "50% 75%"),
  "backsplashes": ("stone-subway-tile-kitchen-backsplash", "Stone subway tile backsplash behind a range", "50% 55%"),
  "dust-free-tile-removal": ("dust-control-containment-tile-removal", "Bathroom sealed off with plastic sheeting during tile removal", "50% 45%"),  "vinyl-plank-and-hardwood": ("gray-wood-look-lvp-floor-bedroom", "Gray wood-look vinyl plank floor with staggered seams across a bedroom", "50% 50%"),
}
PAGE_IMG = {
  "custom-tile-showers": {
    "hero": ("curbless-walk-in-shower-marble-subway-tile", "Curbless walk-in shower with marble subway tile walls and a hex mosaic floor", "50% 62%"),
    "steps": ("schluter-kerdi-waterproofing-before-tile", "Shower walls and floor covered in Schluter-KERDI waterproofing before tile", "60% 45%"),
    "Walk-in showers": ("stone-look-walk-in-shower-pebble-floor", "Walk-in shower with stone-look wall tile, a ledge, a niche and a river pebble floor", "50% 55%"),
    "Curbless showers": ("curbless-shower-skylight-penny-floor", "Curbless shower under a skylight with marble-look walls, a decorative band and a penny tile floor", "50% 60%"),
    "Tub-to-shower conversions": ("gray-tile-shower-niche-teak-seat", "Gray tile shower with a hex mosaic floor, niche and fold-down teak seat, built where a tub used to be", "50% 50%"),
    "Niches and benches": ("wood-look-tile-shower-bench-niche-stone-floor", "Dark wood-look tile shower with a built-in bench, a two-shelf niche and a stone mosaic floor", "50% 45%"),
    "Tile patterns": ("flower-mosaic-shower-floor", "Marble flower mosaic shower floor around a square drain", "50% 45%"),
    "Drain styles": ("shower-drain-penny-tile-floor", "Square shower drain set flush in a penny tile floor", "50% 45%"),
    "projects": [
      ("Subway tile shower with penny mosaic niche", "penny-mosaic-niche-glass-subway-shower", "Built-in niche with a penny mosaic back, a shelf and gold trim in a gray subway tile shower", "50% 45%"),
      ("Marble-look shower with corner bench and niche", "marble-look-shower-corner-bench-niche", "Marble-look shower with a tiled corner bench and a two-shelf niche", "50% 40%"),
      ("Hex mosaic tub surround with brass accents", "hex-mosaic-tub-surround-brass-accents", "Hex mosaic tub surround with brass accent tiles", "50% 50%"),
    ],
  },
  "tile-flooring": {
    "hero": ("hex-mosaic-bathroom-floor-walk-in-shower", "Bathroom floor in white and gray hex mosaic with brass accents", "50% 70%"),
    "steps": ("uncoupling-membrane-bathroom-floor-prep", "Uncoupling membrane down on a bathroom floor before tile, with the vanity covered in plastic", "50% 55%"),
    "Polished porcelain": ("polished-marble-look-porcelain-bathroom-floor", "Polished marble-look porcelain tile floor in a bathroom", "50% 60%"),
    "Wood-look tile": ("wood-look-tile-floor-master-bath-tub-shower", "Dark wood-look plank tile through a master bath with a freestanding tub and glass shower", "50% 75%"),
    "Patterned layouts": ("black-white-geometric-tile-bathroom-floor", "Black and white geometric pattern tile floor in a bathroom", "50% 50%"),
    "Bathroom floors": ("curbless-walk-in-shower-marble-subway-tile", "Hex mosaic bathroom floor running into a curbless shower", "50% 80%"),
    "Large format porcelain": ("marble-look-large-format-tile-hallway", "Large format marble-look porcelain tile in a bathroom hallway", "50% 55%"),
    "Kitchens and entries": ("gray-tile-entry-floor", "Gray stone-look tile in an offset pattern through an entry", "50% 60%"),
    "projects": [
      ("River pebble stone floor", "river-pebble-stone-floor", "River pebble stone floor", "50% 50%"),
      ("Black hex mosaic shower floor", "black-hex-mosaic-shower-floor-detail", "Black hex mosaic shower floor meeting the bathroom floor tile in a clean edge", "50% 60%"),
      ("Slate-look tile living room floor", "slate-look-tile-living-room-floor", "Rust and blue slate-look tile floor in a living room with a stacked stone fireplace", "50% 55%"),
    ],
  },
  "backsplashes": {
    "hero": ("stone-subway-tile-kitchen-backsplash", "Stone subway tile backsplash behind a range, between two windows", "50% 50%"),
    "steps": ("marble-basketweave-mosaic-backsplash-outlet", "Marble basketweave mosaic backsplash cut cleanly around an outlet", "50% 40%"),
    "Subway tile": ("stone-look-subway-backsplash-white-cabinets", "Stone-look subway tile backsplash under white cabinets", "50% 55%"),
    "Handmade-look tile": ("handmade-gray-subway-tile-cooktop-backsplash", "Glossy handmade-look gray subway tile behind a cooktop", "50% 40%"),
    "Mosaics": ("marble-basketweave-backsplash-pot-filler", "Marble basketweave mosaic backsplash behind a range with a pot filler", "50% 45%"),
    "Full-height backsplash": ("diamond-tile-full-height-backsplash-range-hood", "Diamond pattern tile running full height around a white range hood", "50% 35%"),
    "Patterns and shapes": ("black-arabesque-tile-backsplash", "Black arabesque tile backsplash with light grout lines", "50% 50%"),
    "Range feature wall": ("travertine-range-wall-mosaic-medallion", "Travertine backsplash with a mosaic medallion behind a range", "50% 55%"),
    "projects": [
      ("Travertine backsplash with butcher block counters", "travertine-versailles-backsplash-butcher-block", "Travertine tile backsplash in a mixed pattern above butcher block counters", "50% 55%"),
      ("Linear stone mosaic backsplash", "linear-stone-mosaic-backsplash-kitchen", "Linear stone mosaic backsplash wrapping a kitchen with alder cabinets", "50% 40%"),
      ("Marble-look subway backsplash", "navy-kitchen-marble-look-subway-backsplash", "Marble-look subway tile backsplash behind a range in a navy kitchen with LVP floors", "50% 45%"),
    ],
  },
  "vinyl-plank-and-hardwood": {
    "hero": ("gray-wood-look-lvp-floor-bedroom", "Gray wood-look vinyl plank floor with staggered seams across a bedroom", "50% 55%"),
    "steps": ("oak-look-lvp-floor-vanity-stacked-slate-wall", "Warm oak-look LVP floor installed around a bathroom vanity beside a stacked slate wall", "50% 60%"),
    "Transitions to tile": ("wood-look-tile-tub-deck-lvp-floor", "Wood-look tile tub surround meeting a wood-look LVP floor in a clean line", "50% 60%"),
    "Whole-house LVP": ("wood-look-plank-floor-bedroom", "Wood-look plank floor with long, staggered planks", "50% 75%"),
    "LVP in kitchens and baths": ("gray-lvp-kitchen-floor", "Gray wood-look LVP installed through a galley kitchen between oak cabinets", "50% 45%"),
    "Stairs": ("lvp-stairs-and-landing-top-view", "Staircase and landing covered in wood-look LVP, seen from above", "50% 45%"),
    "projects": [
      ("LVP stairs and upstairs hallway", "lvp-stairs-and-upstairs-hallway", "Staircase and upstairs hallway finished in matching wood-look LVP", "50% 60%"),
      ("Wood-look plank bedroom floor", "wood-look-plank-floor-bedroom", "Wood-look plank floor with long, staggered planks in a bedroom", "50% 60%"),
      ("LVP kitchen floor", "gray-lvp-kitchen-floor", "Gray wood-look LVP installed through a galley kitchen between oak cabinets", "50% 40%"),
    ],
  },
  "dust-free-tile-removal": {
    "hero": ("dust-control-containment-tile-removal", "Bathroom sealed off with plastic sheeting and an air scrubber running during tile removal", "50% 45%"),
    "steps": ("air-scrubber-vented-outside-during-demo", "Air scrubber with its exhaust duct vented out a sealed window during tile removal", "50% 55%"),
    "Tile floors": ("tile-removal-hepa-vacuums-living-room", "Living room tile floor coming up with HEPA vacuums running", "50% 60%"),
    "Mortar beds": ("old-flagstone-mortar-bed-under-tile", "Old flagstone and mortar bed uncovered under a tile floor during removal", "50% 50%"),
    "Tile on wood subfloor": ("floor-grinder-vacuum-wood-subfloor", "Floor grinder hooked to a dust vacuum, cleaning old adhesive off a wood subfloor", "50% 55%"),
    "Tile on slab": ("tile-removal-down-to-slab", "Old tile removed down to the slab, with a HEPA vacuum and plastic sealing the doorway", "50% 55%"),
  },
}

def box(cls, label, ph_text, photo=None, p="../", sizes="(min-width: 900px) 30vw, 100vw", eager=False):
  """A .ph box: real photo if given, otherwise the labeled grid placeholder."""
  classes = " ".join(c for c in [cls, "ph"] if c)
  if photo and photo[0]:
    name, alt, pos = photo
    return f'<div class="{classes} has-img">{img(name, alt, p, sizes, pos, eager)}</div>'
  return f'<div class="{classes}" role="img" aria-label="{e(label)}"><span>{e(ph_text)}</span></div>'


def header(p, current=None):
  return f'''  <a class="skip-link" href="#main">Skip to content</a>

  <!-- ===== Header ===== -->
  <header class="site-header">
    <div class="container header-inner">
      <a class="logo" href="{p}">
        <img src="{p}assets/four-state-logo.webp" alt="Four State Custom Floors" width="139" height="60">
      </a>

      <nav class="nav" aria-label="Main">
        <ul>
{nav.desktop_item(p, current)}
{nav.desktop_projects(p, current)}
          <li><a href="{p}#about">About</a></li>
          <li><a href="{p}#reviews">Reviews</a></li>
          <li><a href="{p}#faq">FAQ</a></li>
        </ul>
      </nav>

      <div class="header-actions">
        <a class="header-phone desk-only" href="tel:+14178258240">417-825-8240</a>
        <a class="btn btn--sm desk-only" href="{p}#estimate">Free Estimate</a>
        <details class="menu">
          <summary aria-label="Open menu"><i></i></summary>
          <div class="menu-panel">
            <nav aria-label="Mobile">
{nav.mobile_item(p, current)}
{nav.mobile_projects(p, current)}
              <a href="{p}#about">About</a>
              <a href="{p}#reviews">Reviews</a>
              <a href="{p}#faq">FAQ</a>
            </nav>
            <div class="menu-ctas">
              <a class="btn btn--block" href="{p}#estimate">Get a Free Estimate</a>
              <a class="btn btn--outline btn--block" href="tel:+14178258240">Call 417-825-8240</a>
            </div>
          </div>
        </details>
      </div>
    </div>
  </header>
'''

def footer(p):
  links = "\n".join(f'            <li><a href="{p}{s["slug"]}/">{s["nav"]}</a></li>' for s in SERVICES)
  return f'''  <!-- ===== Footer ===== -->
  <footer class="site-footer">
    <div class="container">
      <div class="footer-top">
        <div class="footer-brand">
          <a class="logo" href="{p}">
            <img src="{p}assets/four-state-logo.webp" alt="Four State Custom Floors" width="148" height="64" loading="lazy">
          </a>
          <address class="nap">
            Four State Custom Floors<br>
            Noel, MO<br>
            <a href="tel:+14178258240">417-825-8240</a>
          </address>
        </div>
        <nav class="footer-col" aria-label="Services">
          <h2>Services</h2>
          <ul>
{links}
          </ul>
        </nav>
        <nav class="footer-col" aria-label="Find us">
          <h2>Find us</h2>
          <ul>
            <li><a href="https://maps.app.goo.gl/QmneSirVp7D9XJJp6" target="_blank" rel="noopener">Google</a></li>
            <li><a href="https://www.facebook.com/fourstatecustomfloors" target="_blank" rel="noopener">Facebook</a></li>
            <li><a href="https://www.instagram.com/four_state_custom_floors" target="_blank" rel="noopener">Instagram</a></li>
          </ul>
        </nav>
      </div>
      <div class="footer-bottom fine">
        <span>© 2026 Four State Custom Floors. All rights reserved.</span>
        <span><a href="{p}privacy/">Privacy</a> · <a href="{p}terms/">Terms</a></span>
      </div>
    </div>
  </footer>

  <!-- ===== Mobile sticky bar ===== -->
  <div class="mobile-bar">
    <a class="btn btn--outline" href="tel:+14178258240">Call now</a>
    <a class="btn" href="{p}#estimate">Free Estimate</a>
  </div>

  <script src="{p}assets/main.js?v={ASSET_VERSION}" defer></script>
</body>
</html>
'''

def schema(s):
  url = f"{SITE}/{s['slug']}/"
  g = {
    "@context": "https://schema.org",
    "@graph": [
      {
        "@type": "Service",
        "name": s["nav"],
        "serviceType": s["nav"],
        "url": url,
        "description": s["answer"],
        "provider": {"@type": "HomeAndConstructionBusiness", "@id": f"{SITE}/#business", "name": "Four State Custom Floors", "telephone": "+1-417-825-8240"},
        "areaServed": [{"@type": "State", "name": st} for st in STATES],
      },
      {
        "@type": "BreadcrumbList",
        "itemListElement": [
          {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE}/"},
          {"@type": "ListItem", "position": 2, "name": s["nav"], "item": url},
        ],
      },
      {
        "@type": "FAQPage",
        "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in s["faqs"]],
      },
    ],
  }
  return json.dumps(g, indent=2, ensure_ascii=False)

def page(s):
  p = "../"
  inc = "\n".join(f'          <li><span class="check" aria-hidden="true">✓</span><div><h3>{e(t)}</h3><p>{e(d)}</p></div></li>' for t, d in s["included"])
  pi = PAGE_IMG.get(s["slug"], {})
  opt_list = [(t, d) for t, d in s["options"] if pi.get(t)]
  grid_cls = "grid grid--two" if len(opt_list) == 4 else "grid"
  opts = "\n".join(f'''          <article class="bento-card bento-third reveal">
            {box("", t, t, pi.get(t))}
            <div class="bento-text"><h3 class="h3">{e(t)}.</h3><p>{e(d)}</p></div>
          </article>''' for t, d in opt_list)
  steps = "\n".join(f'''            <li class="step">
              <span class="step-num" aria-hidden="true">{i}</span>
              <div>
                <h3>{e(t)}</h3>
                <p>{e(d)}</p>
              </div>
            </li>''' for i, (t, d) in enumerate(s["steps"], 1))
  proj_list = [x for x in (pi.get("projects") or []) if x[1]]
  projs = "\n".join(f'''          <article class="project reveal">
            {box("", t, "Project photo", (n, a, pos) if n else None)}
            <h3>{e(t)}</h3>
            <p class="caption">{e(PROJECT_TOWNS.get(t, "[Town, ST]"))}</p>
          </article>''' for t, n, a, pos in proj_list)
  cs = s.get("case_study") or []
  case_link = (f'''        <div class="cta-row reveal" style="margin-top:32px">
{"".join(f'          <a class="link-cta" href="{p}{u}">{e(t)}&nbsp;›</a>' + chr(10) for u, t in cs)}        </div>
''' if cs else "")
  projects_section = (f'''    <!-- ===== Projects ===== -->
    <section class="section" aria-labelledby="proj-h">
      <div class="container">
        <div class="section-head reveal">
          <h2 class="h2" id="proj-h">Recent work.</h2>
          <p class="subhead">{e(s["projects_sub"])}</p>
        </div>
        <div class="grid">
{projs}
        </div>
{case_link}      </div>
    </section>

''' if proj_list else "")
  faqs = "\n".join(f'''          <div class="faq-item">
            <h3>{e(q)}</h3>
            <p>{e(a)}</p>
          </div>''' for q, a in s["faqs"])
  rel = "\n".join(f'''          <a class="card-link svc reveal" href="{p}{r}/">
            {box("", BY_SLUG[r]['nav'], CARD_PH[r], CARD_IMG.get(r), sizes="(min-width: 900px) 30vw, 100vw")}
            <div class="card-body">
              <h3 class="h3">{e(BY_SLUG[r]['short'])}.</h3>
              <p>{e(CARD_LINE[r])}</p>
              <span class="more">Learn more ›</span>
            </div>
          </a>''' for r in s["related"])
  url = f"{SITE}/{s['slug']}/"
  return f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
{GA_TAG}  <title>{e(s["title"])}</title>
  <meta name="description" content="{e(s["desc"])}">
  <link rel="canonical" href="{url}">
  <link rel="icon" href="{p}favicon.ico" sizes="any">
  <link rel="icon" type="image/png" href="{p}assets/favicon-32.png">
  <link rel="apple-touch-icon" href="{p}assets/apple-touch-icon.png">
  <meta name="theme-color" content="#FFFFFF">

  <meta property="og:type" content="website">
  <meta property="og:title" content="{e(s["title"])}">
  <meta property="og:description" content="{e(s["desc"])}">
  <meta property="og:url" content="{url}">
  <meta property="og:site_name" content="Four State Custom Floors">
  <!-- Share image: this page's hero photo, cropped to 1200x630 (assets/share-<slug>.jpg) -->
  <meta property="og:image" content="{SITE}/assets/share-{s['slug']}.jpg">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="{e(PAGE_IMG[s['slug']]['hero'][1])}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:image" content="{SITE}/assets/share-{s['slug']}.jpg">

  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="{p}assets/styles.css?v={ASSET_VERSION}">

  <script type="application/ld+json">
{schema(s)}
  </script>
</head>
<body>
{header(p, s["slug"])}
  <main id="main">

    <!-- ===== Hero ===== -->
    <section class="hero page-hero">
      <div class="container">
        <nav class="crumbs" aria-label="Breadcrumb">
          <ol>
            <li><a href="{p}">Home</a></li>
            <li aria-current="page">{e(s["nav"])}</li>
          </ol>
        </nav>
        <p class="eyebrow">{e(s["eyebrow"])}</p>
        <h1 class="h1">{e(s["h1"]).replace(e(s["h1_accent"]), '<span class="accent">' + e(s["h1_accent"]) + '</span>', 1)}</h1>
        <p class="subhead">{e(s["sub"])}</p>
        <div class="cta-row">
          <a class="btn" href="{p}#estimate">Get a Free Estimate</a>
          <a class="link-cta" href="sms:+14178258240">Text us a photo&nbsp;›</a>
        </div>
        {box("hero-photo", s["nav"] + " by Four State Custom Floors", s["hero_ph"], pi.get("hero"), sizes="(min-width: 1240px) 1192px, 100vw", eager=True)}
      </div>
    </section>

    <!-- ===== Answer block ===== -->
    <section class="answer" aria-label="About this service">
      <div class="container">
        <p class="lead reveal">{e(s["answer"])}</p>
      </div>
    </section>

    <!-- ===== What's included ===== -->
    <section class="section band-soft" aria-labelledby="inc-h">
      <div class="container split split--top">
        <div class="faq-head reveal">
          <h2 class="h2 h2--split" id="inc-h">{e(s["included_h"])}</h2>
          <p class="subhead">The way we\'ve done it for 28 years: the owner on every job, a written quote and a full cleanup.</p>
        </div>
        <ul class="check-list reveal">
{inc}
        </ul>
      </div>
    </section>

    <!-- ===== Options ===== -->
    <section class="section" aria-labelledby="opt-h">
      <div class="container">
        <div class="section-head reveal">
          <h2 class="h2" id="opt-h">{e(s["options_h"])}</h2>
          <p class="subhead">{e(s["options_sub"])}</p>
        </div>
        <div class="{grid_cls}">
{opts}
        </div>
      </div>
    </section>

    <!-- ===== Process ===== -->
    <section class="section band-soft" aria-labelledby="proc-h">
      <div class="container split">
        <div class="split-text reveal">
          <h2 class="h2 h2--split" id="proc-h">{e(s["steps_h"])}</h2>
          <ol class="steps">
{steps}
          </ol>
          <p class="promise">Owner on every job · Written quote, no surprises · Dust control · Full cleanup</p>
        </div>
        <div class="split-media reveal">
          {box("steps-photo", s["steps_ph"], s["steps_ph"], pi.get("steps"), sizes="(min-width: 900px) 45vw, 100vw")}
        </div>
      </div>
    </section>

{projects_section}    <!-- ===== FAQ ===== -->
    <section class="section band-soft" id="faq">
      <div class="container split split--top">
        <div class="faq-head reveal">
          <h2 class="h2 h2--split">Questions, answered.</h2>
          <p class="subhead">Have a question that isn\'t here? Call <a class="link-cta" style="display:inline;font-size:inherit;white-space:nowrap" href="tel:+14178258240">417-825-8240</a> and talk it over.</p>
        </div>
        <div class="faq-list reveal">
{faqs}
        </div>
      </div>
    </section>

    <!-- ===== Related services ===== -->
    <section class="section" aria-labelledby="rel-h">
      <div class="container">
        <div class="section-head reveal">
          <h2 class="h2" id="rel-h">More for your home.</h2>
        </div>
        <div class="grid">
{rel}
        </div>
      </div>
    </section>

    <!-- ===== Final CTA ===== -->
    <section class="section band-soft final-cta">
      <div class="container">
        <div class="section-head reveal">
          <h2 class="h2">{e(s["cta_h"])}</h2>
          <p class="subhead">{e(s["cta_sub"])}</p>
        </div>
        <div class="cta-row reveal">
          <a class="btn" href="{p}#estimate">Get a Free Estimate</a>
          <a class="link-cta" href="tel:+14178258240">Call 417-825-8240&nbsp;›</a>
        </div>
      </div>
    </section>
  </main>

{footer(p)}'''

# One word or phrase per section heading in brand green (headings as written; matched after HTML escaping)
H2_ACCENT_ALL = {
  "What's included.": "included",
  "Recent work.": "Recent",
  "Questions, answered.": "Questions",
  "More for your home.": "home",
}
H2_ACCENT = {
  "custom-tile-showers": {"What your shower could look like.": "shower", "How your shower gets built.": "built", "Ready for a shower you love walking into?": "love"},
  "tile-flooring": {"Floors homeowners ask for.": "ask for", "How your new floor goes in.": "floor", "Ready for a floor you never have to think about?": "never"},
  "backsplashes": {"Backsplash styles.": "Backsplash", "How your backsplash goes in.": "backsplash", "Ready to finish your kitchen?": "finish"},
  "vinyl-plank-and-hardwood": {"Floors homeowners ask for.": "ask for", "How your new floor goes in.": "floor", "Ready for floors that feel solid underfoot?": "solid"},
  "dust-free-tile-removal": {"What we remove.": "remove", "How dust-controlled removal works.": "dust-controlled", "Ready to get the old tile out?": "out"},
}

def accent_h2s(html_text, slug):
  import re
  rules = {**H2_ACCENT_ALL, **H2_ACCENT.get(slug, {})}
  def rep(m):
    heading = m.group(2)
    for text, word in rules.items():
      if heading == e(text):
        w = e(word)
        # whole-word match so "out" doesn't hit inside another word
        return m.group(1) + re.sub(r'(?<![\w-])' + re.escape(w) + r'(?![\w-])', '<span class="accent">' + w + '</span>', heading, count=1) + m.group(3)
    return m.group(0)
  return re.sub(r'(<h2 class="h2[^"]*"[^>]*>)([^<]*)(</h2>)', rep, html_text)

for s in SERVICES:
  d = os.path.join(REPO, s["slug"])
  os.makedirs(d, exist_ok=True)
  with open(os.path.join(d, "index.html"), "w") as f:
    f.write(accent_h2s(page(s), s["slug"]))
  print("wrote", s["slug"])

# ---------- Project pages: one real job in one town ----------
# Each page tells the story of a single job from Tim's own photos and description.
# Only state what Tim said or what the photos show. No made-up customer quotes, prices or timelines.
PROJECTS = [
  {
    "slug": "walk-in-shower-grove-ok",
    "service": "custom-tile-showers",
    "town": "Grove", "state": "OK", "state_full": "Oklahoma", "county": "Delaware County",
    "name": "Walk-in tile shower in Grove, OK",
    "title": "Walk-In Tile Shower in Grove, OK | Four State Custom Floors",
    "desc": "A walk-in shower we built in Grove, Oklahoma: 2x4-foot marble-look wall tile, a penny tile floor with a linear drain and Schluter KERDI waterproofing.",
    "h1": "A walk-in tile shower in Grove, OK.", "h1_accent": "Grove, OK",
    "sub": "Big marble-look tile on the walls, penny tile on the floor and a linear drain, built from the waterproofing up just across the state line from our home base in Noel.",
    "answer": "In Grove, Oklahoma, Tim Schmit of Four State Custom Floors built this walk-in shower with 2-by-4-foot marble-look wall tile, a penny tile floor that slopes to a linear drain, two recessed niches and a tiled corner bench. The walls and floor were waterproofed with Schluter KERDI before any tile went on.",
    "facts": [
      ("Location", "Grove, Oklahoma, in Delaware County on Grand Lake."),
      ("Project", "Walk-in tile shower."),
      ("Wall tile", "2-by-4-foot marble-look tile on every wall."),
      ("Floor", "Penny round mosaic, sloped to the drain."),
      ("Drain", "A linear drain along the back wall."),
      ("Waterproofing", "Schluter KERDI on the walls and floor, under all the tile."),
      ("Storage", "Two recessed niches with penny tile backs, a shelf and metal edge trim."),
      ("Seating", "A tiled corner bench to match the walls."),
      ("Accent", "A column of diamond-set tile running up to a window in the shower wall."),
    ],
    "steps": [
      ("Waterproofing first.", "Before any tile, the walls and floor were covered in Schluter KERDI, a waterproof membrane, with the seams and corners sealed. It's the part you never see, and it's what keeps water out of the walls for years."),
      ("The floor.", "Penny round mosaic went down on the shower floor, sloped in one direction toward a linear drain that runs along the back wall."),
      ("The walls.", "2-by-4-foot marble-look tiles went up on every wall. Big tile means fewer grout lines to scrub, and it takes flat walls and careful setting to keep every edge even."),
      ("The details.", "Two recessed niches with penny tile backs and a shelf, finished with metal edge trim, a corner bench tiled to match, and a column of diamond-set tile on one wall."),
    ],
    "details": [
      ("Linear drain", "grove-penny-tile-shower-floor-linear-drain", "Penny tile shower floor sloping to a linear drain along the base of a marble-look tile wall", "50% 50%",
       "The drain runs along the back wall, so the floor slopes one way. The penny tile stays in one smooth, even plane with no dip in the middle."),
      ("Recessed niches", "grove-penny-tile-niche-with-shelf", "Recessed shower niche with a penny tile back, a white shelf and metal edge trim in a marble-look tile wall", "50% 50%",
       "Penny tile backs tie the niches to the floor. Metal trim finishes the edges, and a shelf splits each niche in two."),
      ("Corner bench", "grove-tiled-corner-bench", "Tiled corner bench in a marble-look tile shower", "50% 88%",
       "A spot to sit or prop a foot, tiled in the same marble-look tile as the walls."),
      ("Diamond accent", "grove-diamond-set-tile-accent-under-window", "Column of diamond-set marble-look tiles running up to a long window in the shower wall", "50% 40%",
       "One section of wall turns the same tile on its point. Every diamond has to line up with the tile around it and meet the window evenly."),
    ],
    "hero": ("grove-walk-in-shower-two-niches-linear-drain", "Walk-in shower in Grove, OK with large marble-look wall tile, two penny tile niches, a corner bench and a penny tile floor with a linear drain", "50% 30%"),
    "steps_img": ("grove-shower-schluter-kerdi-before-wall-tile", "Shower walls covered in orange Schluter KERDI waterproofing above a finished penny tile floor, before the wall tile went on", "50% 45%"),
    "faqs": [
      ("How much does a walk-in tile shower cost in Grove, OK?", "Most of our custom tile showers run $4,000 to $12,000, depending on size, tile and features like niches, benches and linear drains. You buy the tile, and the price includes setting and Schluter waterproofing materials. You get a written quote before any work starts."),
      ("Do you build showers in Grove, Oklahoma?", "Yes. Grove is just across the state line from our home base in Noel, Missouri, and we work across Delaware County and the Grand Lake area."),
      ("Why use a linear drain with a penny tile floor?", "A linear drain runs along one wall, so the floor slopes in one direction instead of down to a drain in the middle. That keeps small tiles like penny rounds in a smooth, even plane, and it works well in walk-in showers."),
      ("Can 2-by-4-foot tiles go on shower walls?", "Yes. Large tiles mean fewer grout lines to clean. They need flat walls and careful setting so every edge lines up, which is why the prep matters as much as the tile."),
      ("What waterproofing is behind this shower?", "Schluter KERDI, a waterproof membrane that goes on the walls and floor before any tile. We use it on every shower we build."),
    ],
    "cta_h": "Planning a shower near Grove?",
    "cta_sub": "Send us a photo of your bathroom. We text or call back the same day, and the estimate is free.",
  },
  {
    "slug": "tile-shower-and-bathroom-floor-joplin-mo",
    "service": "custom-tile-showers",
    "related": ["custom-tile-showers", "tile-flooring", "dust-free-tile-removal"],
    "town": "Joplin", "state": "MO", "state_full": "Missouri", "county": "Jasper County",
    "name": "Tile shower and bathroom floor in Joplin, MO",
    "title": "Tile Shower in Joplin, MO | Four State Custom Floors",
    "desc": "An old shower and bathroom floor in Joplin, MO, torn out and retiled: marble-look walls, a hex shower floor, Schluter KERDI and DITRA underneath.",
    "h1": "A new tile shower and bathroom floor in Joplin, MO.", "h1_accent": "Joplin, MO",
    "sub": "The old shower and floor tile came out. A new shower and a new floor went in, waterproofed and built from the subfloor up.",
    "answer": "In Joplin, Missouri, Tim Schmit of Four State Custom Floors tore out an old tile shower and bathroom floor and replaced both. The new shower has large marble-look wall tile, a hex mosaic floor sloped to a square drain, an angled curb and a tall two-shelf niche, all over Schluter KERDI waterproofing. The bathroom floor went down over Schluter DITRA so the tile won't crack.",
    "facts_sub": "Everything that went into this shower and floor, start to finish.",
    "details_sub": "What you see, and what's underneath it.",
    "facts": [
      ("Location", "Joplin, Missouri, in Jasper County."),
      ("Project", "A new tile shower and bathroom floor, replacing the old ones."),
      ("Demo", "The existing shower and bathroom floor tile were torn out first."),
      ("Shower walls", "Large rectangular marble-look tile, set in a staggered pattern."),
      ("Shower floor", "Hex mosaic, sloped to a square center drain."),
      ("Curb", "An angled curb, tiled to match, with metal edge trim."),
      ("Storage", "A tall recessed niche with a hex tile back and two shelves."),
      ("Bathroom floor", "Large rectangular marble-look tile to match the shower."),
      ("Waterproofing", "Schluter KERDI on the shower walls, niche, curb and floor."),
      ("Under the floor", "Schluter DITRA under the bathroom floor tile."),
    ],
    "steps": [
      ("Out with the old.", "The old shower and the old bathroom floor tile came out, down to what's underneath, so the new work starts on a clean, solid base."),
      ("Waterproofing the shower.", "Schluter KERDI went on the shower walls, the niche and the curb, with every seam and corner sealed, so water can't get into the walls."),
      ("The shower floor.", "Hex mosaic went down on the shower floor, sloped from every side to a square center drain."),
      ("DITRA on the bathroom floor.", "Before any floor tile, Schluter DITRA went down over the subfloor. It lets the subfloor move a little through the seasons without cracking the tile or grout above it."),
      ("Tile and finish.", "Marble-look tile went up on the shower walls and down on the bathroom floor, with metal trim on the curb and niche edges."),
    ],
    "details": [
      ("Tall niche", "joplin-tall-shower-niche-two-shelves-hex-back", "Tall recessed shower niche with a hex mosaic back, two shelves and white edge trim in marble-look wall tile", "50% 45%",
       "One tall niche with two shelves holds everything from shampoo to a razor. The hex tile back matches the shower floor."),
      ("Hex floor and drain", "joplin-hex-mosaic-shower-floor-square-drain", "Hex mosaic shower floor sloping to a square drain, inside an angled tiled curb", "50% 50%",
       "Small hex tiles follow the slope to a square drain in the middle, and they grip better underfoot than big tile."),
      ("DITRA underneath", "joplin-schluter-ditra-bathroom-floor-before-tile", "Orange Schluter DITRA membrane covering a bathroom floor before tile", "50% 50%",
       "The orange layer you'll never see again. It's what keeps a new tile floor from cracking."),
      ("The finished floor", "joplin-marble-look-bathroom-floor-tile", "Finished bathroom floor in large rectangular marble-look tile", "50% 60%",
       "Large marble-look tile across the bathroom floor, matching the shower walls."),
    ],
    "hero": ("joplin-tile-shower-angled-curb-niche-hex-floor", "Tile shower in Joplin, MO with marble-look wall tile, a tall niche, a hex mosaic floor and an angled tiled curb", "50% 55%"),
    "steps_img": ("joplin-shower-kerdi-hex-floor-ditra-bathroom-floor", "Shower walls covered in Schluter KERDI above a finished hex shower floor, with Schluter DITRA on the bathroom floor", "50% 50%"),
    "faqs": [
      ("How much does a new tile shower and bathroom floor cost in Joplin, MO?", "Most of our custom tile showers run $4,000 to $12,000. Tile floors run $10 to $25 per square foot, and removing old tile is about $4 per square foot. You buy the tile, and our price includes setting and Schluter materials. You get a written quote before any work starts."),
      ("Do you tear out the old shower and floor tile?", "Yes. We remove the old tile with the work area sealed off and dust control running, so the rest of your house stays clean. Removal usually takes 1 to 2 days per room."),
      ("What is Schluter DITRA?", "DITRA is an orange membrane that goes between the subfloor and the tile. It lets the subfloor move a little through the seasons without cracking the tile or grout. We use it under every tile floor."),
      ("Can you do the shower and the bathroom floor in one job?", "Yes, and it's often the best way to do it. The tile can match, the transitions line up, and you only have one project instead of two. Showers usually take 7 to 14 working days."),
      ("Do you work in Joplin?", "Yes. We work across Joplin and the rest of Jasper County, along with the whole Four State area."),
    ],
    "cta_h": "Ready to redo your shower and floor in Joplin?",
    "cta_sub": "Send us a photo of your bathroom. We text or call back the same day, and the estimate is free.",
  },
  {
    "slug": "three-bathrooms-rogers-ar",
    "service": "custom-tile-showers",
    "related": ["custom-tile-showers", "tile-flooring", "backsplashes"],
    "town": "Rogers", "state": "AR", "state_full": "Arkansas", "county": "Benton County",
    "name": "Three tiled bathrooms in Rogers, AR",
    "title": "Bathroom Tile in Rogers, AR | Four State Custom Floors",
    "desc": "Three bathrooms in one Rogers, Arkansas home: two walk-in showers, a tile tub surround, new tile floors and a curved wall in 1x12-inch marble.",
    "h1": "Three tiled bathrooms in Rogers, AR.", "h1_accent": "Rogers, AR",
    "sub": "Two walk-in showers, a tub and shower, tile floors in all three rooms and a curved wall covered in black and white marble.",
    "answer": "In Rogers, Arkansas, Tim Schmit of Four State Custom Floors tiled three bathrooms in one home: two walk-in showers, a tub and shower combination, and new tile floors in all three rooms. The standout is a curved bathroom wall covered in 1-by-12-inch marble, set in black and white bands that follow the radius.",
    "facts_sub": "Everything that went into this home's three bathrooms.",
    "details_sub": "A closer look at each room.",
    "facts": [
      ("Location", "Rogers, Arkansas, in Benton County."),
      ("Project", "Three bathrooms in one home."),
      ("Showers", "Two walk-in showers and one tub and shower combination."),
      ("Floors", "New tile floors in all three bathrooms."),
      ("Curved wall", "1-by-12-inch marble on a radius wall, in black and white bands."),
      ("Main shower", "Large marble-look tile on the walls and floor, with a linear drain and a glass panel."),
      ("Tub and shower", "Marble hex mosaic with brass hex accents, from the tub apron to the ceiling."),
      ("Second walk-in", "Marble subway tile walls over a marble and brass hex floor that runs through the whole bathroom."),
    ],
    "steps": [
      ("The curved wall.", "1-by-12-inch marble went up on a radius wall, one narrow piece at a time, so the black and white bands wrap the curve without gaps or flat spots."),
      ("The main walk-in shower.", "Large marble-look tile on the walls and floor, sloped to a linear drain along one wall so the big floor tiles stay flat."),
      ("The tub and shower.", "Marble hex mosaic with brass hex accents covers the walls and the tub apron, finished with brass edge trim."),
      ("The second walk-in shower.", "Marble subway tile on the walls, with the same marble and brass hex mosaic on the shower floor and across the whole bathroom floor."),
      ("Floors in every room.", "Each bathroom got a new tile floor to match its shower."),
    ],
    "details": [
      ("Curved marble wall", "rogers-fluted-marble-stripes-closeup", "Curved bathroom wall covered in 1x12-inch black and white marble set in horizontal bands", "50% 50%",
       "Narrow 1-by-12-inch pieces are what let the marble bend around the curve. The black and white bands stay level the whole way around."),
      ("Linear drain", "rogers-linear-drain-closeup", "Linear drain with a herringbone grate along the wall of a large-format marble-look tile shower floor", "50% 50%",
       "The drain runs along the wall, so the large floor tiles slope one way and stay flat."),
      ("Large-format shower", "rogers-large-format-shower-linear-drain-glass", "Walk-in shower with large marble-look wall and floor tile, a linear drain, a glass panel and brass fixtures", "50% 55%",
       "Big tile on the walls and floor means fewer grout lines, and it pairs with the brass fixtures and glass."),
      ("Hex tub surround", "rogers-hex-mosaic-tub-shower-brass-accents", "Tub and shower surround in marble hex mosaic with brass hex accents and brass edge trim", "50% 50%",
       "Marble hex mosaic with brass accents from the tub to the ceiling, edged in brass trim."),
      ("Large-format floor", "rogers-large-format-marble-look-bathroom-floor", "Large marble-look tile floor in a bathroom with a hex mosaic tub surround", "50% 65%",
       "Big marble-look floor tile keeps the room calm next to the busy mosaic."),
      ("Hex floor throughout", "rogers-brass-hex-mosaic-bathroom-floor", "Marble and brass hex mosaic floor running through a bathroom into a curbless walk-in shower", "50% 60%",
       "The same hex mosaic runs from the doorway into the shower, so the floor reads as one surface."),
    ],
    "hero": ("rogers-marble-subway-curbless-shower-brass-hex-floor", "Walk-in shower in Rogers, AR with marble subway tile walls, a glass panel, brass fixtures and a marble and brass hex mosaic floor", "50% 55%"),
    "steps_img": ("rogers-radius-wall-1x12-fluted-marble-stripes", "Curved bathroom wall in 1x12-inch black and white marble bands next to a large-format tile shower", "50% 45%"),
    "faqs": [
      ("How much does a tile shower cost in Rogers, AR?", "Most of our custom tile showers run $4,000 to $12,000, depending on size, tile and features. Tile floors run $10 to $25 per square foot. You buy the tile, and the price includes setting and waterproofing materials. You get a written quote before any work starts."),
      ("Do you work in Rogers and Northwest Arkansas?", "Yes. We work in Rogers, Bentonville, Bella Vista and across Benton County, along with the rest of the Four State area."),
      ("Can you tile a curved wall?", "Yes. Narrow pieces, like the 1-by-12-inch marble on this job, can follow a radius. It takes careful layout so every row stays level all the way around the curve."),
      ("Can you tile several bathrooms in one project?", "Yes. On this job we did two walk-in showers, a tub and shower, and the floors in all three bathrooms. You get one written quote for the whole project."),
      ("What tile works on a bathroom floor that runs into the shower?", "Small mosaics like hex tile work well because they follow the slope to the drain and give good grip. That lets one floor run from the doorway into a curbless shower."),
    ],
    "cta_h": "Planning a bathroom in Northwest Arkansas?",
    "cta_sub": "Send us a photo of your bathroom. We text or call back the same day, and the estimate is free.",
  },
  {
    "slug": "tile-floors-and-fireplace-neosho-mo",
    "service": "tile-flooring",
    "related": ["tile-flooring", "dust-free-tile-removal", "custom-tile-showers"],
    "town": "Neosho", "state": "MO", "state_full": "Missouri", "county": "Newton County",
    "name": "Tile floors and a tiled fireplace wall in Neosho, MO",
    "title": "Tile Floors in Neosho, MO | Four State Custom Floors",
    "desc": "New tile floors in a kitchen, bathroom and living room in Neosho, MO, over a self-leveled floor, plus a fireplace wall and hearth in stacked stone tile.",
    "h1": "New tile floors and a stone fireplace in Neosho, MO.", "h1_accent": "Neosho, MO",
    "sub": "The old tile came out, the floor was leveled, and new tile went down in three rooms, with a stacked stone tile wall around the fireplace.",
    "answer": "In Neosho, Missouri, Tim Schmit of Four State Custom Floors removed the existing tile floor, poured a self-leveling underlayment and installed new tile on the kitchen, bathroom and living room floors. He also tiled the fireplace wall and a raised hearth in stacked stone tile, finished with a metal edge trim.",
    "facts_sub": "Everything that went into this house, start to finish.",
    "details_sub": "The finished work, up close.",
    "facts": [
      ("Location", "Neosho, Missouri, in Newton County."),
      ("Project", "New tile floors in three rooms and a tiled fireplace wall."),
      ("Demo", "The existing tile floor was removed first."),
      ("Dust control", "The work area was sealed with plastic and ZipWall, with HEPA vacuums and an air scrubber vented outside."),
      ("Floor prep", "A self-leveling underlayment was poured to make the floor flat."),
      ("Floors", "New rust and slate-look rectangular tile in the kitchen, bathroom and living room."),
      ("Layout", "Rectangular tiles in a staggered pattern that carries from room to room."),
      ("Fireplace wall", "New stacked stone tile in rust, blue and gray, floor to ceiling."),
      ("Hearth", "A raised hearth faced in the same stacked stone, with floor tile on top and a metal edge trim."),
    ],
    "steps": [
      ("Out with the old.", "The existing tile floor came out with the work area sealed off. Plastic and ZipWall closed the doorways, HEPA vacuums caught the dust at the source and an air scrubber vented outside, so the rest of the house stayed clean."),
      ("A flat floor first.", "In the bathroom, a floor grinder took the old adhesive off the subfloor. Then a self-leveling underlayment was poured across the floors. It flows out flat, so the new tile sits level with no humps or dips."),
      ("Tile in three rooms.", "New tile went down on the kitchen, bathroom and living room floors, laid in a staggered rectangular pattern that runs from room to room."),
      ("The fireplace wall.", "The old stone came off the fireplace wall, down to the original brick. The wall and hearth were then covered in cement board and new stacked stone tile. The hearth is faced to match, topped with floor tile and finished with a metal edge."),
    ],
    "prep_h": "Before any new tile: the demo and prep.", "prep_accent": "demo and prep",
    "prep_sub": "The part that's gone once the floor is done, and the reason it lasts.",
    "prep": [
      ("The old floor", "neosho-old-white-tile-floor-demo-old-stone-fireplace-wall", "Old white marble-look tile floor partly broken up, with the old stacked stone fireplace wall still in place and a HEPA air scrubber running", "50% 55%",
       "The existing tile floor coming up, with the old stone still on the fireplace wall."),
      ("Dust control", "neosho-hepa-air-scrubber-vented-outside-door", "Blue HEPA air scrubber with a yellow duct vented through a plastic-sealed door during tile demolition", "50% 45%",
       "A HEPA air scrubber, vented outside through a plastic-sealed door, so the dust doesn't stay in the house."),
      ("Demo", "neosho-tile-demo-hepa-vacuums-zipwall-plastic", "Old floor tile broken out and stacked beside HEPA vacuums, with a ZipWall bag and plastic sealing the doorway", "50% 50%",
       "Old tile broken out and vacuumed up with HEPA vacuums, with the doorway sealed in plastic."),
      ("Under the tile", "neosho-old-flagstone-under-tile-thinset", "Old flagstone floor exposed in the living room next to ridged thinset where the old tile was removed", "50% 50%",
       "In the living room, an old flagstone floor was underneath the tile. Flagstone is uneven, so it has to be leveled before new tile goes on."),
      ("Grinding the subfloor", "neosho-floor-grinder-vacuum-bathroom-subfloor", "Floor grinder hooked to a dust vacuum cleaning old adhesive off a plywood bathroom subfloor", "50% 50%",
       "A floor grinder, hooked to a dust vacuum, took the old adhesive off the bathroom subfloor."),
      ("Back to the brick", "neosho-fireplace-wall-brick-furring-strips", "Fireplace wall stripped to the original brick with wood furring strips fastened on, before cement board and new stone", "50% 45%",
       "The fireplace wall down to the original brick, with wood strips fastened on as the first step toward the new stone."),
    ],
    "details": [
      ("Stacked stone wall", "neosho-stacked-stone-tile-closeup", "Close view of stacked stone tile in rust, blue and gray on a fireplace wall", "50% 45%",
       "Narrow pieces of stone tile in rust, blue and gray, stacked in rows. Each one has to be placed to keep the lines running level across the whole wall."),
      ("Hearth edge", "neosho-hearth-stacked-stone-face-metal-trim", "Raised fireplace hearth faced in stacked stone with rust floor tile on top and a metal edge trim", "50% 40%",
       "The hearth is faced in the same stone as the wall, topped with floor tile and finished with a metal edge."),
      ("Room to room", "neosho-tile-floor-doorway-transition", "Rust-toned tile floor running through a doorway into the next room", "50% 50%",
       "The tile carries through the doorways, so the floor reads as one surface from room to room."),
      ("Rust and slate tones", "neosho-rust-slate-look-tile-floor-closeup", "Rust and slate-look rectangular floor tile with straight grout lines", "50% 60%",
       "Rust, brown and slate tones in every tile, with narrow, straight grout lines."),
      ("Tile through the house", "neosho-rust-slate-look-tile-floor-glass-block", "Rust and slate-look tile floor in a room with glass block windows and an open door", "50% 55%",
       "The same floor continues into the next room, laid tight to the walls and door frames."),
      ("The living room", "neosho-living-room-tile-floor-to-fireplace-wall", "Rust and slate-look tile floor running the length of a living room to a stacked stone fireplace wall", "50% 50%",
       "Large rectangular tile running the length of the living room, from the entry to the fireplace."),
    ],
    "hero": ("neosho-stacked-stone-fireplace-wall-rust-tile-floor", "Fireplace wall in stacked stone tile with a raised stone hearth and a rust and slate-look tile floor in Neosho, MO", "50% 50%"),
    "steps_img": ("neosho-self-leveled-living-room-floor-before-tile", "Smooth self-leveled floor in a living room before the new tile, with cement board and bags of thinset along the fireplace wall", "50% 55%"),
    "faqs": [
      ("How much does tile floor installation cost in Neosho, MO?", "Our tile floors run $10 to $25 per square foot, installed, with large format tile at the high end. You buy the tile, and the price includes setting materials. Removing old tile is about $4 per square foot. You get a written quote before any work starts."),
      ("Do you install tile in Neosho, Missouri?", "Yes. Neosho is close to our home base in Noel, and we work across Newton County and the rest of the Four State area."),
      ("What is self-leveler and why use it?", "Self-leveler is a cement-based underlayment that is poured onto the floor and flows out flat. It fixes low spots and uneven areas, so the new tile sits level and doesn't crack or rock. It's the fix for floors that aren't flat."),
      ("Can you tile a fireplace wall?", "Yes. On this job we covered the whole fireplace wall and the hearth in stacked stone tile, and finished the hearth with a metal edge. Send us a photo of your fireplace and we'll look at it."),
      ("How do you keep dust out of the rest of my house during tile removal?", "We seal the work area with plastic and ZipWall, run HEPA vacuums at the source and vent an air scrubber outside. On this job the doorways were closed off in plastic while the old floor came up."),
      ("Can you remove my old tile floor?", "Yes. We remove old tile with the work area sealed off and dust control running. Removal usually takes 1 to 2 days per room, and removal-only jobs are available."),
    ],
    "cta_h": "Ready for new floors in Neosho?",
    "cta_sub": "Send us a photo of your floors or your fireplace. We text or call back the same day, and the estimate is free.",
  },
]

def project_schema(pr, url):
  img_url = lambda n: f"{SITE}/assets/photos/{n}-1536.webp"
  imgs = [pr["hero"][0], pr["steps_img"][0]] + [d[1] for d in pr["details"]]
  g = {
    "@context": "https://schema.org",
    "@graph": [
      {
        "@type": "CreativeWork",
        "name": pr["name"],
        "headline": pr["name"],
        "url": url,
        "description": pr["answer"],
        "image": [img_url(n) for n in imgs],
        "about": {"@type": "Service", "name": BY_SLUG[pr["service"]]["nav"], "url": f"{SITE}/{pr['service']}/"},
        "locationCreated": {"@type": "Place", "name": f"{pr['town']}, {pr['state']}",
                            "address": {"@type": "PostalAddress", "addressLocality": pr["town"], "addressRegion": pr["state"], "addressCountry": "US"}},
        "creator": {"@type": "Person", "name": "Tim Schmit"},
        "publisher": {"@type": "HomeAndConstructionBusiness", "@id": f"{SITE}/#business", "name": "Four State Custom Floors", "telephone": "+1-417-825-8240"},
      },
      {
        "@type": "BreadcrumbList",
        "itemListElement": [
          {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE}/"},
          {"@type": "ListItem", "position": 2, "name": "Projects", "item": f"{SITE}/projects/"},
          {"@type": "ListItem", "position": 3, "name": pr["name"], "item": url},
        ],
      },
      {
        "@type": "FAQPage",
        "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in pr["faqs"]],
      },
    ],
  }
  return json.dumps(g, indent=2, ensure_ascii=False)

def page_project(pr):
  p = "../../"
  url = f"{SITE}/projects/{pr['slug']}/"
  svc = BY_SLUG[pr["service"]]
  facts = "\n".join(f'          <li><span class="check" aria-hidden="true">✓</span><div><h3>{e(t)}</h3><p>{e(d)}</p></div></li>' for t, d in pr["facts"])
  steps = "\n".join(f'''            <li class="step">
              <span class="step-num" aria-hidden="true">{i}</span>
              <div>
                <h3>{e(t)}</h3>
                <p>{e(d)}</p>
              </div>
            </li>''' for i, (t, d) in enumerate(pr["steps"], 1))
  details = "\n".join(f'''          <article class="bento-card bento-third reveal">
            {box("", t, t, (n, a, pos), p=p)}
            <div class="bento-text"><h3 class="h3">{e(t)}.</h3><p>{e(d)}</p></div>
          </article>''' for t, n, a, pos, d in pr["details"])
  faqs = "\n".join(f'''          <div class="faq-item">
            <h3>{e(q)}</h3>
            <p>{e(a)}</p>
          </div>''' for q, a in pr["faqs"])
  rel_slugs = pr.get("related") or ([pr["service"]] + [r for r in svc["related"] if r != pr["service"]][:2])
  rel = "\n".join(f'''          <a class="card-link svc reveal" href="{p}{r}/">
            {box("", BY_SLUG[r]['nav'], CARD_PH[r], CARD_IMG.get(r), p=p, sizes="(min-width: 900px) 30vw, 100vw")}
            <div class="card-body">
              <h3 class="h3">{e(BY_SLUG[r]['short'])}.</h3>
              <p>{e(CARD_LINE[r])}</p>
              <span class="more">Learn more ›</span>
            </div>
          </a>''' for r in rel_slugs)
  h1 = e(pr["h1"]).replace(e(pr["h1_accent"]), '<span class="accent">' + e(pr["h1_accent"]) + '</span>', 1)
  share = f"{SITE}/assets/share-project-{pr['slug']}.jpg"
  # Optional "prep" gallery between the steps and the details; later sections flip their background to keep alternating
  prep_section, flip = "", ""
  if pr.get("prep"):
    flip = " band-soft"
    cards = "\n".join(f'''          <article class="bento-card bento-third reveal">
            {box("", t, t, (n, a, pos), p=p)}
            <div class="bento-text"><h3 class="h3">{e(t)}.</h3><p>{e(d)}</p></div>
          </article>''' for t, n, a, pos, d in pr["prep"])
    ph = e(pr["prep_h"]).replace(e(pr["prep_accent"]), '<span class="accent">' + e(pr["prep_accent"]) + '</span>', 1)
    prep_section = f'''    <!-- ===== Demo and prep ===== -->
    <section class="section band-soft" aria-labelledby="prep-h">
      <div class="container">
        <div class="section-head reveal">
          <h2 class="h2" id="prep-h">{ph}</h2>
          <p class="subhead">{e(pr["prep_sub"])}</p>
        </div>
        <div class="grid">
{cards}
        </div>
      </div>
    </section>

'''
  b_det = "" if flip else " band-soft"
  b_faq = " band-soft" if flip else ""
  b_rel = "" if flip else " band-soft"
  b_cta = " band-soft" if flip else ""
  return f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
{GA_TAG}  <title>{e(pr["title"])}</title>
  <meta name="description" content="{e(pr["desc"])}">
  <link rel="canonical" href="{url}">
  <link rel="icon" href="{p}favicon.ico" sizes="any">
  <link rel="icon" type="image/png" href="{p}assets/favicon-32.png">
  <link rel="apple-touch-icon" href="{p}assets/apple-touch-icon.png">
  <meta name="theme-color" content="#FFFFFF">

  <meta property="og:type" content="article">
  <meta property="og:title" content="{e(pr["title"])}">
  <meta property="og:description" content="{e(pr["desc"])}">
  <meta property="og:url" content="{url}">
  <meta property="og:site_name" content="Four State Custom Floors">
  <meta property="og:image" content="{share}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="{e(pr["hero"][1])}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:image" content="{share}">

  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="{p}assets/styles.css?v={ASSET_VERSION}">

  <script type="application/ld+json">
{project_schema(pr, url)}
  </script>
</head>
<body>
{header(p, "projects/" + pr["slug"])}
  <main id="main">

    <!-- ===== Hero ===== -->
    <section class="hero page-hero">
      <div class="container">
        <nav class="crumbs" aria-label="Breadcrumb">
          <ol>
            <li><a href="{p}">Home</a></li>
            <li><a href="{p}projects/">Projects</a></li>
            <li aria-current="page">{e(pr["town"])}, {e(pr["state"])}</li>
          </ol>
        </nav>
        <p class="eyebrow">Project · {e(pr["town"])}, {e(pr["state"])}</p>
        <h1 class="h1">{h1}</h1>
        <p class="subhead">{e(pr["sub"])}</p>
        <div class="cta-row">
          <a class="btn" href="{p}#estimate">Get a Free Estimate</a>
          <a class="link-cta" href="sms:+14178258240">Text us a photo&nbsp;›</a>
        </div>
        {box("hero-photo", pr["name"], pr["name"], pr["hero"], p=p, sizes="(min-width: 1240px) 1192px, 100vw", eager=True)}
      </div>
    </section>

    <!-- ===== Answer block ===== -->
    <section class="answer" aria-label="About this project">
      <div class="container">
        <p class="lead reveal">{e(pr["answer"])}</p>
      </div>
    </section>

    <!-- ===== At a glance ===== -->
    <section class="section band-soft" aria-labelledby="facts-h">
      <div class="container split split--top">
        <div class="faq-head reveal">
          <h2 class="h2 h2--split" id="facts-h">The project at a <span class="accent">glance</span>.</h2>
          <p class="subhead">{e(pr.get("facts_sub", "Everything that went into this shower, start to finish."))}</p>
        </div>
        <ul class="check-list reveal">
{facts}
        </ul>
      </div>
    </section>

    <!-- ===== How it came together ===== -->
    <section class="section" aria-labelledby="proc-h">
      <div class="container split">
        <div class="split-text reveal">
          <h2 class="h2 h2--split" id="proc-h">How it came <span class="accent">together</span>.</h2>
          <ol class="steps">
{steps}
          </ol>
          <p class="promise">Owner on every job · Written quote, no surprises · Dust control · Full cleanup</p>
        </div>
        <div class="split-media reveal">
          {box("steps-photo", pr["steps_img"][1], "Waterproofing", pr["steps_img"], p=p, sizes="(min-width: 900px) 45vw, 100vw")}
        </div>
      </div>
    </section>

{prep_section}    <!-- ===== Details ===== -->
    <section class="section{b_det}" aria-labelledby="det-h">
      <div class="container">
        <div class="section-head reveal">
          <h2 class="h2" id="det-h">The details up <span class="accent">close</span>.</h2>
          <p class="subhead">{e(pr.get("details_sub", "The small choices that make a shower easy to live with."))}</p>
        </div>
        <div class="{'grid grid--two' if len(pr['details']) == 4 else 'grid'}">
{details}
        </div>
      </div>
    </section>

    <!-- ===== FAQ ===== -->
    <section class="section{b_faq}" id="faq">
      <div class="container split split--top">
        <div class="faq-head reveal">
          <h2 class="h2 h2--split"><span class="accent">Questions</span>, answered.</h2>
          <p class="subhead">Have a question that isn\'t here? Call <a class="link-cta" style="display:inline;font-size:inherit;white-space:nowrap" href="tel:+14178258240">417-825-8240</a> and talk it over.</p>
        </div>
        <div class="faq-list reveal">
{faqs}
        </div>
      </div>
    </section>

    <!-- ===== Related services ===== -->
    <section class="section{b_rel}" aria-labelledby="rel-h">
      <div class="container">
        <div class="section-head reveal">
          <h2 class="h2" id="rel-h">More for your <span class="accent">home</span>.</h2>
        </div>
        <div class="grid">
{rel}
        </div>
      </div>
    </section>

    <!-- ===== Final CTA ===== -->
    <section class="section{b_cta} final-cta">
      <div class="container">
        <div class="section-head reveal">
          <h2 class="h2">{e(pr["cta_h"])}</h2>
          <p class="subhead">{e(pr["cta_sub"])}</p>
        </div>
        <div class="cta-row reveal">
          <a class="btn" href="{p}#estimate">Get a Free Estimate</a>
          <a class="link-cta" href="tel:+14178258240">Call 417-825-8240&nbsp;›</a>
        </div>
      </div>
    </section>
  </main>

{footer(p)}'''

for pr in PROJECTS:
  d = os.path.join(REPO, "projects", pr["slug"])
  os.makedirs(d, exist_ok=True)
  with open(os.path.join(d, "index.html"), "w") as f:
    f.write(page_project(pr))
  print("wrote projects/" + pr["slug"])

# ---------- Projects hub: one page that lists every project ----------
HUB = {
  "title": "Our Tile Projects | Four State Custom Floors",
  "desc": "Real tile showers, floors and a fireplace we've built in Grove, Joplin, Neosho and Rogers. See the photos, the materials and how each job went together.",
  "h1": "Tile projects across the Four State area.", "h1_accent": "Tile projects",
  "sub": "Real jobs in real towns. Each one shows the photos, the materials and how it was built.",
  "answer": "These are real tile jobs by Tim Schmit of Four State Custom Floors, from walk-in showers and bathroom floors to a stone fireplace wall. Each project page shows the town, the materials and how the work went together, from demo and waterproofing to the finished tile.",
  "faqs": [
    ("Where does Four State Custom Floors do tile work?", "We're based in Noel, Missouri, and work across the Four State area of Missouri, Kansas, Oklahoma and Arkansas, including Joplin, Neosho, Grove and Rogers, which you'll find on these project pages."),
    ("Can I see photos of real jobs before I call?", "Yes. Each project page has photos from the job, and the pages for showers, tile floors and backsplashes have more. You can also text a photo of your own space to 417-825-8240 and we'll text or call back the same day."),
    ("Will my project look like these?", "Every job is built around your space and the tile you choose. We give you a written quote before any work starts, so you know the price before we begin."),
  ],
  "cta_h": "Planning a project like these?",
  "cta_sub": "Send us a photo of your space. We text or call back the same day, and the estimate is free.",
}

def hub_schema(url):
  items = list(reversed(PROJECTS))
  g = {
    "@context": "https://schema.org",
    "@graph": [
      {
        "@type": "CollectionPage",
        "name": HUB["title"].split(" | ")[0],
        "url": url,
        "description": HUB["answer"],
        "publisher": {"@type": "HomeAndConstructionBusiness", "@id": f"{SITE}/#business", "name": "Four State Custom Floors", "telephone": "+1-417-825-8240"},
        "mainEntity": {
          "@type": "ItemList",
          "numberOfItems": len(items),
          "itemListElement": [{"@type": "ListItem", "position": i, "url": f"{SITE}/projects/{pr['slug']}/", "name": pr["name"]} for i, pr in enumerate(items, 1)],
        },
      },
      {
        "@type": "BreadcrumbList",
        "itemListElement": [
          {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE}/"},
          {"@type": "ListItem", "position": 2, "name": "Projects", "item": url},
        ],
      },
      {
        "@type": "FAQPage",
        "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in HUB["faqs"]],
      },
    ],
  }
  return json.dumps(g, indent=2, ensure_ascii=False)

def page_projects():
  p = "../"
  url = f"{SITE}/projects/"
  items = list(reversed(PROJECTS))   # newest first
  cards = "\n".join(f'''          <a class="card-link svc reveal" href="{pr['slug']}/">
            {box("", pr["name"], pr["name"], pr["hero"], p=p, sizes="(min-width: 900px) 45vw, 100vw")}
            <div class="card-body">
              <h3 class="h3">{e(pr["name"])}.</h3>
              <p>{e(pr["desc"])}</p>
              <span class="more">See the project ›</span>
            </div>
          </a>''' for pr in items)
  towns = "\n".join(f'          <a class="link-cta" href="{pr["slug"]}/">{e(pr["town"])}, {e(pr["state"])}&nbsp;›</a>' for pr in items)
  faqs = "\n".join(f'''          <div class="faq-item">
            <h3>{e(q)}</h3>
            <p>{e(a)}</p>
          </div>''' for q, a in HUB["faqs"])
  h1 = e(HUB["h1"]).replace(e(HUB["h1_accent"]), '<span class="accent">' + e(HUB["h1_accent"]) + '</span>', 1)
  share = f"{SITE}/assets/share-image.jpg"
  return f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
{GA_TAG}  <title>{e(HUB["title"])}</title>
  <meta name="description" content="{e(HUB["desc"])}">
  <link rel="canonical" href="{url}">
  <link rel="icon" href="{p}favicon.ico" sizes="any">
  <link rel="icon" type="image/png" href="{p}assets/favicon-32.png">
  <link rel="apple-touch-icon" href="{p}assets/apple-touch-icon.png">
  <meta name="theme-color" content="#FFFFFF">

  <meta property="og:type" content="website">
  <meta property="og:title" content="{e(HUB["title"])}">
  <meta property="og:description" content="{e(HUB["desc"])}">
  <meta property="og:url" content="{url}">
  <meta property="og:site_name" content="Four State Custom Floors">
  <meta property="og:image" content="{share}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="Four State Custom Floors logo">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:image" content="{share}">

  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="{p}assets/styles.css?v={ASSET_VERSION}">

  <script type="application/ld+json">
{hub_schema(url)}
  </script>
</head>
<body>
{header(p, "projects")}
  <main id="main">

    <!-- ===== Hero ===== -->
    <section class="hero page-hero">
      <div class="container">
        <nav class="crumbs" aria-label="Breadcrumb">
          <ol>
            <li><a href="{p}">Home</a></li>
            <li aria-current="page">Projects</li>
          </ol>
        </nav>
        <p class="eyebrow">Our work</p>
        <h1 class="h1">{h1}</h1>
        <p class="subhead">{e(HUB["sub"])}</p>
        <div class="cta-row">
          <a class="btn" href="{p}#estimate">Get a Free Estimate</a>
          <a class="link-cta" href="sms:+14178258240">Text us a photo&nbsp;›</a>
        </div>
      </div>
    </section>

    <!-- ===== Answer block ===== -->
    <section class="answer" aria-label="About these projects">
      <div class="container">
        <p class="lead reveal">{e(HUB["answer"])}</p>
      </div>
    </section>

    <!-- ===== Projects ===== -->
    <section class="section band-soft" aria-labelledby="all-h">
      <div class="container">
        <div class="section-head reveal">
          <h2 class="h2" id="all-h">Every project, <span class="accent">start to finish</span>.</h2>
          <p class="subhead">Pick a job to see the photos and how it was built.</p>
        </div>
        <div class="grid grid--two">
{cards}
        </div>
      </div>
    </section>

    <!-- ===== By town ===== -->
    <section class="section" aria-labelledby="town-h">
      <div class="container">
        <div class="section-head reveal">
          <h2 class="h2" id="town-h">Projects by <span class="accent">town</span>.</h2>
        </div>
        <div class="cta-row reveal">
{towns}
        </div>
      </div>
    </section>

    <!-- ===== FAQ ===== -->
    <section class="section band-soft" id="faq">
      <div class="container split split--top">
        <div class="faq-head reveal">
          <h2 class="h2 h2--split"><span class="accent">Questions</span>, answered.</h2>
          <p class="subhead">Have a question that isn\'t here? Call <a class="link-cta" style="display:inline;font-size:inherit;white-space:nowrap" href="tel:+14178258240">417-825-8240</a> and talk it over.</p>
        </div>
        <div class="faq-list reveal">
{faqs}
        </div>
      </div>
    </section>

    <!-- ===== Final CTA ===== -->
    <section class="section final-cta">
      <div class="container">
        <div class="section-head reveal">
          <h2 class="h2">{e(HUB["cta_h"])}</h2>
          <p class="subhead">{e(HUB["cta_sub"])}</p>
        </div>
        <div class="cta-row reveal">
          <a class="btn" href="{p}#estimate">Get a Free Estimate</a>
          <a class="link-cta" href="tel:+14178258240">Call 417-825-8240&nbsp;›</a>
        </div>
      </div>
    </section>
  </main>

{footer(p)}'''

with open(os.path.join(REPO, "projects", "index.html"), "w") as f:
  f.write(page_projects())
print("wrote projects/ (hub)")

# ---------- 404 page (served by GitHub Pages for any missing URL, at any depth) ----------
def page_404():
  # A <base> tag pins relative links to the site root, both on the github.io preview and the real domain
  base = ('<script>document.write(\'<base href="\' + (location.pathname.indexOf("/FourStateCustomFloors/") === 0 ? "/FourStateCustomFloors/" : "/") + \'">\')</script>')
  links = "\n".join(f'          <li><a class="link-cta" href="{s["slug"]}/">{e(s["nav"])}&nbsp;›</a></li>' for s in SERVICES)
  return f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
{GA_TAG}  {base}
  <title>Page Not Found | Four State Custom Floors</title>
  <meta name="robots" content="noindex">
  <link rel="icon" href="favicon.ico" sizes="any">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="assets/styles.css?v={ASSET_VERSION}">
</head>
<body>
{header("")}
  <main id="main">
    <section class="hero">
      <div class="container">
        <p class="eyebrow">Page not found</p>
        <h1 class="h1">This page <span class="accent">moved</span>.</h1>
        <p class="subhead">The page you were looking for isn't here anymore. Here's where to find what you need.</p>
        <div class="cta-row">
          <a class="btn" href="#estimate">Get a Free Estimate</a>
          <a class="link-cta" href="./">Go to the homepage&nbsp;›</a>
        </div>
        <ul class="notfound-links">
{links}
        </ul>
      </div>
    </section>
  </main>

{footer("")}'''

with open(os.path.join(REPO, "404.html"), "w") as f:
  f.write(page_404())
print("wrote 404.html")

# ---------- Privacy and Terms (plain language; covers SMS/A2P requirements) ----------
LEGAL_UPDATED = "November 16, 2026"
LEGAL = {
  "privacy": {
    "title": "Privacy Policy | Four State Custom Floors",
    "desc": "How Four State Custom Floors collects, uses and protects your information, including text messages.",
    "h1": "Privacy Policy",
    "body": """
<p>Four State Custom Floors ("we," "us") respects your privacy. This page explains, in plain terms, what information we collect and what we do with it.</p>

<h2>What we collect</h2>
<p>When you fill out our estimate form, call or text us, we may collect:</p>
<ul>
  <li>Your name, phone number and town</li>
  <li>Details about your project and any photos you send</li>
  <li>Basic website data, like which page you came from, to help us understand how people find us</li>
</ul>

<h2>How we use it</h2>
<ul>
  <li>To contact you about your project and give you an estimate</li>
  <li>To schedule and do the work</li>
  <li>To send project updates, and after the job, a request for a review</li>
</ul>

<h2>Text messages</h2>
<p>If you give us your phone number, you agree that we can text you about your project. Message frequency varies. Message and data rates may apply. Reply <b>STOP</b> at any time to stop texts, or <b>HELP</b> for help.</p>
<p><b>We do not sell, rent or share your mobile number or text message consent with anyone for their marketing.</b> Mobile opt-in data and consent are never shared with third parties.</p>

<h2>Who we share it with</h2>
<p>We don't sell your information. We only share it with the tools that help us run the business (like our scheduling, texting and email software), and only so they can do that job for us. We may also share information if the law requires it.</p>

<h2>Keeping it safe</h2>
<p>We take reasonable steps to protect your information. No system is perfect, but we only keep what we need to serve you.</p>

<h2>Your choices</h2>
<p>You can ask us to update or delete your information, or stop contacting you, at any time. Just call or text <a href="tel:+14178258240">417-825-8240</a>.</p>

<h2>Changes</h2>
<p>If we update this policy, we'll post the new version here with a new date.</p>
""",
  },
  "terms": {
    "title": "Terms of Service | Four State Custom Floors",
    "desc": "Terms for using the Four State Custom Floors website, estimates and text messages.",
    "h1": "Terms of Service",
    "body": """
<p>By using this website, submitting our estimate form or texting us, you agree to these terms. We've kept them short and simple.</p>

<h2>Estimates and quotes</h2>
<p>Prices on this website are typical ranges, not quotes. Your actual price comes in a written quote after we see the space. The work and price in that written quote are what we agree to.</p>

<h2>Text messages</h2>
<ul>
  <li><b>What you'll get:</b> texts from Four State Custom Floors about your estimate, scheduling, your project, and a review request after the job.</li>
  <li><b>How often:</b> message frequency varies, depending on your project.</li>
  <li><b>Cost:</b> message and data rates may apply.</li>
  <li><b>To stop:</b> reply <b>STOP</b> at any time. You'll get one message confirming you're unsubscribed.</li>
  <li><b>For help:</b> reply <b>HELP</b>, or call <a href="tel:+14178258240">417-825-8240</a>.</li>
  <li>Carriers are not responsible for delayed or undelivered messages.</li>
</ul>
<p>See our <a href="../privacy/">Privacy Policy</a> for how we handle your information.</p>

<h2>Photos and content</h2>
<p>The photos on this website are our own work. Please don't copy them without asking. If you send us photos of your space, we only use them to plan and quote your project.</p>

<h2>Website information</h2>
<p>We do our best to keep this website accurate, but things like prices and timelines can change. Nothing on this site is a guarantee until it's in your written quote.</p>

<h2>Changes</h2>
<p>We may update these terms from time to time. The latest version will always be posted here.</p>

<h2>Questions</h2>
<p>Call or text <a href="tel:+14178258240">417-825-8240</a>.</p>
""",
  },
}

def page_legal(slug, L):
  p = "../"
  url = f"{SITE}/{slug}/"
  return f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
{GA_TAG}  <title>{e(L["title"])}</title>
  <meta name="description" content="{e(L["desc"])}">
  <link rel="canonical" href="{url}">
  <meta property="og:type" content="website">
  <meta property="og:title" content="{e(L["title"])}">
  <meta property="og:description" content="{e(L["desc"])}">
  <meta property="og:url" content="{url}">
  <meta property="og:site_name" content="Four State Custom Floors">
  <meta property="og:image" content="{SITE}/assets/share-image.jpg">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="Four State Custom Floors logo">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:image" content="{SITE}/assets/share-image.jpg">
  <link rel="icon" href="{p}favicon.ico" sizes="any">
  <link rel="icon" type="image/png" href="{p}assets/favicon-32.png">
  <link rel="apple-touch-icon" href="{p}assets/apple-touch-icon.png">
  <meta name="theme-color" content="#FFFFFF">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="{p}assets/styles.css?v={ASSET_VERSION}">
</head>
<body>
{header(p)}
  <main id="main">
    <section class="section legal">
      <div class="container">
        <nav class="crumbs" aria-label="Breadcrumb">
          <ol>
            <li><a href="{p}">Home</a></li>
            <li aria-current="page">{e(L["h1"])}</li>
          </ol>
        </nav>
        <h1 class="h2">{e(L["h1"])}.</h1>
        <p class="caption">Last updated {LEGAL_UPDATED}</p>
        <div class="legal-body">
{L["body"]}
        </div>
      </div>
    </section>
  </main>

{footer(p)}'''

for slug, L in LEGAL.items():
  d = os.path.join(REPO, slug)
  os.makedirs(d, exist_ok=True)
  with open(os.path.join(d, "index.html"), "w") as f:
    f.write(page_legal(slug, L))
  print("wrote", slug)

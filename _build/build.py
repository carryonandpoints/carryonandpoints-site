"""Builds the guide and info pages for carryonandpoints.com from one shared shell.
Run: python3 build.py  (writes into /home/claude/carryonandpoints)"""
import pathlib

SITE = pathlib.Path("/home/claude/carryonandpoints")
FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Albert+Sans:wght@400;500;600;800&family=Barlow+Condensed:wght@600;700&display=swap" rel="stylesheet">'
LOGO = '<svg width="30" height="30" viewBox="0 0 30 30" aria-hidden="true"><rect x="6" y="8" width="18" height="19" rx="3" fill="#121417"/><rect x="11" y="3" width="8" height="6" rx="2" fill="none" stroke="#121417" stroke-width="2.4"/><rect x="10" y="13" width="10" height="2.4" rx="1.2" fill="#ffcc00"/></svg>'


PHOTOS = {
 "guides/carry-ons-that-fit-22x14x9": ("photo-1760573541472-1f416f8868ea", "An airplane overhead bin with a sign that says turn bag on side", "center 30%"),
 "guides/free-checked-bag-credit-cards": ("photo-1569512850669-7baa648e82d8", "A silver suitcase on an airport baggage carousel", "center"),
 "guides/underseat-bags-40x30x20": ("photo-1502301197179-65228ab57f78", "An open carry-on suitcase packed with travel essentials", "center 60%"),
 "guides/eu-cabin-bag-rules-2027": ("photo-1549894595-4698795b38ee", "A traveller pulling a carry-on through an airport terminal", "center 75%"),
 "airlines": ("photo-1512254921795-6be4058338b2", "The aisle of a passenger plane with overhead bins", "center"),
}
def photo_html(pid, alt, pos):
    u = f"https://images.unsplash.com/{pid}?auto=format&fit=crop&q=70"
    return (f'<figure class="photo"><img src="{u}&w=1100&h=460" srcset="{u}&w=700&h=360 700w, {u}&w=1100&h=460 1100w, {u}&w=1600&h=640 1600w" '
            f'sizes="(max-width:760px) 100vw, 760px" width="1100" height="460" alt="{alt}" style="object-position:{pos}" decoding="async">'
            '<figcaption>Photo from <a href="https://unsplash.com/" rel="nofollow noopener">Unsplash</a></figcaption></figure>')
PHOTO_CSS = '<style>.photo{margin:0 0 26px}.photo img{display:block;width:100%;height:auto;aspect-ratio:1100/460;object-fit:cover;border-radius:4px;background:var(--panel)}.photo figcaption{font-size:12px;color:var(--mut);margin-top:6px}</style>'


import json as _json, datetime as _dt
def ld_json(url, h1, desc):
    """Article + breadcrumb structured data, same shape as the live pages (added Dec 27 2026)."""
    org = {"@type":"Organization","@id":"https://carryonandpoints.com/#org","name":"Carry-on and Points","url":"https://carryonandpoints.com/","logo":"https://carryonandpoints.com/assets/share.png"}
    crumbs = [{"@type":"ListItem","position":1,"name":"Home","item":"https://carryonandpoints.com/"}]
    rel = url.replace("https://carryonandpoints.com/","")
    sect = {"bag":("Bags that fit","https://carryonandpoints.com/bags/"),"airlines":("Airline limits","https://carryonandpoints.com/airlines/")}
    top = rel.split("/")[0]
    if top in sect and rel.strip("/") != top:
        crumbs.append({"@type":"ListItem","position":2,"name":sect[top][0],"item":sect[top][1]})
    crumbs.append({"@type":"ListItem","position":len(crumbs)+1,"name":h1,"item":url})
    art = {"@type":"Article","headline":h1[:110],"description":desc,"url":url,"mainEntityOfPage":url,"dateModified":_dt.date.today().isoformat(),"image":"https://carryonandpoints.com/assets/share.png","author":{"@id":org["@id"]},"publisher":{"@id":org["@id"]}}
    d = _json.dumps({"@context":"https://schema.org","@graph":[org,art,{"@type":"BreadcrumbList","itemListElement":crumbs}]}, ensure_ascii=False).replace("</","<\\/")
    return f'<script type="application/ld+json">{d}</script>'

def page(path, title, desc, h1, dek, meta, body, extra_head="", scripts=""):
    if path in PHOTOS:
        body = photo_html(*PHOTOS[path]) + body
        extra_head = PHOTO_CSS + extra_head
    url = "https://carryonandpoints.com/" + path + "/"
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<meta property="og:title" content="{h1}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="Carry-on and Points">
<meta property="og:image" content="https://carryonandpoints.com/assets/share.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Carry-on and Points: check your bag fits before you fly">
<meta name="twitter:card" content="summary_large_image">
{ld_json(url, h1, desc)}
{FONTS}
<link rel="stylesheet" href="/assets/site.css">
{extra_head}
</head>
<body>
<header class="nav">
  <a class="logo" href="/">{LOGO} Carry-on and Points</a>
  <nav><ul>
    <li><a href="/#checker">Bag checker</a></li>
    <li><a href="/airlines/">Airline limits</a></li>
    <li><a href="/bags/">Bags that fit</a></li>
    <li><a href="/guides/flight-delay-compensation/">Flight delays</a></li>
    <li><a href="/#points">Points</a></li>
    <li><a href="/#how">How we check</a></li>
  </ul></nav>
</header>
<section class="head"><div class="in">
  <h1>{h1}</h1>
  <p class="dek">{dek}</p>
  <p class="meta">{meta}</p>
</div></section>
<main class="art">
{body}
</main>
<footer><div class="wrap"><span>Carry-on and Points is run by Kaizen Careers, Coaching and Consulting LLC. Airline rules change; confirm with your airline before you fly. As an Amazon Associate I earn from qualifying purchases.</span><nav><a href="/about/">About</a><a href="/disclosure/">Disclosure</a><a href="/privacy/">Privacy</a></nav></div></footer>
{scripts}
</body>
</html>
"""
    out = SITE / path / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html)
    return out


# ---------- Guide: under-seat bags 40 x 30 x 20 ----------
UNDERSEAT = """
<div class="short">
<p><b>The short answer.</b> On Ryanair and Wizz Air the free bag is 40 × 30 × 20 cm. Any bag at or under that size works there. The catch is the full-service airlines: British Airways, Air France, KLM and Lufthansa allow only 15 cm of depth for the under-seat bag. If your trip mixes the two, you want a bag that can shrink to 15 cm.</p>
</div>

<h2>The three bags, compared</h2>
<p>These are compared on the size each maker publishes, wheels and handles included where they apply. We have not packed and flown with them yet; when we do, this page will say so and add what we found.</p>

<div class="bag">
<span class="label">Compared by published size</span>
<h3>Cabin Max Metz 18–24L Expandable</h3>
<div class="spec"><span>Size: <b>40 × 30 × 15 cm</b>, expands to <b>40 × 30 × 20 cm</b></span><span>Capacity: <b>18 L / 24 L</b></span><span>Warranty: <b>3 years</b></span></div>
<p><b>Best for mixed trips.</b> Zipped closed it meets the strict 15 cm depth of BA, Air France, KLM and Lufthansa. Unzip the expander and you get the full Ryanair and Wizz Air size. It's made from recycled plastic bottles, which also puts it in our lighter-footprint category.</p>
<p><b>Watch for:</b> the 18 L mode is small. Pack the trip at 15 cm first, and expand only on the budget leg.</p>
<div class="scroll"><table data-bag="40,30,15" data-name="Metz zipped (15 cm)"></table></div>
<div class="scroll"><table data-bag="40,30,20" data-name="Metz expanded (20 cm)"></table></div>
<p class="src">Size and warranty from <a href="https://cabinmax.com/products/metz-18-24l-expandable-cabin-backpack-40x30x15-40x30x20-cm">Cabin Max</a>.</p>
</div>

<div class="bag">
<span class="label">Compared by published size</span>
<h3>CabinZero Classic 28L</h3>
<div class="spec"><span>Size: <b>39 × 29.5 × 20 cm</b></span><span>Capacity: <b>28 L</b></span><span>Weight: <b>600 g</b></span><span>Warranty: <b>lifetime</b></span></div>
<p><b>Best for budget airlines.</b> A centimetre under the Ryanair frame on two sides gives a little room for a full bag. Opens flat like a suitcase. Light enough that it barely counts against a weight limit.</p>
<p><b>Watch for:</b> at 20 cm deep it is too deep for the BA, Air France, KLM and Lufthansa under-seat size, and too wide for United's.</p>
<p><a class="buy" href="https://www.amazon.com/dp/B0F3DC34G6?tag=carryonpoints-20" rel="sponsored nofollow noopener" target="_blank">Check price on Amazon</a></p>
<div class="scroll"><table data-bag="39,29.5,20" data-name="CabinZero Classic 28L"></table></div>
<p class="src">Size, weight and warranty from <a href="https://www.cabinzero.com/products/classic-cabin-backpack-28l-meadow-green">CabinZero</a>.</p>
</div>

<div class="bag">
<span class="label">Compared by published size</span>
<h3>American Tourister Take2Cabin Backpack S/M</h3>
<div class="spec"><span>Size: <b>40 × 30 × 20 cm</b></span><span>Capacity: <b>26.5 L</b></span><span>Weight: <b>0.6 kg</b></span></div>
<p><b>Best known brand.</b> Built exactly to the Ryanair and Wizz Air frame, with a sleeve that slides over a suitcase handle and a 15.6 inch laptop pocket. The fabric is made from recycled bottles.</p>
<p><b>Watch for:</b> it sits right on the limit, so an overstuffed front pocket can push it over. Same full-service airline caveat as the CabinZero.</p>
<div class="scroll"><table data-bag="40,30,20" data-name="Take2Cabin S/M"></table></div>
<p class="src">Size, capacity and weight from <a href="https://americantourister.co.uk/take2cabin-backpack-s-m-black/150909-1041.html">American Tourister</a>.</p>
</div>

<h2>Why bags fail the sizer even when the label says they fit</h2>
<ul>
<li><b>Soft bags grow.</b> A backpack listed at 20 cm deep can measure 23 cm stuffed. Pack it, then measure it.</li>
<li><b>Front pockets count.</b> So do bottles in side pockets and anything clipped on the outside.</li>
<li><b>Depth is the usual problem.</b> Height and width rarely fail on these bags. Depth does.</li>
<li><b>The frame is the rule, not the website.</b> Gate staff check the metal sizer. If it goes in without forcing, you're fine.</li>
</ul>

<h2>Check your own bag</h2>
<p>Put your bag's packed size and every airline on your trip into the <a href="/#checker">bag checker</a>. It shows the one size that clears them all.</p>
<a class="cta" href="/#checker">Open the bag checker</a>
"""

FIT_SCRIPT = """<script src="/data/airlines.js?v=20261204"></script>
<script>
{
const A=window.AIRLINES||[];
const esc=t=>String(t).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
function fit(bag,lim){if(!lim)return["open","No set size"];const b=[...bag].sort((x,y)=>y-x),l=[...lim].sort((x,y)=>y-x);let w=0,wi=0;b.forEach((v,i)=>{const o=v-l[i];if(o>w){w=o;wi=i}});return w>0.05?["nope",`${Math.round(w*10)/10} cm too ${["long","wide","deep"][wi]}`]:["yes","Fits"]}
document.querySelectorAll("table[data-bag]").forEach(t=>{
  const bag=t.dataset.bag.split(",").map(Number);
  t.innerHTML=`<caption style="text-align:left;font-weight:700;padding:0 0 6px">${esc(t.dataset.name)} against each airline's under-seat size</caption><thead><tr><th>Airline</th><th>Under-seat limit</th><th>Result</th></tr></thead><tbody>`+A.map(a=>{const [c,txt]=fit(bag,a.pi);return `<tr><td>${esc(a.n)}</td><td class="n">${a.pi?a.pi.join(" × ")+" cm":"Must fit under the seat"}</td><td class="${c}">${esc(txt)}</td></tr>`}).join("")+"</tbody>";
});
}
</script>"""

page("guides/underseat-bags-40x30x20",
     "Under-seat bags for Ryanair and Wizz Air",
     "The free bag on Ryanair and Wizz Air is 40 x 30 x 20 cm. Three bags that fit it, checked against 15 airlines, and the one that also fits BA, Air France, KLM and Lufthansa.",
     "Under-seat bags that fit Ryanair and Wizz Air for free",
     "Three bags built for the 40 × 30 × 20 cm free-bag frame, each checked against every airline we track, including the full-service airlines where they don't fit.",
     "Last checked December 2026",
     UNDERSEAT, scripts=FIT_SCRIPT)

# ---------- Guide: EU rules 2027 ----------
EU = """
<div class="short">
<p><b>The short answer.</b></p>
<ul>
<li>From <b>23 October 2027</b>, every passenger on a flight from an EU airport has the right to one free personal item up to <b>40 × 30 × 15 cm</b>, or one that fits under the seat in front.</li>
<li>Until then, each airline's own rules still apply.</li>
<li>If you're buying a bag now, a 40 × 30 × 15 cm bag works on every European airline today and stays safe after the change.</li>
</ul>
</div>

<h2>What the new law says</h2>
<p>The EU has rewritten its air passenger rights law, the first full revision in more than twenty years. It was signed on 16 September 2026, published on 2 October 2026, and entered into force on 22 October 2026. The rules apply from 23 October 2027.</p>
<p>The parts that matter for your bag:</p>
<ul>
<li><b>A free personal item for everyone.</b> Up to 40 × 30 × 15 cm, or one that fits under the seat in front. It applies to flights departing from EU airports, whatever the airline's nationality.</li>
<li><b>Clearer prices.</b> Airlines and booking sites have to show a fare that includes a cabin bag by default, and state their bag sizes and weights clearly and early.</li>
<li><b>No charge if they move your bag.</b> If a bag has to go in the hold because the cabin is full, the airline can't charge you for it.</li>
</ul>

<h2>What about a free overhead bag?</h2>
<p>This is where the news has been confusing. Early reports in 2025 and mid-2026 said airlines would have to include a larger cabin bag, up to 7 kg and 100 cm in total, in every ticket. Summaries of the final published text describe the larger bag as still depending on your fare and the airline's policy, with the fare that includes it shown by default.</p>
<p>We read that as: the free under-seat bag is certain, and the free overhead bag is not. We'll update this page as airlines publish their new 2027 policies.</p>

<h2>What it means for the bag you buy now</h2>
<div class="scroll"><table>
<thead><tr><th>Bag depth</th><th>Today</th><th>From October 2027</th></tr></thead>
<tbody>
<tr><td class="n"><b>40 × 30 × 15 cm</b></td><td>Free under-seat bag on every European airline we track</td><td>Protected by law on flights from the EU</td></tr>
<tr><td class="n"><b>40 × 30 × 20 cm</b></td><td>Free on Ryanair, Wizz Air and easyJet; too deep for BA, Air France, KLM and Lufthansa</td><td>Above the legal minimum; depends on each airline</td></tr>
</tbody></table></div>
<p>A bag that expands from 15 to 20 cm covers both. Our <a href="/guides/underseat-bags-40x30x20/">under-seat bag guide</a> has one.</p>

<h2>Flight delayed?</h2>
<p>The same law keeps cash compensation for long delays. Our <a href="/guides/flight-delay-compensation/">flight delay compensation checker</a> tells you in six questions whether you're owed €250 to €600, and gives you a free claim letter.</p>

<h2>Sources</h2>
<ul class="src">
<li><a href="https://traveltomorrow.com/new-eu-aviation-rules-give-air-passengers-right-to-free-carry-on-luggage/">Travel Tomorrow</a>: dates, personal item size, default fare display</li>
<li><a href="https://www.traveldailynews.com/aviation/air-passenger-rights-eu-2027/">Travel Daily News</a>: applies to flights departing EU airports from 23 October 2027</li>
<li><a href="https://euroweeklynews.com/2026/08/06/massive-eu-airline-rule-changes-what-will-change-for-bags-seats-and-delays/">Euro Weekly News</a>: clear size statements, no charge when bags are moved to the hold</li>
<li><a href="https://www.euronews.com/2026/06/15/air-travellers-to-enjoy-free-cabin-luggage-and-keep-delay-compensation-after-decade-long-t">Euronews</a>: earlier reporting on a free larger cabin bag</li>
</ul>
<p class="src">This is a plain-language summary, not legal advice. Check your airline's policy for your booking.</p>
"""
page("guides/eu-cabin-bag-rules-2027",
     "EU cabin bag rules 2027",
     "From 23 October 2027, flights from the EU must allow a free personal item up to 40 x 30 x 15 cm. What changes, what doesn't, and what bag to buy now.",
     "Europe's new cabin bag rules: what changes in 2027",
     "A free under-seat bag becomes a legal right on flights from the EU. The free overhead bag is less certain than the headlines said.",
     "Last checked December 2026",
     EU)

# ---------- About ----------
ABOUT = """
<p>Carry-on and Points is an independent guide for people who travel with one bag and want to fly better for less.</p>
<p>It started with a simple frustration: the bag that was fine on one airline gets stopped at the gate on the next, often on the same trip. Airline rules are scattered across dozens of websites and change without much notice. This site puts them side by side, checks them every month, and turns them into one answer: the bag size that clears every flight you're taking.</p>
<h2>What we do</h2>
<ul>
<li><b>The bag checker.</b> Add every airline on your trip and see the size that fits all of them.</li>
<li><b>Dated airline limits.</b> Every limit shows when we last checked it.</li>
<li><b>Bag guides.</b> Each bag is checked against real airline frames. We label clearly whether a bag was compared on its published size or packed and flown with.</li>
<li><b>Points guides.</b> Written for travellers who pack light and want the most from their miles and cards.</li>
</ul>
<h2>Who is behind it</h2>
<p>Carry-on and Points is run by Kaizen Careers, Coaching and Consulting LLC. It's written by a traveller who loves good gear and has spent a lot of time in airports on both sides of the Atlantic. We keep the focus on the rules and the gear, not on us.</p>
<h2>How we stay independent</h2>
<p>No brand can pay for a place in a guide. Some links may earn us a commission, which never changes what we recommend. The full details are on our <a href="/disclosure/">disclosure page</a>.</p>
<h2>Contact</h2>
<p>Spotted an airline rule that changed, or a mistake? Email <a href="mailto:hello@carryonandpoints.com">hello@carryonandpoints.com</a>.</p>
"""
page("about", "About Carry-on and Points",
     "An independent guide to airline bag limits, carry-on bags and points, for people who travel with one bag.",
     "About Carry-on and Points", "One bag, every flight, fewer fees.", "", ABOUT)

# ---------- Disclosure ----------
DISC = """
<p>Carry-on and Points is free to use. To keep it that way, some links on this site may be affiliate links. If you buy something after clicking one, we may earn a commission from the retailer, at no extra cost to you.</p>
<h2>What that means for our recommendations</h2>
<ul>
<li>No brand can pay to be included in a guide or to be ranked higher.</li>
<li>We recommend bags and services because they fit the airline rules and serve the reader, whether or not a link pays us.</li>
<li>If a bag fails a common airline frame, we say so, including bags we earn from.</li>
<li>If a brand ever sends us a bag to review, the review will say so.</li>
</ul>
<h2>Partners</h2>
<p>As an Amazon Associate, Carry-on and Points earns from qualifying purchases. We'll list each other affiliate program here as we join it.</p>
<h2>Credit card offers</h2>
<p>When we write about credit cards, we include the fees and the date we last checked each offer. We're not financial advisers, and nothing here is financial advice.</p>
<p>Questions? Email <b>hello@carryonandpoints.com</b>.</p>
"""
page("disclosure", "Affiliate disclosure",
     "How Carry-on and Points earns money and how that does and doesn't affect what we recommend.",
     "How we earn, and what that doesn't change", "Plain answers about affiliate links on this site.", "Last updated December 2026", DISC)

# ---------- Privacy ----------
PRIV = """
<p>We collect as little as we can. Here is everything this site does with your information.</p>
<h2>The bag checker</h2>
<p>Your bag size and airline choices are saved only in your own browser, so the checker remembers them next time. They are never sent to us.</p>
<h2>Email updates</h2>
<p>If you sign up for email updates, we keep your email address to send you bag-rule changes and guides. Every email has an unsubscribe link, and you can ask us to delete your address at any time.</p>
<h2>Services we use</h2>
<ul>
<li><b>Hosting:</b> the site runs on Cloudflare, which processes basic technical data such as IP addresses to deliver and protect the site.</li>
<li><b>Fonts:</b> our typefaces load from Google Fonts, which receives your IP address when the page loads.</li>
<li><b>Affiliate links:</b> if you click a partner link, that retailer may set its own cookies to track the referral. Their privacy policies apply on their sites.</li>
</ul>
<p>We don't sell your information, and we don't run advertising trackers.</p>
<h2>Your rights</h2>
<p>You can ask what we hold about you, ask us to correct it, or ask us to delete it. Email <b>hello@carryonandpoints.com</b>.</p>
"""
page("privacy", "Privacy policy",
     "What Carry-on and Points collects, why, and how to have it deleted.",
     "Privacy", "What we collect, which is very little, and why.", "Last updated December 2026", PRIV)

# ---------- Guide: carry-ons that fit 22 x 14 x 9 ----------
CARRY = """
<div class="short">
<p><b>The short answer.</b> American, Delta, United, JetBlue and Alaska all allow a carry-on up to 22 × 14 × 9 inches (56 × 36 × 23 cm), wheels and handles included. "Airline approved" on a label doesn't mean a bag meets that. Check the overall size, not the case size. These three meet it on their makers' own numbers.</p>
</div>

<h2>Three carry-ons that fit, compared</h2>
<p>Compared on each maker's published overall size, which includes wheels and handles. We haven't packed and flown with these; when we do, this page will say so.</p>

<div class="bag">
<span class="label">Compared by published size</span>
<h3>Travelpro Maxlite 5 Compact Carry-On Spinner</h3>
<div class="spec"><span>Size: <b>22 × 14 × 9 in</b> (55.9 × 35.6 × 22.9 cm)</span><span>Weight: <b>5.1 lb</b></span><span>Capacity: <b>38 L</b></span></div>
<p><b>Best value and lightest.</b> Soft-sided, light enough that it barely counts against a weight limit, and Travelpro says it's tested in the sizers and bins of the major US airlines.</p>
<p><b>Watch for:</b> it expands by up to 2 inches. Expanded, it's over the limit. Keep the expansion zipped when you fly.</p>
<p><a class="buy" href="https://www.amazon.com/dp/B0BNQVZGZC?tag=carryonpoints-20" rel="sponsored nofollow noopener" target="_blank">Check price on Amazon</a></p>
<div class="scroll"><table data-bag="55.9,35.6,22.9" data-name="Maxlite 5 Compact"></table></div>
<p class="src">Size, weight and capacity from <a href="https://travelpro.com/products/maxlite%C2%AE-5-compact-carry-on-expandable-spinner">Travelpro</a>.</p>
</div>

<div class="bag">
<span class="label">Compared by published size</span>
<h3>Samsonite Omni 2 Global Carry-On Spinner</h3>
<div class="spec"><span>Size: <b>22 × 14 × 9 in</b> including wheels</span><span>Weight: <b>about 7.5 lb</b></span></div>
<p><b>Best hard shell under the limit.</b> Polycarbonate shell, four spinner wheels and a built-in USB port.</p>
<p><b>Watch for:</b> Samsonite sells the Omni 2 in several sizes with similar names. Before you buy, check that the listed overall size is 22 × 14 × 9 inches.</p>
<p><a class="buy" href="https://www.amazon.com/dp/B08BX8TDB3?tag=carryonpoints-20" rel="sponsored nofollow noopener" target="_blank">Check price on Amazon</a></p>
<div class="scroll"><table data-bag="55.9,35.6,22.9" data-name="Omni 2 Global"></table></div>
<p class="src">Size and weight from the <a href="https://www.backpacks4less.com/collections/samsonite-winfield-2/products/samsonite-omni-2-global-carry-on-spinner-luggage-compact-size-for-international-travel-airline-approved-features-expandable-polycarbonate-shell-360-wheels-usb-power-hub-silver">product listing</a>; confirm on Samsonite's site before buying.</p>
</div>

<div class="bag">
<span class="label">Compared by published size</span>
<h3>Briggs &amp; Riley Baseline Essential 22" Carry-On</h3>
<div class="spec"><span>Size: <b>22 × 14 × 9 in</b> (55.9 × 35.6 × 22.9 cm), expands to 11.5 in deep</span><span>Weight: <b>10 lb</b></span><span>Capacity: <b>37–48 L</b></span></div>
<p><b>The buy-once pick.</b> Ballistic nylon and a compression system that expands for the trip home. The most expensive bag here, and the most heavily built.</p>
<p><b>Watch for:</b> at 10 lb it's heavy, which matters on airlines with an 8 kg limit. Like the Travelpro, it's only within limits when not expanded.</p>
<p><a class="buy" href="https://www.amazon.com/dp/B0HFXLD2B1?tag=carryonpoints-20" rel="sponsored nofollow noopener" target="_blank">Check price on Amazon</a></p>
<div class="scroll"><table data-bag="55.9,35.6,22.9" data-name="Baseline Essential 22"></table></div>
<p class="src">Size, weight and capacity from <a href="https://briggs-riley.com/products/essential-carry-on-spinner">Briggs &amp; Riley</a>.</p>
</div>

<h2>Popular carry-ons that are over on paper</h2>
<p>These are good bags that many people fly with without trouble. They're listed because, by their makers' own measurements, they're over the 22 × 14 × 9 limit, so a strict gate can stop them.</p>
<div class="scroll"><table>
<thead><tr><th>Bag</th><th>Published size</th><th>Over by</th></tr></thead>
<tbody>
<tr><td>Away The Carry-On 3</td><td class="n">22.1 × 14.5 × 9.1 in</td><td>0.5 in too wide, 0.1 in too tall and too deep</td></tr>
<tr><td>Samsonite Freeform Carry-On</td><td class="n">23 × 15 × 10 in</td><td>1 in on every side</td></tr>
<tr><td>Solgaard Carry-On Closet (22.4 in)</td><td class="n">22.4 × 14.6 × 9.6 in</td><td>0.4 to 0.6 in on every side</td></tr>
</tbody></table></div>
<p class="src">Sizes from <a href="https://www.awaytravel.com/pages/compare-carry-ons">Away</a>, <a href="https://shop.samsonite.com/luggage/carry-on-luggage/freeform-carry-on-spinner/782551041.html">Samsonite</a> and <a href="https://solgaardhelpcenter.gorgias.help/en-US/what-are-the-dimensions-and-weights-of-each-piece-of-luggage-115698">Solgaard</a>.</p>

<h2>Flying to Europe too?</h2>
<p>A 22 × 14 × 9 inch bag fits British Airways, but Air France, KLM and Lufthansa allow 55 cm of height, so a 56 cm bag is just over. Ryanair's paid overhead bag allows only 20 cm of depth. Put your trip into the <a href="/#checker">bag checker</a> to see the one size that clears every airline.</p>
<a class="cta" href="/#checker">Open the bag checker</a>
"""

FIT_SCRIPT_CI = FIT_SCRIPT.replace("a.pi", "a.ci").replace("under-seat size", "overhead carry-on size")

page("guides/carry-ons-that-fit-22x14x9",
     "Carry-ons that fit 22 x 14 x 9",
     "Many carry-ons sold as airline approved are over the 22 x 14 x 9 inch US limit. Three that truly fit, checked against 15 airlines, and popular bags that don't.",
     "Carry-ons that really fit the 22 × 14 × 9 inch limit",
     "\"Airline approved\" on the label isn't a size. Three bags that meet the US carry-on limit on their makers' own numbers, and popular ones that miss it.",
     "Last checked December 2026",
     CARRY, scripts=FIT_SCRIPT_CI)

# ---------- Shared data: airlines and bags ----------
import json, math
AIRLINES = [
 dict(n="American",s="american-airlines",full="American Airlines",r="United States",ci=[56,36,23],pi=[45,35,20],w="Carry-on included even on Basic Economy.",
  u="https://www.aa.com/i18n/travel-info/baggage/carry-on-baggage.jsp",
  f=["Every fare, Basic Economy included, comes with one carry-on and one personal item.","American publishes no weight limit for either bag.","On regional American Eagle flights, a bag bigger than the personal item size is tagged and checked at the plane door."]),
 dict(n="Delta",s="delta",full="Delta Air Lines",r="United States",ci=[56,36,23],pi=None,w="Under-seat bag has no set size; it must fit under the seat.",
  u="https://www.delta.com/us/en/baggage/carry-on-baggage",
  f=["Every fare, Basic Economy included, comes with one carry-on and one personal item.","The personal item has no set size. It only has to fit under the seat in front of you.","Delta sets no weight limit on most routes. On small Delta Connection planes with 50 seats or fewer, only the personal item stays with you and the carry-on is checked at the plane for free."]),
 dict(n="United",s="united-airlines",full="United Airlines",r="United States",ci=[56,36,23],pi=[43,25,22],w="Basic Economy is under-seat bag only on most domestic routes.",
  u="https://www.united.com/carryonbaggage",
  f=["Standard fares include one carry-on and one personal item.","Basic Economy on many routes is personal item only, and United's personal item size is one of the smallest in the US at 17 × 10 × 9 inches.","United publishes no weight limit for cabin bags."]),
 dict(n="Southwest",s="southwest",full="Southwest Airlines",r="United States",ci=[61,41,25],pi=[41,34,20],w="Most generous overhead size of the big US airlines.",
  u="https://support.southwest.com/helpcenter/article/carryon-baggage-policy",
  f=["Every fare includes one carry-on and one personal item.","At 24 × 16 × 10 inches, Southwest's overhead size is the largest of the big US airlines, so nearly any carry-on fits.","Southwest publishes no weight limit for cabin bags."]),
 dict(n="JetBlue",s="jetblue",full="JetBlue",r="United States",ci=[56,36,23],pi=[43,33,20],w="Carry-on included even on Blue Basic.",
  u="https://www.jetblue.com/help/carry-on-bags",
  f=["Every fare, Blue Basic included, comes with one carry-on and one personal item.","JetBlue publishes no weight limit, but you must be able to lift your bag into the bin yourself."]),
 dict(n="Alaska",s="alaska-airlines",full="Alaska Airlines",r="United States",ci=[56,36,23],pi=None,w="Under-seat bag has no set size.",
  u="https://www.alaskaair.com/content/travel-info/baggage/baggage-carryon",
  f=["Every fare includes one carry-on and one personal item.","The personal item has no set size. It only has to fit under the seat in front of you.","Alaska publishes no weight limit for cabin bags."]),
 dict(n="Frontier",s="frontier",full="Frontier Airlines",r="United States",ci=[61,41,25],ciKg=16,pi=[46,36,20],w="Overhead bag is paid on most fares; under-seat bags are sized at boarding.",
  u="https://www.flyfrontier.com/travel/travel-info/bag-options/",
  f=["The basic fare includes only the personal item. The overhead carry-on is paid, and it costs less when you add it at booking than at the airport.","The paid carry-on can be up to 24 × 16 × 10 inches and must weigh under 35 lb (16 kg).","Frontier checks personal items at the gate, so the 18 × 14 × 8 inch limit is the one to respect."]),
 dict(n="Air Canada",s="air-canada",full="Air Canada",r="Canada",ci=[55,40,23],pi=[43,33,16],w="Economy Basic is personal item only on North American routes.",
  u="https://www.aircanada.com/ca/en/aco/home/plan/baggage/carry-on.html",
  f=["Economy Basic tickets bought since January 3, 2025 include only the personal item on flights within Canada and to or from the US, Mexico, Central America and the Caribbean.","At 16 cm deep, Air Canada's personal item is one of the thinnest anywhere, so most under-seat backpacks are too deep.","There is no weight limit, and Air Canada uses automated bag sizers at many airports."]),
 dict(n="British Airways",s="british-airways",full="British Airways",r="Europe",ci=[56,45,25],ciKg=23,pi=[40,30,15],piKg=23,w="Overhead bag included on every fare, even Economy Basic.",
  u="https://www.britishairways.com/en-ca/information/baggage-essentials",
  f=["Every ticket, Economy Basic included, comes with a cabin bag and a handbag.","Each bag can weigh up to 23 kg, as long as you can lift it into the locker yourself. That is the most generous weight rule in Europe."]),
 dict(n="Air France",s="air-france",full="Air France",r="Europe",ci=[55,35,25],ciKg=12,pi=[40,30,15],w="12 kg is for both bags combined; Basic fares are small bag only.",
  u="https://wwws.airfrance.co.uk/information/bagages/bagage-cabine-soute",
  f=["In Economy, the cabin bag and the small bag together can weigh no more than 12 kg.","Some Economy fares include no cabin bag, only the small bag. You can buy the cabin bag as an extra.","At 35 cm wide, Air France's cabin bag limit is narrower than most European airlines' 40 cm."]),
 dict(n="KLM",s="klm",full="KLM",r="Europe",ci=[55,35,25],ciKg=12,pi=[40,30,15],w="Economy Basic is under-seat bag only.",
  u="https://www.klm.com/information/baggage/hand-baggage-allowance",
  f=["Economy Light, Standard and Flex include a cabin bag and a small bag, up to 12 kg combined.","Economy Basic includes only the small bag.","Like Air France, KLM's cabin bag limit is 35 cm wide, narrower than most."]),
 dict(n="Lufthansa",s="lufthansa",full="Lufthansa",r="Europe",ci=[55,40,23],ciKg=8,pi=[40,30,15],w="Economy Basic on European routes is under-seat bag only.",
  u="https://www.lufthansa.com/gb/en/carry-on-baggage",
  f=["Economy Basic on short and medium-haul flights includes only the personal item.","Other Economy fares add one carry-on of up to 8 kg, one of the lowest weight limits on a full-service airline."]),
 dict(n="Ryanair",s="ryanair",full="Ryanair",r="Europe",ci=[55,40,20],ciKg=10,pi=[40,30,20],w="Overhead bag needs Priority; the free bag is sized strictly.",
  u="https://help.ryanair.com/hc/en-gb/articles/12888036565521",
  f=["Every fare includes one small personal bag of up to 40 × 30 × 20 cm, which must fit under the seat.","The overhead bag of up to 55 × 40 × 20 cm and 10 kg comes only with Priority & 2 Cabin Bags.","Bags that don't fit Ryanair's sizer are refused at the gate or moved to the hold for a fee."]),
 dict(n="easyJet",s="easyjet",full="easyJet",r="Europe",ci=[56,45,25],ciKg=15,pi=[45,36,20],piKg=15,w="Most generous free under-seat bag of the budget airlines.",
  u="https://www.easyjet.com/en/help/baggage/cabin-bags",
  f=["Every fare includes one under-seat bag of up to 45 × 36 × 20 cm and 15 kg, the most generous free bag of the budget airlines.","The large cabin bag of up to 56 × 45 × 25 cm and 15 kg is paid, or included with easyJet Plus membership and the Inclusive Plus fare. Booking an Up Front or Extra Legroom seat on its own does not include it."]),
 dict(n="Wizz Air",s="wizz-air",full="Wizz Air",r="Europe",ci=[55,40,23],ciKg=10,pi=[40,30,20],piKg=10,w="Overhead bag needs Wizz Priority.",
  u="https://wizzair.com/en-gb/help-centre/booking-information-and-services/baggage/baggage-allowance/cabin-baggage",
  f=["Every fare includes one under-seat bag of up to 40 × 30 × 20 cm and 10 kg.","The overhead trolley bag of up to 55 × 40 × 23 cm and 10 kg comes only with Wizz Priority or a bundle that includes it."]),
]
BAGS = [
 dict(n="CabinZero Classic 28L",u=1,k="Under-seat backpack",d=[39,29.5,20],w="0.6 kg",a="B0F3DC34G6",p="Opens flat like a suitcase and sits a centimetre inside the Ryanair frame, so a full bag still fits."),
 dict(n="S-ZONE canvas weekender",u=1,k="Soft weekender",d=[45,30,22],a="B07GSRJFY4",me=1,p="A soft canvas bag that squeezes into overhead bins almost everywhere. Packed light, it can pass as an under-seat bag on some airlines."),
 dict(n="Solgaard Carry-On Closet Lite",k="Hard-shell carry-on",d=[52.8,34,22.9],a="B0DZCL7C4N",p="The smaller Solgaard, with the same hanging shelves inside. Its listed size is under the overhead limit at most airlines we track. Ryanair's 20 cm depth limit is the exception."),
 dict(n="Travelpro Maxlite 5 Compact Carry-On",k="Softside carry-on",d=[55.9,35.6,22.9],a="B0BNQVZGZC",p="Travelpro's lightest carry-on, listed at 22 × 14 × 9 inches with wheels and handles. On Amazon it is the 20-inch size. Like most expandable bags, it only stays within limits when not expanded."),
 dict(n="Samsonite Omni 2 Carry-On",k="Hard-shell carry-on",d=[55.9,35.6,22.9],w="about 3.4 kg",a="B08BX8TDB3",p="Polycarbonate shell, four spinner wheels and a listed size of 22 × 14 × 9 inches. Samsonite sells several Omni 2 sizes, so check the size on the listing."),
 dict(n="Briggs & Riley Baseline Essential 22",k="Softside carry-on",d=[55.9,35.6,22.9],w="4.5 kg",a="B0HFXLD2B1",p="Ballistic nylon and a compression system for the trip home. Heavy, which matters on airlines with an 8 kg limit, and only within limits when not expanded."),
 dict(n="Solgaard Carry-On Closet (22.4 in)",k="Hard-shell carry-on",d=[57,37,24],a="B0HB5SFJD6",me=1,p="The full-size Solgaard with shelves that hang in the closet. On paper it is about a centimetre over most overhead limits."),
 dict(n="Samsonite Freeform Carry-On",k="Hard-shell carry-on",d=[58.4,38.1,24.8],a="B07BKLHKD9",me=1,p="Sold as airline approved, yet Samsonite's own size is 2.4 cm taller than the common limit. The exact gap this site exists to show."),
]
TAG = "carryonpoints-20"
exec(open("/home/claude/cop-build/figures.py").read())
DATA_V = "20261204"
def js_airlines():
    keys=["n","s","r","ci","ciKg","pi","piKg","w"]
    rows=[json.dumps({k:a[k] for k in keys if k in a and a[k] is not None} | ({"pi":None} if a["pi"] is None else {}),ensure_ascii=False) for a in AIRLINES]
    return "/* Airline bag limits in cm (height, width, depth). Last checked: December 2026. Generated by build.py; edit there. */\nwindow.AIRLINES_CHECKED=\"December 2026\";\nwindow.AIRLINES=[\n"+",\n".join(rows)+"\n];\n"
(SITE/"data"/"airlines.js").write_text(js_airlines())
def over(bag,lim):
    b=sorted(bag,reverse=True); l=sorted(lim,reverse=True); w=0; wi=0
    for i in range(3):
        o=b[i]-l[i]
        if o>w: w=o; wi=i
    return f"{round(w,1):g} cm too {['long','wide','deep'][wi]}" if w>0.05 else ""
inch=lambda d:" × ".join(f"{x/2.54:.1f}".rstrip("0").rstrip(".") for x in d)
cm=lambda d:" × ".join(f"{x:g}" for x in d)
def buy(a): return f'<a class="buy" href="https://www.amazon.com/dp/{a}?tag={TAG}" rel="sponsored nofollow noopener" target="_blank">Check price on Amazon</a>'

# ---------- Airline pages ----------
for A_ in AIRLINES:
    nm=A_["full"]
    ci,pi=A_["ci"],A_["pi"]
    rows=f'<tr><td>Overhead carry-on</td><td class="n">{cm(ci)} cm<br><span class="mut">{inch(ci)} in</span></td><td>{str(A_["ciKg"])+" kg" if A_.get("ciKg") else "No published limit"}</td></tr>'
    rows+=f'<tr><td>Under-seat bag</td><td class="n">'+(f'{cm(pi)} cm<br><span class="mut">{inch(pi)} in</span>' if pi else "No set size; must fit under the seat")+f'</td><td>{str(A_["piKg"])+" kg" if A_.get("piKg") else ("Counts toward the "+str(A_["ciKg"])+" kg" if A_["n"] in ("Air France","KLM") else "No published limit")}</td></tr>'
    fits_ci=[b for b in BAGS if not over(b["d"],ci)]
    fits_pi=[b for b in BAGS if b.get("u") and pi and not over(b["d"],pi)]
    miss=[(b,over(b["d"],ci)) for b in BAGS if over(b["d"],ci) and not b.get("u")]
    def card(b,label):
        me=' <span class="label mine">I travel with this</span>' if b.get("me") else ""
        return f'<li><b>{b["n"]}</b>{me}<br><span class="mut">{b["k"]}, {cm(b["d"])} cm. {label}</span><br>{buy(b["a"])}</li>'
    body=f'<p>Here is what {nm} allows in the cabin, measured the way the airline measures it: the full bag, wheels and handles included. Every figure comes from {nm}\'s own baggage page, linked at the bottom.</p>'
    body+=f'<div class="scroll"><table><thead><tr><th>Bag</th><th>Maximum size</th><th>Weight</th></tr></thead><tbody>{rows}</tbody></table></div>'+fig_airline(ci,pi,nm)
    body+='<h2>The fare rules that catch people</h2><ul>'+"".join(f"<li>{x}</li>" for x in A_["f"])+'</ul>'
    if A_["r"]=="Europe":
        body+='<p class="note"><span>The EU is changing cabin bag rules from October 2027. <a href="/guides/eu-cabin-bag-rules-2027/">What changes and what to buy now</a>.</span></p>'
    body+=f'<h2>Bags that fit {nm}</h2>'
    if fits_ci:
        body+=f'<h3>As your overhead carry-on</h3><ul class="fitlist">'+"".join(card(b,"Within the overhead limit.") for b in fits_ci)+'</ul>'
    if fits_pi:
        body+=f'<h3>As your under-seat bag</h3><ul class="fitlist">'+"".join(card(b,"Within the under-seat limit.") for b in fits_pi)+'</ul>'
    if miss:
        body+=f'<h3>Popular carry-ons that are too big for {nm}</h3><ul>'+"".join(f'<li>{b["n"]}: {m}</li>' for b,m in miss)+'</ul>'
    body+=f'<p>Flying more than one airline on this trip? The <a href="/#checker">bag checker</a> tests your own bag against every airline at once, and the <a href="/bags/">bag finder</a> shows which bags fit all of them.</p>'
    body+=f'<p class="src">Limits from <a href="{A_["u"]}" rel="nofollow noopener">{nm}\'s baggage page</a>, last checked December 2026. Airlines change these rules, so confirm with {nm} before you fly. Links to Amazon may earn us a commission. <a href="/disclosure/">How we earn</a>.</p>'
    title=f"{nm} carry-on size and personal item limits"
    desc=f"{nm} carry-on size: {cm(ci)} cm ({inch(ci)} in). Under-seat bag: "+(f"{cm(pi)} cm ({inch(pi)} in)" if pi else "no set size")+". Fare rules, weight limits and bags that fit, checked December 2026."
    page(f"airlines/{A_['s']}", title, desc, f"{nm} carry-on and personal item size", f"Overhead bag up to {cm(ci)} cm ({inch(ci)} in). "+(f"Under-seat bag up to {cm(pi)} cm ({inch(pi)} in)." if pi else "The under-seat bag has no set size."), "Last checked December 2026", body, extra_head=FIG_CSS)

# ---------- Airlines index ----------
idx='<p>Pick your airline for its exact cabin bag sizes, the fare rules that catch people, and the bags that fit.</p>'
for reg in ["United States","Canada","Europe"]:
    idx+=f'<h2>{reg}</h2><ul class="alist">'+"".join(f'<li><a href="/airlines/{a["s"]}">{a["full"]}</a> <span class="mut">overhead {cm(a["ci"])} cm</span></li>' for a in AIRLINES if a["r"]==reg)+'</ul>'
idx+='<p class="src">All limits last checked December 2026 against each airline\'s own baggage page.</p>'
page("airlines","Carry-on size limits by airline","Carry-on and personal item size limits for 15 US, Canadian and European airlines, with fare rules and bags that fit. Checked December 2026.","Carry-on size limits by airline","Exact cabin bag sizes for 15 airlines, checked against each airline's own baggage page.","Last checked December 2026",idx)

import shutil
for A_ in AIRLINES:
    d=SITE/"airlines"/A_["s"]
    (d/"index.html").replace(SITE/"airlines"/(A_["s"]+".html")); shutil.rmtree(d)

exec(open("/home/claude/cop-build/bagpages.py").read())
exec(open("/home/claude/cop-build/pointspages.py").read())
# ---------- Bag finder ----------
BAGS_BODY = """
<p>Pick every airline on your trip. Each bag below is checked against all of them, as a free under-seat bag and as an overhead carry-on, using the bag's full published size with wheels and handles. Bags that fit your whole trip come first.</p>
<div class="finder">
  <p class="fl">Your airlines</p>
  <div class="chips" id="fchips"></div>
  <label class="only"><input type="checkbox" id="fonly"> Only show bags that fit every airline I picked</label>
</div>
<div id="flist"></div>
<p class="src">Sizes come from each brand's or retailer's listing and were last checked December 2026. Makers change bags without notice, so confirm the listed size before you buy. Links to Amazon may earn us a commission at no cost to you. <a href="/disclosure/">How we earn</a>.</p>
"""
BAGS_SCRIPT = """<script src="/data/airlines.js?v=20261204"></script>
<script>
{
const A=window.AIRLINES||[];
const T="carryonpoints-20";
const B="""+json.dumps(BAGS,ensure_ascii=False)+""";
const DEF={mode:"ci",unit:"cm",bag:[55,35,23],kg:"",sel:["American","Lufthansa","Ryanair"]};
let st=DEF;try{const s=JSON.parse(localStorage.getItem("cop-state")||"null");if(s&&Array.isArray(s.sel))st=Object.assign({},DEF,s)}catch(e){}
let only=false;
const $=id=>document.getElementById(id);
const esc=t=>String(t).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const save=()=>{try{localStorage.setItem("cop-state",JSON.stringify(st))}catch(e){}};
function over(bag,lim){const b=[...bag].sort((x,y)=>y-x),l=[...lim].sort((x,y)=>y-x);let w=0,wi=0;b.forEach((v,i)=>{const o=v-l[i];if(o>w){w=o;wi=i}});return w>0.05?`${Math.round(w*10)/10} cm too ${["long","wide","deep"][wi]}`:""}
function check(d,m){const ok=[],no=[];A.filter(a=>st.sel.includes(a.n)).forEach(a=>{const l=a[m];if(!l){ok.push(a.n);return}const o=over(d,l);o?no.push(a.n+" ("+o+")"):ok.push(a.n)});return{ok,no}}
function strict(m){const ls=A.filter(a=>st.sel.includes(a.n)&&a[m]).map(a=>[...a[m]].sort((x,y)=>y-x));if(!ls.length)return null;return[0,1,2].map(i=>Math.min(...ls.map(l=>l[i])))}
function pic(d,lim){const k=1.6,b=[...d].sort((x,y)=>y-x),H=b[0]*k,W=b[1]*k;let L="";if(lim){L=`<rect x="${70-lim[1]*k/2}" y="${108-lim[0]*k}" width="${lim[1]*k}" height="${lim[0]*k}" fill="none" stroke="#121417" stroke-dasharray="5 4" stroke-width="1.5"/>`}
return `<svg viewBox="0 0 140 112" role="img" aria-label="Bag outline drawn to scale against the strictest overhead size on your trip"><line x1="4" y1="108" x2="136" y2="108" stroke="#d8d2c4" stroke-width="2"/><rect x="${70-W/2}" y="${108-H}" width="${W}" height="${H}" rx="6" fill="#ffcc00" stroke="#121417" stroke-width="1.5"/>${L}</svg>`}
function line(r,label){if(!st.sel.length)return"";if(!r.no.length)return `<div class="ok">✓ ${label}: fits all ${r.ok.length}</div>`;return `<div class="${r.ok.length?"part":"bad"}">${r.ok.length?"Partly":"✗"} ${label}: too big for ${esc(r.no.join(", "))}</div>`}
function render(){
$("fchips").innerHTML=A.map(a=>`<button class="chip" data-a="${esc(a.n)}" aria-pressed="${st.sel.includes(a.n)}">${esc(a.n)}</button>`).join("");
const lim=strict("ci");
const rows=B.map(b=>{const ci=check(b.d,"ci"),pi=check(b.d,"pi");return{b,ci,pi,score:(ci.no.length?0:2)+(b.u&&!pi.no.length?1:0)}}).sort((x,y)=>y.score-x.score);
$("flist").innerHTML=rows.filter(r=>!only||!r.ci.no.length||(r.b.u&&!r.pi.no.length)).map(({b,ci,pi})=>`<div class="bag fb"><div class="pic">${b.img?`<img src="${b.img}" alt="${esc(b.n)}" loading="lazy">`:pic(b.d,lim)}</div><div class="body">${b.me?'<span class="label mine">I travel with this</span> ':""}<h3>${esc(b.n)}</h3><div class="spec"><span>${esc(b.k)}</span><span>Size: <b>${b.d.join(" × ")} cm</b> (${b.d.map(x=>(x/2.54).toFixed(1)).join(" × ")} in)</span>${b.w?`<span>Weight: <b>${esc(b.w)}</b></span>`:""}</div><p>${esc(b.p)}</p>${line(ci,"Overhead carry-on")}${b.u?line(pi,"Free under-seat bag"):""}${b.a?`<a class="buy" href="https://www.amazon.com/dp/${b.a}?tag=${T}" rel="sponsored nofollow noopener" target="_blank">Check price on Amazon</a>`:""}</div></div>`).join("")||'<p>No bag on this page fits every airline you picked. Try the <a href="/#checker">bag checker</a> with your own bag.</p>';
}
document.addEventListener("click",e=>{const c=e.target.closest(".chip");if(!c)return;const n=c.dataset.a;st.sel=st.sel.includes(n)?st.sel.filter(x=>x!=n):[...st.sel,n];save();render()});
$("fonly").addEventListener("change",e=>{only=e.target.checked;render()});
render();
}
</script>"""

page("bags",
     "Bags that fit your airlines",
     "Pick the airlines on your trip and see which carry-ons and under-seat bags fit all of them, checked against each airline's published size limits.",
     "Bags that fit every flight on your trip",
     "Choose your airlines. Every bag is checked against each one, overhead and under the seat, using its full size with wheels and handles.",
     "Last checked December 2026",
     SEARCH+BAGS_BODY+ALL_BAGS, scripts=BAGS_SCRIPT+SEARCH_JS, extra_head=SEARCH_CSS)


# ---------- My bags ----------
MY = [
 dict(t="Kono Travel Backpack 24L",k="Under-seat bag, for budget airlines",d=[40,30,20],m="pi",p="Bought for Ryanair. Built exactly to the free-bag frame and weighs half a kilo, so it does its one job well."),
 dict(t="S-ZONE canvas weekender",a="B07GSRJFY4",k="Soft duffel",d=[45,30,22],m="ci",p="A soft canvas weekender. Fits overhead almost everywhere, and squeezes a little when a sizer is tight."),
 dict(t="Solgaard Carry-On Closet (22.4 in)",a="B0HB5SFJD6",k="Hard-shell carry-on",d=[57,37,24],m="ci",p="The one with shelves that hang in the closet. On paper it's about a centimetre over most airlines' limit. I've taken it on most airlines with no problem."),
 dict(t="Samsonite Freeform Carry-On",a="B07BKLHKD9",k="Hard-shell carry-on",d=[58.4,38.1,24.8],m="ci",p="Sold as \"airline approved.\" Samsonite's own measurements put it 2.4 cm over the standard US limit. I've still taken it on most airlines with no problem. The budget airlines are where I wouldn't risk it."),
]
STRICT = {"Ryanair","Wizz Air","Frontier","easyJet"}
def tiers(d,m):
    ok,line,no=[],[],[]
    for a in AIRLINES:
        lim=a[m]
        if not lim: continue
        b=sorted(d,reverse=True); l=sorted(lim,reverse=True)
        w=max(b[i]-l[i] for i in range(3))
        if w<=0.05: ok.append(a["n"])
        elif w<=2.5 and a["n"] not in STRICT: line.append(f'{a["n"]} (+{round(w,1):g} cm)')
        else: no.append(f'{a["n"]} (+{round(w,1):g} cm)')
    return ok,line,no
mb='<p>These are the bags I actually fly with, run through the same airline limits as the <a href="/#checker">bag checker</a>. Sizes are each maker\'s published outside measurements, wheels and handles included.</p>'
mb+='<p>A note on reading the results. Full-service airlines rarely put a carry-on in the sizer unless the flight is packed or the bag looks big, so a centimetre or two over usually goes unnoticed. Budget airlines like Ryanair, Wizz Air, easyJet and Frontier size bags at the gate, and that is where being over costs you.</p>'
mb+='<ul class="tierkey"><li><b class="t-ok">Fits</b> Inside the published limit.</li><li><b class="t-line">On the line</b> Up to 2.5 cm over at an airline that rarely checks.</li><li><b class="t-no">Don\'t risk it</b> Further over, or at an airline that measures at the gate.</li></ul>'
for b in MY:
    ok,line,no=tiers(b["d"],b["m"])
    what="free under-seat bag" if b["m"]=="pi" else "overhead carry-on"
    mb+=f'<div class="mybag"><h2>{b["t"]}</h2><p class="mut">{b["k"]}, {cm(b["d"])} cm ({inch(b["d"])} in). Checked as {"a" if b["m"]=="pi" else "an"} {what}.</p><p>{b["p"]}</p><ul class="tiers">'
    if ok: mb+=f'<li><b class="t-ok">Fits</b> {", ".join(ok)}</li>'
    if line: mb+=f'<li><b class="t-line">On the line</b> {", ".join(line)}</li>'
    if no: mb+=f'<li><b class="t-no">Don\'t risk it</b> {", ".join(no)}</li>'
    mb+='</ul>'+(buy(b["a"]) if b.get("a") else "")+'</div>'
mb+='<p class="src">Airline limits last checked December 2026. Confirm with your airline before you fly. Links to Amazon may earn us a commission at no cost to you. <a href="/disclosure/">How we earn</a>.</p>'
MY_HEAD='<style>.tierkey,.tiers{list-style:none;padding:0;margin:12px 0;display:grid;gap:8px}.tierkey b,.tiers b{display:inline-block;min-width:118px;font-weight:800}.t-ok{color:var(--ok)}.t-line{color:#9a6a00}.t-no{color:var(--no)}@media(prefers-color-scheme:dark){.t-line{color:#ffcc00}}.mybag{border-top:2px solid var(--ink);padding-top:14px;margin-top:28px}.mybag h2{margin-top:0}</style>'
page("my-bags","The bags I actually travel with","Four bags I fly with, checked against 15 airlines' cabin bag limits: which fit, which are on the line, and where not to risk it.","The bags I actually travel with","My own bags against 15 airlines' limits, and where being a centimetre over actually matters.","Last checked December 2026",mb,extra_head=MY_HEAD)

# ---------- Tool: flight delay compensation checker ----------
# When an AirHelp (or other claims company) affiliate link is approved, it goes in the
# "Want someone else to handle it?" section below, with rel="sponsored nofollow noopener".
DELAY = """
<div class="region" role="tablist" aria-label="Where was your flight?">
<button type="button" role="tab" data-r="eu" aria-selected="true" aria-controls="pane-eu">Europe and UK flights</button>
<button type="button" role="tab" data-r="us" aria-selected="false" aria-controls="pane-us">US flights</button>
</div>

<div class="pane" id="pane-eu" role="tabpanel">
<div class="short">
<p><b>The short answer.</b> If your flight left from Europe or the UK, or flew into Europe on a European airline, and you reached your final destination 3 or more hours late, the airline may owe you <b>€250 to €600</b> per person (<b>£220 to £520</b> on UK flights). It doesn't matter what you paid for the ticket. Weather and air traffic control problems don't count; technical faults and crew problems usually do.</p>
</div>

<h2>Check a flight from Europe or the UK</h2>
<div class="dc" id="dc">
  <div class="q"><span class="lab">Where did your flight leave from?</span>
    <div class="chips" data-k="dep"><button type="button" class="chip" data-v="eu">EU, Iceland, Norway or Switzerland</button><button type="button" class="chip" data-v="uk">United Kingdom</button><button type="button" class="chip" data-v="other">Somewhere else</button></div></div>
  <div class="q"><span class="lab">Where did it land?</span>
    <div class="chips" data-k="arr"><button type="button" class="chip" data-v="eu">EU, Iceland, Norway or Switzerland</button><button type="button" class="chip" data-v="uk">United Kingdom</button><button type="button" class="chip" data-v="other">Somewhere else</button></div></div>
  <div class="q"><span class="lab">Where is the airline based?</span>
    <div class="chips" data-k="al"><button type="button" class="chip" data-v="eu">EU, Iceland, Norway or Switzerland</button><button type="button" class="chip" data-v="uk">United Kingdom</button><button type="button" class="chip" data-v="other">Somewhere else</button></div>
    <p class="hint">Ryanair, Lufthansa, TAP and Air France are EU airlines. British Airways and Jet2 are UK airlines. United, Delta and Emirates are neither.</p></div>
  <div class="q"><span class="lab">How far was the whole trip, start to final destination?</span>
    <div class="chips" data-k="dist"><button type="button" class="chip" data-v="s">Under 1,500 km</button><button type="button" class="chip" data-v="m">1,500 to 3,500 km</button><button type="button" class="chip" data-v="l">Over 3,500 km</button></div>
    <p class="hint">Not sure? London to Paris or Porto to Madrid is under 1,500 km. London to Athens or Lisbon to Berlin is 1,500 to 3,500 km. Any flight across the Atlantic is over 3,500 km.</p></div>
  <div class="q"><span class="lab">How late did you reach your final destination?</span>
    <div class="chips" data-k="late"><button type="button" class="chip" data-v="u3">Less than 3 hours</button><button type="button" class="chip" data-v="3to4">3 to 4 hours</button><button type="button" class="chip" data-v="4p">4 hours or more</button></div>
    <p class="hint">Count from the time on your ticket to when the plane's door opened at your last stop, not when you landed or got your bags.</p></div>
  <div class="q"><span class="lab">What did the airline say caused it?</span>
    <div class="chips" data-k="cause"><button type="button" class="chip" data-v="airline">Technical fault, crew or the airline's own staff striking</button><button type="button" class="chip" data-v="ext">Bad weather, air traffic control or a security problem</button><button type="button" class="chip" data-v="unk">Not sure</button></div></div>
  <div class="verdictbox" id="dcout" aria-live="polite"><p class="mut">Answer the questions above to see what you may be owed.</p></div>
</div>

<h2>How to claim it yourself, for free</h2>
<ol>
<li><b>Write to the airline.</b> Use its claims or complaints form, or email. Include your names, booking reference, flight number, date, how late you arrived, and the amount. The letter below has it all.</li>
<li><b>Keep proof.</b> Your boarding pass, booking email and anything the airline sent about the delay. A photo of the arrivals board helps.</li>
<li><b>Give it time, then escalate.</b> If the airline says no or doesn't answer within 2 months, you can complain to the national passenger rights body in the country where it happened (in the UK, the Civil Aviation Authority or an approved dispute scheme). Small claims court is the last step.</li>
<li><b>Don't wait.</b> Time limits to claim differ from country to country, so send it soon.</li>
</ol>

<h3>A letter you can copy</h3>
<pre class="letter" id="letter">Subject: Compensation claim, flight [FLIGHT NUMBER] on [DATE]

Hello,

I was booked on flight [FLIGHT NUMBER] from [FROM] to [TO] on [DATE], booking reference [REFERENCE]. I reached my final destination [HOURS] hours late.

Under <span id="lawname">[EU Regulation 261/2004 or UK261]</span>, I am claiming compensation of <span id="amt">[AMOUNT]</span> per passenger for [NUMBER] passengers: [NAMES].

Please pay to the account below, or tell me what you need to process this claim. If you believe extraordinary circumstances caused the delay, please explain what they were.

Thank you,
[YOUR NAME]
[ACCOUNT DETAILS]</pre>
<button type="button" class="cta" id="copy">Copy the letter</button>

<h2>Want someone else to handle it?</h2>
<p>Claims companies chase the airline for you and take a share only if they win. As an example, AirHelp charges 35% of the compensation, VAT included, plus another 15% if the claim has to go to court. On a €400 claim that's €140 to €200 gone. Claiming yourself costs nothing, so try that first. A company is worth it if the airline refuses and you don't want the back-and-forth.</p>

<h2>What else the airline owes you while you wait</h2>
<ul>
<li><b>Food and drink.</b> After 2 hours on short flights, 3 hours on medium ones and 4 hours on long ones.</li>
<li><b>A hotel and transport to it</b> if the delay runs overnight.</li>
<li><b>Your money back</b> if the delay reaches 5 hours and you decide not to fly.</li>
</ul>
<p>These apply even when bad weather caused the delay. Keep receipts if you had to pay yourself.</p>

<h2>Good to know</h2>
<ul>
<li><b>Connections count as one trip</b> if they were on one booking. What matters is how late you reached the last airport.</li>
<li><b>The amount is per person</b>, children included if they had their own paid ticket.</li>
<li><b>Cancellations and being bumped</b> are covered too, with their own rules. This checker is for delays.</li>
<li><b>From 23 October 2027</b>, new EU rules start. Reports on the final text say the amounts stay at €250, €400 and €600, and the delay has to be more than 3 hours. We'll update this page when the rules start.</li>
</ul>
</div>

<div class="pane" id="pane-us" role="tabpanel">
<div class="short">
<p><b>The short answer.</b> US law doesn't pay cash for delays. You're owed a <b>full refund</b> if the airline cancels or badly changes your flight and you choose not to fly, even when weather caused it. When the airline caused the problem, you also get the extras it promises in its own customer service plan.</p>
</div>

<h2 id="us">Check a US flight</h2>
<div class="dc" id="usc">
  <div class="q"><span class="lab">Was the flight within the US, or to or from another country?</span>
    <div class="chips" data-k="scope"><button type="button" class="chip" data-v="dom">Within the US</button><button type="button" class="chip" data-v="intl">To or from another country</button></div></div>
  <div class="q"><span class="lab">What happened?</span>
    <div class="chips" data-k="what"><button type="button" class="chip" data-v="cancel">Cancelled</button><button type="button" class="chip" data-v="delay">Delayed, or the time changed</button><button type="button" class="chip" data-v="other">Moved to another airport, more stops added, or a lower class</button></div></div>
  <div class="q" id="sizeq"><span class="lab">How big was the delay or time change?</span>
    <div class="chips" data-k="size"><button type="button" class="chip" data-v="u3">Less than 3 hours</button><button type="button" class="chip" data-v="3to6">3 to 6 hours</button><button type="button" class="chip" data-v="6p">6 hours or more</button></div></div>
  <div class="q"><span class="lab">Did you take the new flight the airline offered?</span>
    <div class="chips" data-k="took"><button type="button" class="chip" data-v="yes">Yes, I flew it</button><button type="button" class="chip" data-v="no">No, I didn't fly</button><button type="button" class="chip" data-v="und">I haven't decided yet</button></div></div>
  <div class="q"><span class="lab">What caused it?</span>
    <div class="chips" data-k="cause"><button type="button" class="chip" data-v="airline">Maintenance, crew or another airline problem</button><button type="button" class="chip" data-v="ext">Weather or air traffic control</button><button type="button" class="chip" data-v="unk">Not sure</button></div></div>
  <div class="q"><span class="lab">Which airline?</span>
    <div class="chips" data-k="air"><button type="button" class="chip" data-v="alaska">Alaska</button><button type="button" class="chip" data-v="allegiant">Allegiant</button><button type="button" class="chip" data-v="american">American</button><button type="button" class="chip" data-v="delta">Delta</button><button type="button" class="chip" data-v="frontier">Frontier</button><button type="button" class="chip" data-v="hawaiian">Hawaiian</button><button type="button" class="chip" data-v="jetblue">JetBlue</button><button type="button" class="chip" data-v="southwest">Southwest</button><button type="button" class="chip" data-v="united">United</button><button type="button" class="chip" data-v="x">Another airline</button></div></div>
  <div class="verdictbox" id="usout" aria-live="polite"><p class="mut">Answer the questions above to see your options.</p></div>
</div>

<h3>How to get your money back in the US</h3>
<ol>
<li><b>Say no to the voucher if you want cash.</b> When you're owed a refund, the airline has to pay it in cash or back to your card unless you choose a credit. Any credit it offers has to last at least five years.</li>
<li><b>Ask in writing.</b> Refunds are meant to be automatic, but if one doesn't show up, use the airline's refund form or the letter below. Card refunds are due within 7 business days, other payments within 20 days.</li>
<li><b>Keep receipts.</b> If the airline caused the problem and you paid for a meal, hotel or taxi yourself, send the receipts and ask to be paid back under its customer service plan.</li>
<li><b>Escalate.</b> If the airline won't pay, <a href="https://www.transportation.gov/airconsumer/file-consumer-complaint">file a complaint with the US Department of Transportation</a>. If you paid by card, you can also ask your card company to dispute the charge.</li>
</ol>

<p><b>Airline by airline.</b> Our step-by-step guides cover what each airline promises, what to say at the airport and how to follow up: <a href="/guides/american-airlines-delays-cancellations/">American</a>, <a href="/guides/delta-delays-cancellations/">Delta</a>, <a href="/guides/united-airlines-delays-cancellations/">United</a>, <a href="/guides/southwest-delays-cancellations/">Southwest</a>, <a href="/guides/alaska-hawaiian-delays-cancellations/">Alaska and Hawaiian</a>, <a href="/guides/jetblue-delays-cancellations/">JetBlue</a>, <a href="/guides/frontier-delays-cancellations/">Frontier</a> and <a href="/guides/allegiant-delays-cancellations/">Allegiant</a>.</p>

<h3>A US refund request you can copy</h3>
<pre class="letter" id="usletter">Subject: Refund request, flight [FLIGHT NUMBER] on [DATE], booking [REFERENCE]

Hello,

My flight [FLIGHT NUMBER] from [FROM] to [TO] on [DATE] was [cancelled / delayed by HOURS hours / changed]. I did not accept the new flight offered and did not travel.

Under the US Department of Transportation's refund rule (14 CFR Part 260), I am asking for a full refund of [AMOUNT] to my original form of payment, including taxes, fees and any bag or seat fees for the flight I did not take. I do not want a travel credit.

[If the airline caused the problem: I also paid [AMOUNT] for [meals / a hotel / transport] while waiting. Under your customer service plan, please reimburse these costs. Receipts are attached.]

Please confirm when the refund is issued.

Thank you,
[YOUR NAME]
[PHONE OR EMAIL]</pre>
<button type="button" class="cta" id="uscopy">Copy the letter</button>

<h3>What's changed in the US, and what might</h3>
<ul>
<li><b>No cash for delays.</b> In November 2025 the Department of Transportation dropped a plan that would have made airlines pay cash for long delays they caused. Any cash or miles now come only from an airline's own promises.</li>
<li><b>The refund rule still stands.</b> It took effect in October 2024 and covers cancellations and big schedule changes, whatever the cause.</li>
<li><b>One exception for now.</b> Until July 2027, the Department isn't enforcing refunds when an airline only gives your flight a new number and the time, airports and class stay about the same.</li>
<li><b>Airlines can change their promises.</b> The list above comes from the Department's airline dashboard. Check the airline's own customer service plan before you count on an extra.</li>
</ul>
</div>

<h2>Sources</h2>
<ul class="src">
<li><a href="https://europa.eu/youreurope/citizens/travel/passenger-rights/air/index_en.htm">Your Europe (European Union)</a>: which flights are covered, amounts, extraordinary circumstances, how to complain</li>
<li><a href="https://www.caa.co.uk/air-passengers/travel-problems-and-rights/flight-delays-and-cancellations/delays/">UK Civil Aviation Authority</a>: UK amounts, care while you wait, refund after 5 hours</li>
<li><a href="https://www.airhelp.com/en/our-fees/" rel="nofollow noopener">AirHelp</a>: claims company fees</li>
<li><a href="https://delaydossier.com/eu261-three-hour-threshold/">Delay Dossier</a>: what the 2027 rules keep and change</li>
<li><a href="https://www.transportation.gov/briefing-room/what-airline-passengers-need-know-about-dots-automatic-refund-rule">US Department of Transportation</a>: when US refunds are owed, how fast, cash not credit</li>
<li><a href="https://www.transportation.gov/resources/individuals/aviation-consumer-protection/airline-customer-service-dashboard-html">US Department of Transportation airline dashboard</a>: what each airline promises when it causes a delay or cancellation</li>
<li><a href="https://www.govinfo.gov/content/pkg/FR-2025-11-17/html/2025-20042.htm">Federal Register, November 2025</a>: the cash compensation plan that was dropped</li>
<li><a href="https://www.govinfo.gov/content/pkg/FR-2026-07-07/html/2026-13675.htm">Federal Register, July 2026</a>: the renumbered flight exception until July 2027</li>
</ul>
<p class="src">This is a plain-language summary, not legal advice. The airline, a national authority or the US Department of Transportation decides each claim.</p>
"""

DELAY_HEAD = """<style>
.dc{background:var(--panel);border-radius:4px;padding:18px 20px;margin:16px 0}
.dc .q{margin:0 0 18px}
.dc .lab{display:block;font-weight:700;font-size:15px;margin:0 0 8px}
.dc .hint{font-size:14px;color:var(--mut);margin:8px 0 0}
.verdictbox{border-top:2px solid var(--ink);padding-top:14px}
.verdictbox .big{font-family:"Barlow Condensed","Arial Narrow",sans-serif;font-size:clamp(34px,4.6vw,48px);font-weight:700;line-height:1;margin:0 0 8px}
.verdictbox p{margin:0 0 8px}
.mut{color:var(--mut)}
.letter{white-space:pre-wrap;background:var(--panel);border-left:4px solid var(--sign);padding:16px 20px;font:15px/1.6 "Albert Sans",system-ui,sans-serif;overflow-x:auto}
button.cta{border:0;cursor:pointer;font:inherit}
.region{position:sticky;top:0;z-index:5;display:flex;gap:6px;padding:8px 0;margin:0 0 12px;background:var(--bg)}
.region button{flex:1;min-height:48px;padding:8px 12px;border:2px solid var(--ink);border-radius:8px;background:var(--bg);color:var(--ink);font:700 16px "Albert Sans",system-ui,sans-serif;cursor:pointer}
.region button[aria-selected="true"]{background:var(--ink);color:var(--bg)}
.pane[hidden]{display:none}
</style>"""

REGION_JS = """<script>
{
const bar=document.querySelector(".region");
const tabs=[...bar.querySelectorAll("button")];
const panes={eu:document.getElementById("pane-eu"),us:document.getElementById("pane-us")};
function show(r){
  tabs.forEach(b=>b.setAttribute("aria-selected",b.dataset.r===r?"true":"false"));
  for(const k in panes)panes[k].hidden=k!==r;
}
function fromHash(){return location.hash.indexOf("#us")===0?"us":"eu";}
tabs.forEach(b=>b.addEventListener("click",()=>{
  const r=b.dataset.r;show(r);
  history.replaceState(null,"",r==="us"?"#us":location.pathname+location.search);
  if(bar.getBoundingClientRect().top<=1)bar.scrollIntoView({block:"start"});
}));
window.addEventListener("hashchange",()=>{show(fromHash());if(fromHash()==="us")bar.scrollIntoView({block:"start"});});
show(fromHash());
if(fromHash()==="us")bar.scrollIntoView({block:"start"});
}
</script>"""

DELAY_JS = """<script>
{
const S={};
const box=document.getElementById("dcout");
const PLACE={eu:"EU Regulation 261/2004",uk:"UK Regulation 261/2004 (UK261)"};
function law(){
  if(S.dep==="eu")return"eu";
  if(S.dep==="uk")return"uk";
  if(S.arr==="eu"&&S.al==="eu")return"eu";
  if(S.arr==="uk"&&(S.al==="uk"||S.al==="eu"))return"uk";
  return"none";
}
function amount(l){
  const intra=S.dep==="eu"&&S.arr==="eu";
  if(l==="eu"){if(S.dist==="s")return"€250";if(S.dist==="m"||intra)return"€400";return S.late==="3to4"?"€300":"€600";}
  if(S.dist==="s")return"£220";if(S.dist==="m")return"£350";return S.late==="3to4"?"£260":"£520";
}
function show(){
  const need=["dep","arr","al","dist","late","cause"].filter(k=>!S[k]);
  if(need.length){box.innerHTML='<p class="mut">Answer the questions above to see what you may be owed.</p>';return;}
  const l=law();
  if(l==="none"){box.innerHTML='<p class="big">Not covered</p><p>The European and UK rules don\\'t cover this flight. Check the airline\\'s own policy; some offer vouchers or credit for long delays.</p>';setLetter("[EU Regulation 261/2004 or UK261]","[AMOUNT]");return;}
  if(S.late==="u3"){box.innerHTML='<p class="big">No cash payment</p><p>Compensation starts at 3 hours late at your final destination. You may still be owed food, drink or a hotel while you waited (see below).</p>';setLetter(PLACE[l],"[AMOUNT]");return;}
  const a=amount(l);
  let msg=`<p class="big">${S.cause==="ext"?"Probably not owed":"Likely "+a+" each"}</p>`;
  msg+=`<p>This flight falls under <b>${PLACE[l]}</b>, where the amount for your trip is <b>${a} per person</b>.</p>`;
  if(S.cause==="ext")msg+="<p>Airlines don't have to pay when bad weather, air traffic control or security caused the delay. If the airline's own staff were on strike, or the cause was a technical fault, that changes the answer: claim anyway and ask the airline to explain the cause.</p>";
  else if(S.cause==="unk")msg+="<p>Ask the airline what caused it. Most delays from technical faults and crew problems qualify. Bad weather, air traffic control and security problems don't.</p>";
  else msg+="<p>Technical faults, crew shortages and strikes by the airline's own staff are the airline's responsibility, so they usually don't get it out of paying.</p>";
  box.innerHTML=msg;
  setLetter(PLACE[l],a);
}
function setLetter(n,a){document.getElementById("lawname").textContent=n;document.getElementById("amt").textContent=a;}
document.querySelectorAll("#dc .chips").forEach(g=>{
  g.querySelectorAll(".chip").forEach(b=>{
    b.setAttribute("aria-pressed","false");
    b.addEventListener("click",()=>{g.querySelectorAll(".chip").forEach(x=>x.setAttribute("aria-pressed","false"));b.setAttribute("aria-pressed","true");S[g.dataset.k]=b.dataset.v;show();});
  });
});
document.getElementById("copy").addEventListener("click",e=>{
  const t=document.getElementById("letter").innerText;
  navigator.clipboard.writeText(t).then(()=>{e.target.textContent="Copied";setTimeout(()=>e.target.textContent="Copy the letter",2000)});
});
}
</script>"""

US_JS = """<script>
{
const S={};
const box=document.getElementById("usout");
const C={alaska:"mhocx",allegiant:"mh",american:"mho",delta:"mho",frontier:"m",hawaiian:"mhocx",jetblue:"mhoc",southwest:"mhc",united:"mho"};
const NAME={alaska:"Alaska",allegiant:"Allegiant",american:"American",delta:"Delta",frontier:"Frontier",hawaiian:"Hawaiian",jetblue:"JetBlue",southwest:"Southwest",united:"United"};
const sizeq=document.getElementById("sizeq");
function show(){
  sizeq.style.display=(S.what&&S.what!=="delay")?"none":"";
  const need=["scope","what","took","cause","air"].concat(S.what==="delay"||!S.what?["size"]:[]).filter(k=>!S[k]);
  if(need.length){box.innerHTML='<p class="mut">Answer the questions above to see your options.</p>';return;}
  const big=S.what!=="delay"||(S.scope==="dom"?S.size!=="u3":S.size==="6p");
  let h="";
  if(!big){
    h+='<p class="big">No refund owed</p><p>'+(S.scope==="dom"?"For flights within the US, a refund is owed once the time changes by 3 hours or more.":"For international flights, a refund is owed once the time changes by 6 hours or more.")+' You can still ask the airline, and check the extras below.</p>';
  }else if(S.took==="yes"){
    h+='<p class="big">No ticket refund</p><p>Taking the new flight means the airline doesn\\'t owe you the ticket price back. You can still ask for fees back for anything you paid for and didn\\'t get, like a seat you chose or Wi-Fi.</p>';
  }else{
    h+='<p class="big">Full refund owed</p><p>You\\'re owed the ticket price for the flight you didn\\'t take, with taxes, fees and any bag or seat fees, paid back to your card within 7 business days, or within 20 days for other payments. It has to be cash, not a voucher, unless you choose a voucher. This holds even when weather caused it.</p>';
    if(S.took==="und")h+='<p>If you haven\\'t accepted the new flight, you can still choose the refund instead.</p>';
  }
  if(S.cause==="ext"){
    h+='<p><b>Extras:</b> weather and air traffic control aren\\'t the airline\\'s fault, so meals and hotels aren\\'t promised. Some airlines help anyway, so it\\'s worth asking.</p>';
  }else{
    const pre=S.cause==="unk"?"If the airline caused it, ":"";
    if(S.air==="x"){
      h+='<p><b>Extras:</b> '+pre+'check the airline\\'s customer service plan on its website. The Department of Transportation\\'s list covers only the largest US airlines.</p>';
    }else{
      const c=C[S.air],L=[];
      if(c.includes("m"))L.push("a meal voucher if you waited 3 hours or more");
      if(c.includes("h"))L.push("a hotel and a ride to it if you were stuck overnight");
      if(c.includes("o"))L.push("a seat on another airline if it can't get you there soon on its own flights");
      if(c.includes("c")||c.includes("x"))L.push("a travel credit"+(c.includes("x")?" or miles":"")+" as an apology");
      h+='<p><b>Extras '+NAME[S.air]+' promises</b>'+(pre?" (if the airline caused it)":"")+':</p><ul>'+L.map(x=>"<li>"+x[0].toUpperCase()+x.slice(1)+"</li>").join("")+'</ul>';
      if(!c.includes("h"))h+='<p>'+NAME[S.air]+' doesn\\'t promise a hotel, so book the cheapest option you can and ask anyway.</p>';
    }
  }
  const GUIDE={american:"american-airlines",delta:"delta",united:"united-airlines",southwest:"southwest",alaska:"alaska-hawaiian",hawaiian:"alaska-hawaiian",jetblue:"jetblue",frontier:"frontier",allegiant:"allegiant"};
  if(GUIDE[S.air])h+='<p><a href="/guides/'+GUIDE[S.air]+'-delays-cancellations/">Read our '+NAME[S.air]+' guide</a> for what to say and how to follow up.</p>';
  if(S.scope==="intl")h+='<p class="mut">Flying to or from Europe? If your flight left from Europe, or flew into Europe on a European airline, the <a href="#dc">European checker</a> may get you cash on top.</p>';
  box.innerHTML=h;
}
document.querySelectorAll("#usc .chips").forEach(g=>{
  g.querySelectorAll(".chip").forEach(b=>{
    b.setAttribute("aria-pressed","false");
    b.addEventListener("click",()=>{g.querySelectorAll(".chip").forEach(x=>x.setAttribute("aria-pressed","false"));b.setAttribute("aria-pressed","true");S[g.dataset.k]=b.dataset.v;show();});
  });
});
document.getElementById("uscopy").addEventListener("click",e=>{
  navigator.clipboard.writeText(document.getElementById("usletter").innerText).then(()=>{e.target.textContent="Copied";setTimeout(()=>e.target.textContent="Copy the letter",2000)});
});
}
</script>"""
page("guides/flight-delay-compensation",
     "Flight delay and cancellation checker: EU, UK and US",
     "Flight delayed or cancelled? Check in a minute what you're owed: €250 to €600 in Europe, £220 to £520 in the UK, or a full refund and extras in the US. Free claim letters included.",
     "Flight delayed or cancelled? Check what you're owed",
     "A few quick questions tell you which rules cover your flight, what the airline owes you, and how to claim it yourself for free, in Europe, the UK and the US.",
     "Last checked December 2026",
     DELAY, extra_head=DELAY_HEAD, scripts=DELAY_JS + US_JS + REGION_JS)

# ---------- Guides: getting taken care of on US airlines ----------
def airline_guide(slug, name, plan_url, plan_date, short, promises, sources_extra, tips_extra, after_trip, full=None,
                  plan_row=None, ask=None, plan_read=True, promise_src=None):
    full = full or {"Southwest":"Southwest Airlines","Frontier":"Frontier Airlines","Allegiant":"Allegiant Air"}.get(name, name)
    plan_row = plan_row or f"Meals, a hotel and rebooking, but only when {name} caused the problem (crew, maintenance, its own systems)."
    ask = ask or f"a meal voucher, a hotel and transport for tonight if I can't fly until tomorrow, and a seat on the next flight, on a partner airline if {name} doesn't have one soon"
    promise_src = promise_src or f'From <a href="{plan_url}">{name}\'s customer service plan</a> ({plan_date}). If the delay is from weather or air traffic control, these aren\'t promised.'
    basic = (f"The refund rule covers every fare, and we found nothing in {name}'s plan that leaves basic economy out of its promises." if plan_read
             else "The refund rule covers every fare.")
    body = f"""
<div class="short">
<p><b>The short answer.</b> {short}</p>
</div>

<h2>Three layers: the law, the promise, and the agent</h2>
<div class="scroll"><table>
<thead><tr><th>Layer</th><th>What it covers</th><th>Can you count on it?</th></tr></thead>
<tbody>
<tr><td><b>US law</b></td><td>A full refund if the flight is cancelled or changed by 3 hours or more (6 hours or more on international trips) and you choose not to fly. Applies even for weather.</td><td class="yes">Yes</td></tr>
<tr><td><b>{name}'s own plan</b></td><td>{plan_row}</td><td class="yes">Yes, it has to honor its plan</td></tr>
<tr><td><b>The agent's call</b></td><td>Extra miles, travel credits, upgrades, a better hotel, help when weather caused it.</td><td class="open">Not promised, so it depends on who you talk to</td></tr>
</tbody></table></div>
<p>The trouble most people run into is the gap between the second and third layers. The plan is written down, so you can ask for it by name. Everything else is a favor.</p>

<h2>What {name} promises when it caused the problem</h2>
{promises}
<p class="src">{promise_src}</p>

<h2>What to do at the airport, in order</h2>
<ol>
<li><b>Find out the cause.</b> Ask: "Is this delay within {name}'s control?" Check the app and any text or email too. The answer decides what you're owed, so write it down or take a screenshot.</li>
<li><b>Rebook yourself first.</b> Open the {name} app while you wait. It often shows new flights before the line moves, and you can take a seat in a few taps.</li>
<li><b>Work two lines at once.</b> Stand in the agent line and call {name} on the phone at the same time. Take whichever answers first.</li>
<li><b>Ask for the plan by name.</b> Use the words below. Agents respond better to "your customer service plan says" than to "can you do anything for me?"</li>
<li><b>Get it in writing.</b> Ask the agent to note the reason and what they gave you on your reservation, and keep every voucher and email.</li>
<li><b>Keep every receipt.</b> If you pay for a meal, hotel or taxi because no voucher came, you can ask for it back later.</li>
</ol>
{tips_extra}

<h3>What to say</h3>
<pre class="letter">"My flight [NUMBER] to [CITY] is [delayed / cancelled]. Is this within {name}'s control?

If it is: under {name}'s customer service plan, I'm asking for {ask}.

Can you note the reason and what you've given me on my reservation?"

If you decide not to fly:
"I'd like a full refund to my card for the unused flight, not a travel credit."</pre>
<p>If the answer is no and you think the delay was {name}'s fault, ask calmly: "Can you show me where the plan says this doesn't apply? I'd like to speak with a supervisor." Polite and specific works better than angry and general, and the next agent may give a different answer.</p>

<h2>After the trip</h2>
<ol>
<li><b>Write to {name}.</b> Use its customer relations or complaint form. Keep it short: what happened, the cause you were told, what the plan promises, what you're asking for, and your receipts. The letter below has it all.</li>
{after_trip}
<li><b>If a refund you're owed doesn't come,</b> <a href="https://www.transportation.gov/airconsumer/file-consumer-complaint">file a complaint with the US Department of Transportation</a>. Airlines have to answer those. If you paid by card, you can also ask your card company to dispute the charge.</li>
<li><b>Check your credit card.</b> Some travel cards pay back meals and hotels after a long delay, even for weather, if you paid for the ticket with that card. Look for "trip delay" in your card's benefits guide.</li>
</ol>

<h3>A complaint letter you can copy</h3>
<pre class="letter">Subject: Flight [NUMBER] on [DATE], booking [REFERENCE]

Hello,

My flight [NUMBER] from [FROM] to [TO] on [DATE] was [delayed by HOURS hours / cancelled]. At the airport I was told the cause was [REASON], which was within {name}'s control.

Under {name}'s customer service plan, I should have received [a meal voucher / a hotel and transport / rebooking on a partner airline]. Instead [WHAT HAPPENED]. I paid [AMOUNT] for [meals / a hotel / transport], and the receipts are attached.

I'm asking {name} to:
1. Reimburse [AMOUNT] for these costs.
2. [Refund my unused ticket of AMOUNT to my card, if you didn't fly.]
3. Consider a goodwill gesture for the disruption.

Thank you,
[YOUR NAME]
[PHONE OR EMAIL]</pre>

<h2>Know before you fly</h2>
<ul>
<li><b>Basic economy still counts.</b> {basic} Travelers report that elite members and premium cabins often get faster help and more goodwill, but that isn't promised.</li>
<li><b>Flying the new flight ends your refund right</b> for the ticket, so decide before you take it.</li>
<li><b>Weather is the gray area.</b> Airlines don't have to pay for meals or hotels when weather is the cause, and travelers report being told "weather" when the cause turned out to be a late crew or aircraft. Ask, and note what you're told.</li>
<li>Not sure what you're owed? Use our <a href="/guides/flight-delay-compensation/#us">flight delay checker</a>.</li>
</ul>

<h2>Sources</h2>
<ul class="src">
<li><a href="{plan_url}">{name} customer service plan</a> ({plan_date}): what {name} promises when it causes a delay or cancellation</li>
<li><a href="https://www.transportation.gov/briefing-room/what-airline-passengers-need-know-about-dots-automatic-refund-rule">US Department of Transportation</a>: the refund rule</li>
<li><a href="https://www.transportation.gov/flighthelp">US Department of Transportation flight help</a>: ask staff about meals and hotels; status updates within 30 minutes</li>
{sources_extra}
</ul>
<p class="src">The steps marked as travelers' tips come from what passengers commonly report, not from {name}. This is a plain-language guide, not legal advice. {name} can change its plan, so check the latest version.</p>
"""
    page(f"guides/{slug}",
         f"{full} delayed or cancelled flight: what you're owed and how to get it",
         f"What {full} has to give you when a flight is delayed or cancelled, what it promises, what to say to the agent, and a complaint letter to copy.",
         f"{full} delayed or cancelled your flight? Here's how to get taken care of",
         f"What the law requires, what {name} promises in writing, what to say at the airport, and how to follow up after.",
         "Last checked December 2026",
         body, extra_head=DELAY_HEAD)

airline_guide("american-airlines-delays-cancellations", "American",
  "https://www.aa.com/i18n/customer-service/support/customer-service-plan.html", "updated August 26, 2026",
  "If American caused the delay or cancellation, its own written plan promises a food and beverage credit after 3 hours, a hotel and transport if you're stuck overnight, and a seat on a partner airline if it has nothing until the next day. You often have to ask for these by name. If you'd rather not fly after a cancellation or a 3 hour delay, you're owed a full refund, even for weather.",
  """<ul>
<li><b>Food and drink:</b> a food and beverage credit, on request, when you're delayed 3 hours or more past your scheduled departure. Reports from November 2026 put the standard credit at $12.</li>
<li><b>Hotel:</b> a voucher for an approved hotel if you're stuck overnight away from home. If no voucher is available, American says it will pay back reasonable hotel costs.</li>
<li><b>Transport:</b> a shuttle or ride to the hotel and back, or the cost of it.</li>
<li><b>Rebooking:</b> the next American flight with seats, at no cost. If there's nothing until the next day, a partner airline.</li>
<li><b>Updates:</b> news about a delay or cancellation within 30 minutes of American knowing about it.</li>
</ul>
<p>American's plan says plainly that when weather or other events beyond its control cause the problem, you pay for your own hotel and meals.</p>
<p>Since late October 2026, reports say American's system sends hotel offers and food credits automatically for some overnight delays. Check the app and your texts before you queue.</p>""",
  """<li><a href="https://viewfromthewing.com/american-airlines-updates-vouchers-for-stranded-passengers-but-tells-employees-there-may-be-fewer-hotel-choices/">View from the Wing</a> (November 2026): the $12 credit and automatic hotel offers</li>""",
  """<p class="mut"><b>Travelers' tips for American:</b> if the US phone line has a long wait, travelers often report shorter waits on American's lines in other countries, which can rebook the same ticket. If you have Admirals Club access, the agents inside can rebook you, usually with a much shorter line.</p>""",
  """<li><b>Ask for a goodwill gesture.</b> American's plan doesn't promise miles or travel credits for delays, but travelers report getting them after a polite written complaint, especially for long or repeated problems.</li>""", full="American Airlines")

airline_guide("delta-delays-cancellations", "Delta",
  "https://www.delta.com/us/en/legal/customer-commitment", "effective October 24, 2024",
  "If Delta caused the delay or cancellation, its written plan promises a meal or meal voucher after 3 hours, a hotel and transport if you're stuck overnight, and a seat on a partner airline if it has no flight for you. Its plan also says agents may offer travel credits, miles or gift cards when it makes sense. If you'd rather not fly after a cancellation or a 3 hour delay, you're owed a full refund, even for weather.",
  """<ul>
<li><b>Meals:</b> a meal or meal voucher if a delay or cancellation leaves you waiting 3 hours or more past your scheduled departure.</li>
<li><b>Hotel:</b> a room at a Delta-contracted hotel if you're stuck overnight away from home, based on availability. If none is available and you book your own, Delta says it will pay back reasonable costs.</li>
<li><b>Transport:</b> a ride to the hotel and back, or the cost of it.</li>
<li><b>Rebooking:</b> the next available Delta flight at no cost, or a partner airline if Delta has nothing.</li>
<li><b>Extras at the agent's choice:</b> Delta's plan says agents may offer gift cards, travel credits or miles for SkyMiles members when the situation calls for it. It isn't promised, but it's written down, so it's fair to ask.</li>
<li><b>Refunds:</b> to your card, usually within 7 business days.</li>
</ul>""",
  """<li><a href="https://www.nerdwallet.com/travel/learn/delta-flight-delay-compensation">NerdWallet</a> (updated November 2025): rebooking in the Delta app, including over onboard Wi-Fi</li>""",
  """<p class="mut"><b>Travelers' tips for Delta:</b> Delta often rebooks you automatically, so check the Fly Delta app before you queue; you can change the new flight there. If you're still in the air and might miss a connection, you can use the app over the plane's Wi-Fi to see options. If you have Sky Club access, the agents there can help with a shorter line.</p>""",
  """<li><b>Ask for what the plan allows.</b> Delta's plan says agents may offer travel credits or miles when it's warranted, so ask directly in your letter.</li>""")

airline_guide("united-airlines-delays-cancellations", "United",
  "https://www.united.com/ual/en/us/fly/customer-commitment.html", "this page only loads in a browser, so we checked it through the Department of Transportation's list",
  "If United caused the delay or cancellation, it commits to a meal voucher after 3 hours, a hotel and transport if you're stuck overnight, and a seat on another airline when that gets you there sooner. United doesn't commit to miles or credits, but agents sometimes offer them. If you'd rather not fly after a cancellation or a 3 hour delay, you're owed a full refund, even for weather.",
  """<ul>
<li><b>Meals:</b> a meal voucher when a delay or cancellation it caused leaves you waiting 3 hours or more.</li>
<li><b>Hotel and transport:</b> a hotel and a ride to it if you're stuck overnight. If no partner hotel is available, travelers report United may pay back reasonable costs.</li>
<li><b>Rebooking:</b> the next United flight at no cost, and a partner or other airline when that's the better option.</li>
<li><b>Miles or credits:</b> not promised. Travelers report agents sometimes offer a travel credit or miles, so it's worth asking.</li>
</ul>""",
  """<li><a href="https://www.transportation.gov/resources/individuals/aviation-consumer-protection/airline-customer-service-dashboard-html">US Department of Transportation airline dashboard</a>: what United commits to</li>
<li><a href="https://www.nerdwallet.com/article/travel/united-flight-delays">NerdWallet</a> (updated October 2026): rebooking in the United app and Agent on Demand</li>""",
  """<p class="mut"><b>Travelers' tips for United:</b> the United app lets you rebook yourself, and its Agent on Demand feature connects you with an agent by chat or video for flights in the next 24 hours, often faster than the airport line. Kiosks can rebook you too.</p>""",
  """<li><b>Ask for a goodwill gesture.</b> United doesn't promise miles or credits, but travelers report getting them after a polite written complaint.</li>""",
  full="United Airlines", plan_read=False,
  promise_src='From the <a href="https://www.transportation.gov/resources/individuals/aviation-consumer-protection/airline-customer-service-dashboard-html">Department of Transportation\'s airline list</a>. <a href="https://www.united.com/ual/en/us/fly/customer-commitment.html">United\'s own commitment page</a> only loads in a browser, so check it for the latest. If the delay is from weather or air traffic control, these aren\'t promised.')

airline_guide("southwest-delays-cancellations", "Southwest",
  "https://www.southwest.com/swa-resources/pdfs/corporate-commitments/customer-service-plan.pdf", "effective October 16, 2026",
  "If Southwest caused it and you arrived 3 or more hours late, you can claim a travel voucher of at least $75 on its delay form, up to a year later. It also gives a meal voucher after 3 hours and a hotel if you're stuck overnight, but only when you ask. Southwest only rebooks you on its own flights. If you'd rather not fly after a cancellation or a 3 hour delay, you're owed a full refund, even for weather.",
  """<ul>
<li><b>Meals:</b> a meal voucher on request when you're delayed 3 hours or more. If no voucher or vendor is available, Southwest says it will pay back reasonable meal costs.</li>
<li><b>Hotel:</b> on request, if you're stuck overnight and live elsewhere, or reasonable costs paid back.</li>
<li><b>Transport:</b> a voucher on request if the hotel has no shuttle, or reasonable costs paid back.</li>
<li><b>Rebooking:</b> the next Southwest flight at no cost. Southwest doesn't promise a seat on another airline.</li>
<li><b>Travel voucher:</b> at least $75, transferable, if Southwest cancelled or delayed your flight within 7 days of departure and you arrived 3 or more hours late. You have to ask for it on <a href="https://www.southwest.com/DelayForm">Southwest's delay form</a> within one year.</li>
</ul>
<p>When weather, air traffic control or a security problem causes it, Southwest's plan only promises to rebook you.</p>""",
  "",
  """<p class="mut"><b>Tip:</b> most Southwest extras say "upon request", so ask for each one by name. The $75 voucher is easy to miss: it isn't automatic, so fill in the delay form after you land.</p>""",
  """<li><b>Claim your voucher.</b> If you arrived 3 or more hours late because of Southwest, request your voucher of at least $75 on <a href="https://www.southwest.com/DelayForm">Southwest's delay form</a>. You have one year.</li>""",
  plan_row="A meal voucher, a hotel and transport on request, and a travel voucher of at least $75, but only when Southwest caused the problem.",
  ask="a meal voucher, a hotel and transport for tonight if I can't fly until tomorrow, and a seat on the next Southwest flight. I'll also be claiming the travel voucher on your delay form")

airline_guide("alaska-hawaiian-delays-cancellations", "Alaska",
  "https://www.alaskaair.com/content/about-us/customer-commitment/customer-commitment-delay-care", "no date shown",
  "If Alaska caused a delay of 3 hours or more, you can choose a discount code of at least $50 or at least 2,000 miles, plus a meal. It also gives a hotel if you're stuck overnight more than 100 miles from home, and a partner airline if it has nothing until the next day. Hawaiian Airlines is now part of the same company. If you'd rather not fly after a cancellation or a 3 hour delay, you're owed a full refund, even for weather.",
  """<ul>
<li><b>Meals:</b> a meal for each ticketed passenger when a delay or wait reaches 3 hours.</li>
<li><b>Hotel and transport:</b> a hotel if you're stuck overnight at an airport 100 miles or more from home, plus a ride there and back. If no voucher hotel is available, Alaska pays back reasonable costs.</li>
<li><b>Rebooking:</b> the next Alaska flight at no cost, or a partner airline in the same cabin if Alaska has nothing until the next day.</li>
<li><b>Compensation:</b> for a delay of 3 hours or more, your choice of a discount code worth at least $50 (good for a year) or at least 2,000 miles. Alaska says the amount depends on how long the delay was.</li>
<li><b>A phone call:</b> help calling your destination if the delay is an hour or more.</li>
</ul>
<p>None of this applies when weather, air traffic control or another event outside Alaska's control affects any city on your trip.</p>
<p><b>Flying Hawaiian?</b> Hawaiian's customer service page is now shared with Alaska, but its full text only loads in a browser, so we couldn't read it. The Department of Transportation's list shows Hawaiian making the same kinds of promises: meals, hotel, another airline, and credit or miles. Check Hawaiian's plan before you count on the amounts above.</p>""",
  """<li><a href="https://www.hawaiianairlines.com/about-us/customer-service-plan">Hawaiian Airlines customer service plan</a>: shared with Alaska</li>
<li><a href="https://www.transportation.gov/resources/individuals/aviation-consumer-protection/airline-customer-service-dashboard-html">US Department of Transportation airline dashboard</a>: what Hawaiian commits to</li>""",
  """<p class="mut"><b>Tip:</b> when you're offered compensation, you choose between the discount code and the miles. Pick the one you'll actually use.</p>""",
  """<li><b>Ask for the compensation you're due.</b> If you weren't offered the discount code or miles at the airport, ask for them in your letter.</li>""",
  full="Alaska Airlines and Hawaiian Airlines",
  plan_row="Meals, a hotel, rebooking and a discount code or miles, but only when Alaska caused the problem.",
  ask="a meal, a hotel and transport for tonight if I can't fly until tomorrow, a seat on a partner airline if Alaska has nothing until tomorrow, and my choice of the discount code or miles")

airline_guide("jetblue-delays-cancellations", "JetBlue",
  "https://www.jetblue.com/customer-assurance/customer-bill-of-rights", "no date shown",
  "If JetBlue caused a delay of 3 hours or more, it gives a $12 digital food credit and a hotel if you're stuck overnight. TrueBlue members also get 5,000 points for a controllable delay over 3 hours or a last-minute cancellation. If you'd rather not fly after a cancellation or a 3 hour delay, you're owed a full refund, even for weather.",
  """<ul>
<li><b>Meals:</b> a $12 digital food credit for each ticketed passenger when something JetBlue controls makes you arrive 3 hours or more late.</li>
<li><b>Hotel:</b> a room at a JetBlue-contracted hotel if you're stuck overnight away from home, based on availability. If none is available, JetBlue pays back reasonable hotel and transport costs if you send receipts within 10 days.</li>
<li><b>Rebooking:</b> another JetBlue flight within five days at no cost, or a full refund. JetBlue's page doesn't mention other airlines, though the Department of Transportation's list says it commits to rebooking on another airline, so ask.</li>
<li><b>TrueBlue points:</b> 5,000 points for members when JetBlue's own delay passes 3 hours, or when it cancels less than 4 hours before departure. Non-members get nothing here.</li>
</ul>""",
  """<li><a href="https://www.transportation.gov/resources/individuals/aviation-consumer-protection/airline-customer-service-dashboard-html">US Department of Transportation airline dashboard</a>: JetBlue's commitment to rebook on another airline</li>""",
  """<p class="mut"><b>Tip:</b> the points only go to TrueBlue members. Joining is free, so if you fly JetBlue, sign up before you travel. We couldn't confirm whether joining after a delay counts.</p>""",
  """<li><b>Send hotel receipts fast.</b> JetBlue asks for them within 10 days.</li>""",
  plan_row="A food credit, a hotel and TrueBlue points for members, but only when JetBlue caused the problem.",
  ask="the $12 food credit, a hotel and transport for tonight if I can't fly until tomorrow, a seat on the next flight, on another airline if JetBlue doesn't have one soon, and my TrueBlue points")

airline_guide("frontier-delays-cancellations", "Frontier",
  "https://flyfrontier.com/legal/customer-service-plan", "no date shown",
  "Frontier promises less than most. If it caused a delay or cancellation of 3 hours or more, you get a meal voucher and the next Frontier flight, but its plan doesn't promise a hotel, transport, another airline or any compensation. A full refund is your strongest option: you're owed one if the flight is cancelled or delayed 3 hours or more and you decide not to fly, even for weather.",
  """<ul>
<li><b>Meals:</b> a meal voucher for a delay of 3 hours or more, or a cancellation that moves you to a flight 3 or more hours later.</li>
<li><b>Rebooking:</b> the next available Frontier flight at no cost. No other airlines.</li>
<li><b>Refund:</b> the unused part of your ticket, on request, for a cancellation or a delay over 3 hours. Frontier says it processes refunds within 7 business days.</li>
<li><b>Hotel and transport:</b> not mentioned in the plan.</li>
<li><b>Compensation:</b> Frontier says it doesn't offer compensation for weather, air traffic control or other events outside its control, and its plan lists none for delays it causes.</li>
</ul>""",
  "",
  """<p class="mut"><b>Tip:</b> since Frontier doesn't promise a hotel, have a backup plan for an overnight delay. If you paid with a travel credit card, check whether its trip delay benefit covers a hotel. And because Frontier only rebooks on its own flights, which may be a day or more away, a refund plus a ticket on another airline can be the faster way home.</p>""",
  """<li><b>Ask anyway.</b> The plan doesn't promise a hotel or goodwill credit, but a polite written request costs nothing.</li>""",
  plan_row="A meal voucher and the next Frontier flight, but only when Frontier caused the problem. No hotel is promised.",
  ask="a meal voucher and a seat on the next Frontier flight. If that's not soon enough, I'd like a full refund instead")

airline_guide("allegiant-delays-cancellations", "Allegiant",
  "https://www.allegiantair.com/customer-service-plan", "effective May 21, 2024",
  "If Allegiant caused a delay or cancellation, its plan promises a meal voucher after 3 hours, a hotel when one is available, and rebooking on its next flight or a partner airline. Allegiant often flies a route only a few times a week, so the next flight can be days away. If you'd rather not fly, you're owed a full refund, including taxes and extra fees, even for weather.",
  """<ul>
<li><b>Meals:</b> a meal voucher for use in the airport, or a meal and drink, when you're delayed 3 hours or more.</li>
<li><b>Hotel:</b> a hotel when one is available. If not, Allegiant pays or pays back reasonable overnight costs, which may need receipts.</li>
<li><b>Transport:</b> reasonable costs paid back if no ride to the hotel is provided.</li>
<li><b>Rebooking:</b> the next available Allegiant flight, which may leave from a nearby airport, or the next flight on an Allegiant partner airline, at no cost.</li>
<li><b>Refund:</b> if you decline rebooking, a full refund including taxes and extra fees, back to how you paid.</li>
</ul>""",
  "",
  """<p class="mut"><b>Tip:</b> ask how many days the next Allegiant flight is. If it's too far off, ask about the partner airline option, or take the refund and book elsewhere.</p>""",
  "",
  plan_row="A meal voucher, a hotel when available and rebooking, but only when Allegiant caused the problem.",
  ask="a meal voucher, a hotel and transport for tonight if I can't fly until tomorrow, and a seat on the next flight, on a partner airline if the next Allegiant flight is days away")

# ---------- favicon, robots, sitemap ----------
(SITE / "favicon.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="6" fill="#ffcc00"/><rect x="8" y="10" width="16" height="17" rx="3" fill="#121417"/><rect x="12.5" y="5" width="7" height="6" rx="2" fill="none" stroke="#121417" stroke-width="2.2"/><rect x="11" y="15" width="10" height="2.2" rx="1.1" fill="#ffcc00"/></svg>\n')
(SITE / "robots.txt").write_text("User-agent: *\nAllow: /\nSitemap: https://carryonandpoints.com/sitemap.xml\n")
urls = ["", "bags/", "my-bags/", "airlines/"] + [f"bag/{b['s']}" for b in DB] + [f"airlines/{a['s']}" for a in AIRLINES] + ["guides/underseat-bags-40x30x20/", "guides/carry-ons-that-fit-22x14x9/", "guides/eu-cabin-bag-rules-2027/", "guides/free-checked-bag-credit-cards/", "guides/flight-delay-compensation/", "guides/american-airlines-delays-cancellations/", "guides/delta-delays-cancellations/", "guides/united-airlines-delays-cancellations/", "guides/southwest-delays-cancellations/", "guides/alaska-hawaiian-delays-cancellations/", "guides/jetblue-delays-cancellations/", "guides/frontier-delays-cancellations/", "guides/allegiant-delays-cancellations/", "about/", "disclosure/", "privacy/"]
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>https://carryonandpoints.com/{u}</loc><lastmod>2026-12-04</lastmod></url>\n" for u in urls) + "</urlset>\n"
(SITE / "sitemap.xml").write_text(sm)
print("built")

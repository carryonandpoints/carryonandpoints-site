"""Builds MyWaterMatch.com static site into the folder given as argv[1]."""
import sys, pathlib, json
OUT = pathlib.Path(sys.argv[1])
SITE = "https://mywatermatch.com"
IMG_HERO = "https://images.unsplash.com/photo-1770941326576-eb1520695ec8?auto=format&fit=crop&q=72"
IMG_TAP = "https://images.unsplash.com/photo-1669139470813-827cbcf54b20?auto=format&fit=crop&q=72"
FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,400;9..144,500;9..144,600&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">'
LOGO = '<svg width="28" height="28" viewBox="0 0 28 28" aria-hidden="true"><path d="M14 3C14 3 6 12.2 6 17.4A8 8 0 0 0 22 17.4C22 12.2 14 3 14 3Z" fill="#3F7F84"/><path d="M10.2 18.2a4 4 0 0 0 4 3.6" fill="none" stroke="#F5F2EC" stroke-width="1.8" stroke-linecap="round"/></svg>'
CSS = r"""
:root{--stone:#F5F2EC;--paper:#FCFBF8;--line:#E4DFD5;--ink:#1E2A24;--mut:#5A665F;--sage:#6B8F71;--moss:#2E4A3B;--water:#3F7F84;--mist:#E8F0EE;--sun:#F3EBDD;--warn:#7A5A1E;--warnbg:#F8F0DE;--bad:#8A3A2E;--badbg:#F7E7E2;--ok:#2E6A4A;--okbg:#E5F0E8}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;background:var(--stone);color:var(--ink);font:17px/1.65 Inter,system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;-webkit-font-smoothing:antialiased}
h1,h2,h3{font-family:Fraunces,Georgia,serif;font-weight:500;letter-spacing:-.01em;line-height:1.15;color:var(--moss)}
a{color:var(--water);text-underline-offset:3px}
.wrap{max-width:1080px;margin:0 auto;padding:0 22px}
.nav{position:sticky;top:0;z-index:10;background:rgba(245,242,236,.92);backdrop-filter:blur(8px);border-bottom:1px solid var(--line)}
.nav .wrap{display:flex;align-items:center;justify-content:space-between;height:64px;gap:14px}
.brand{display:flex;align-items:center;gap:9px;font-family:Fraunces,serif;font-size:21px;color:var(--moss);text-decoration:none;font-weight:500}
.nav ul{display:flex;gap:22px;list-style:none;margin:0;padding:0;font-size:15px}
.nav ul a{color:var(--ink);text-decoration:none}.nav ul a:hover{color:var(--water)}
@media(max-width:700px){.nav ul{gap:14px;font-size:14px}.nav ul li.hide-s{display:none}}
.hero{position:relative;min-height:560px;display:flex;align-items:flex-end;background:#cfd8d3 center/cover no-repeat;color:#fff}
.hero::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(20,32,26,.05) 0%,rgba(20,32,26,.25) 45%,rgba(20,32,26,.72) 100%)}
.hero .wrap{position:relative;z-index:1;padding-bottom:56px;padding-top:120px;width:100%}
.hero h1{color:#fff;font-size:clamp(38px,6vw,62px);margin:0 0 14px;max-width:760px}
.hero p.lede{font-size:clamp(18px,2.2vw,21px);max-width:620px;margin:0 0 26px;color:#F1F4F0}
.zipbox{background:rgba(252,251,248,.97);border-radius:18px;padding:10px;display:flex;gap:10px;max-width:520px;box-shadow:0 18px 40px rgba(20,32,26,.22)}
.zipbox input{flex:1;border:0;background:transparent;font:500 20px Inter,sans-serif;padding:12px 14px;color:var(--ink);min-width:0;letter-spacing:.05em}
.zipbox input:focus{outline:none}
.btn{background:var(--moss);color:#fff;border:0;border-radius:12px;padding:14px 22px;font:600 16px Inter,sans-serif;cursor:pointer;white-space:nowrap}
.btn:hover{background:#24402f}.btn.alt{background:var(--water)}
.small{font-size:14px;color:var(--mut)}.hero .small{color:#E3EAE5;margin-top:12px}
section.band{padding:76px 0}section.band.paper{background:var(--paper)}
.eyebrow{font-size:13px;letter-spacing:.14em;text-transform:uppercase;color:var(--sage);font-weight:600;margin:0 0 10px}
.two{display:grid;grid-template-columns:1.1fr .9fr;gap:48px;align-items:center}
@media(max-width:860px){.two{grid-template-columns:1fr}}
.photo{border-radius:22px;overflow:hidden;aspect-ratio:4/5;background:#ddd center/cover no-repeat}
.card{background:var(--paper);border:1px solid var(--line);border-radius:18px;padding:24px;margin:18px 0}
.card h3{margin:0 0 6px;font-size:23px}
.grid3{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}@media(max-width:860px){.grid3{grid-template-columns:1fr}}
.step{background:var(--paper);border:1px solid var(--line);border-radius:18px;padding:22px}
.step b{display:block;font-family:Fraunces,serif;font-weight:500;font-size:20px;color:var(--moss);margin-bottom:4px}
.num{display:inline-grid;place-items:center;width:30px;height:30px;border-radius:50%;background:var(--mist);color:var(--water);font-weight:600;font-size:14px;margin-bottom:10px}
#water{scroll-margin-top:80px}#match{scroll-margin-top:80px}
.sys{border:1px solid var(--line);border-radius:14px;padding:14px 16px;margin:10px 0;background:#fff;cursor:pointer;display:block;width:100%;text-align:left;font:inherit;color:inherit}
.sys:hover,.sys.on{border-color:var(--water);background:var(--mist)}
.sys b{display:block}
.facts{display:grid;grid-template-columns:repeat(2,1fr);gap:12px;margin:14px 0}@media(max-width:600px){.facts{grid-template-columns:1fr}}
.fact{border-radius:14px;padding:14px 16px;background:var(--mist)}
.fact.warn{background:var(--warnbg)}.fact.bad{background:var(--badbg)}.fact.ok{background:var(--okbg)}
.fact .k{font-size:13px;color:var(--mut);text-transform:uppercase;letter-spacing:.08em;font-weight:600}
.fact .v{font-family:Fraunces,serif;font-size:24px;color:var(--ink);margin:2px 0}
.fact p{margin:4px 0 0;font-size:15px}
table{width:100%;border-collapse:collapse;font-size:15px}td,th{text-align:left;padding:9px 6px;border-bottom:1px solid var(--line);vertical-align:top}th{color:var(--mut);font-weight:600;font-size:13px;text-transform:uppercase;letter-spacing:.06em}
.opts{display:grid;gap:9px}
.opt{display:flex;gap:11px;align-items:flex-start;border:1px solid var(--line);border-radius:13px;padding:12px 14px;cursor:pointer;background:#fff}
.opt:has(input:checked){border-color:var(--sage);background:var(--okbg)}
.opt input{margin-top:5px;width:18px;height:18px;accent-color:var(--moss)}
.opt small{display:block;color:var(--mut);font-size:14px}
.tag{display:inline-block;background:var(--mist);color:var(--water);border-radius:20px;padding:2px 11px;font-size:13px;font-weight:600;margin:0 6px 6px 0}
.tag.auto{background:var(--sun);color:var(--warn)}
.pick{border-left:5px solid var(--sage)}
.prod{border:1px solid var(--line);border-radius:14px;padding:16px;margin:12px 0;background:#fff}
.prod b{display:block;font-size:18px}.prod a.amz{display:inline-block;margin-top:12px;padding:9px 16px;border-radius:999px;background:var(--moss);color:#fff;text-decoration:none;font-weight:600;font-size:15px}.prod .src{font-size:13px;color:var(--mut);margin-top:6px}
.note{background:var(--warnbg);color:var(--warn);border-radius:13px;padding:13px 16px;font-size:15px;margin:14px 0}
.coming{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}@media(max-width:1000px){.coming{grid-template-columns:repeat(2,1fr)}}@media(max-width:600px){.coming{grid-template-columns:1fr}}
.coming div{border:1px dashed #CFC8BA;border-radius:16px;padding:18px;color:var(--mut)}
.coming div::after{content:"Coming soon";display:block;margin-top:8px;font-size:13px;font-weight:600;color:var(--sage)}
.coming b{display:block;color:var(--moss);font-family:Fraunces,serif;font-weight:500;font-size:19px}
.coming a{display:block;border:1px solid var(--sage);border-radius:16px;padding:18px;color:var(--ink);text-decoration:none;background:#fff}.coming a:hover{background:var(--okbg)}
.coming a b{display:block;color:var(--moss);font-family:Fraunces,serif;font-weight:500;font-size:19px}.coming a i{display:block;font-style:normal;color:var(--water);font-weight:600;font-size:14px;margin-top:8px}
.ghero{position:relative;min-height:340px;display:flex;align-items:flex-end;background:#cfd8d3 center/cover no-repeat;color:#fff}
.ghero::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(20,32,26,.05) 0%,rgba(20,32,26,.35) 50%,rgba(20,32,26,.75) 100%)}
.ghero .wrap{position:relative;z-index:1;padding:110px 22px 40px;width:100%}
.ghero h1{color:#fff;font-size:clamp(34px,5vw,52px);margin:0 0 10px;max-width:760px}.ghero p{margin:0;max-width:640px;color:#F1F4F0;font-size:19px}
.guide{max-width:760px;padding:34px 0 60px}.guide h2{font-size:28px;margin:38px 0 10px}.guide h3{font-size:21px;margin:22px 0 6px}
.guide ol,.guide ul{padding-left:22px}.guide li{margin:6px 0}
.guide .rank{counter-reset:r;list-style:none;padding:0}.rank li{counter-increment:r;position:relative;background:var(--paper);border:1px solid var(--line);border-radius:16px;padding:16px 18px 16px 64px;margin:12px 0}
.rank li::before{content:counter(r);position:absolute;left:18px;top:16px;width:32px;height:32px;border-radius:50%;background:var(--mist);color:var(--water);font-weight:600;display:grid;place-items:center}
.rank li b{display:block;font-family:Fraunces,serif;font-weight:500;font-size:20px;color:var(--moss)}
.srcs{font-size:14px;color:var(--mut)}.srcs li{margin:4px 0}.credit{font-size:13px;color:var(--mut);margin-top:30px}
.prose{max-width:720px}.prose h1{font-size:44px;margin:56px 0 10px}.prose h2{font-size:27px;margin-top:34px}
footer{border-top:1px solid var(--line);padding:34px 0 50px;color:var(--mut);font-size:14px}
footer nav{display:flex;gap:18px;flex-wrap:wrap;margin-top:10px}footer a{color:var(--mut)}
.spin{display:inline-block;width:16px;height:16px;border:2px solid var(--line);border-top-color:var(--water);border-radius:50%;animation:s 0.8s linear infinite;vertical-align:-3px;margin-right:8px}@keyframes s{to{transform:rotate(360deg)}}
"""

def page(path, title, desc, body, scripts="", ld=None):
    url = SITE + "/" + path
    ldj = ""
    if ld:
        ldj = '<script type="application/ld+json">' + json.dumps(ld).replace("</","<\\/") + '</script>'
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="My Water Match">
<meta property="og:image" content="{IMG_HERO}&w=1200&h=630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
{FONTS}
<link rel="stylesheet" href="/assets/site.css?v=1230">
{ldj}
</head>
<body>
<header class="nav"><div class="wrap">
  <a class="brand" href="/">{LOGO} My Water Match</a>
  <nav><ul>
    <li><a href="/#water">Check your water</a></li>
    <li><a href="/#match">Filter match</a></li>
    <li><a href="/#guides">Guides</a></li>
    <li class="hide-s"><a href="/how-we-check/">How we check</a></li>
  </ul></nav>
</div></header>
{body}
<footer><div class="wrap">
  <div>My Water Match is an independent guide. We explain what public records and filter certifications say; we don't test water or give medical advice.</div>
  <nav><a href="/faucet-filter-wont-fit/">Faucet filter won't fit?</a><a href="/bottled-water-ranked/">Bottled water, ranked</a><a href="/water-types/">Know your water types</a><a href="/microplastics/">Microplastics</a><a href="/filter-reminder/">Filter change reminder</a><a href="/about/">About</a><a href="/how-we-check/">How we check</a><a href="/disclosure/">Disclosure</a><a href="/privacy/">Privacy</a></nav>
</div></footer>
{scripts}
</body>
</html>
"""
    out = OUT / path / "index.html" if path else OUT / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html)

HOME = f"""
<section class="hero" style="background-image:url('{IMG_HERO}&w=1800&h=1200');background-position:center 55%">
 <div class="wrap">
  <h1>Certified filters, matched to your tap water</h1>
  <p class="lede">Enter your zip code to see what public records say about your water system. Then get the filters that are actually certified for what's in it.</p>
  <form class="zipbox" id="zipform" autocomplete="off">
    <input id="zip" inputmode="numeric" pattern="[0-9]{{5}}" maxlength="5" placeholder="Your zip code" aria-label="Your zip code" required>
    <button class="btn" type="submit">Check my water</button>
  </form>
  <p class="small">United States public water systems. Free, no sign-up.</p>
 </div>
</section>

<section class="band" id="water"><div class="wrap">
  <p class="eyebrow">Step 1</p>
  <h2 style="font-size:36px;margin:0 0 8px">What the records say about your water</h2>
  <p style="max-width:680px;color:var(--mut);margin:0 0 10px">We read two public EPA sources: the national list of community water systems, with their violation and lead pipe records, and the EPA's nationwide PFAS testing of water systems (UCMR).</p>
  <div id="wresult"><div class="card"><p style="margin:0">Enter your zip code above to start. On a private well? Your water isn't in these records; <a href="#match">skip to the filter match</a> after a well test.</p></div></div>
</div></section>

<section class="band paper" id="match"><div class="wrap two" style="align-items:start">
 <div>
  <p class="eyebrow">Step 2</p>
  <h2 style="font-size:36px;margin:0 0 8px">Your filter match</h2>
  <p style="color:var(--mut);margin:0 0 6px">Anything your records flagged is ticked for you. Add what you know from your own water report, then see what fits your home.</p>
  <form id="f">
  <div class="card">
    <h3>What do you want out of your water?</h3>
    <div class="opts">
      <label class="opt"><input type="checkbox" name="c" value="pfas"><span>PFAS ("forever chemicals"), such as PFOA or PFOS</span></label>
      <label class="opt"><input type="checkbox" name="c" value="lead"><span>Lead<small>Usually from older pipes in or near the home, not the treatment plant.</small></span></label>
      <label class="opt"><input type="checkbox" name="c" value="chlorine"><span>Chlorine or chloramine taste and smell</span></label>
      <label class="opt"><input type="checkbox" name="c" value="nitrate"><span>Nitrate</span></label>
      <label class="opt"><input type="checkbox" name="c" value="arsenic"><span>Arsenic</span></label>
      <label class="opt"><input type="checkbox" name="c" value="fluoride"><span>Fluoride, and I want it out</span></label>
      <label class="opt"><input type="checkbox" name="c" value="hard"><span>Hard water, white scale on taps and kettles</span></label>
    </div>
  </div>
  <div class="card">
    <h3>Can you change the plumbing?</h3>
    <div class="opts">
      <label class="opt"><input type="radio" name="home" value="rent" checked><span>No, I rent or don't want to install anything</span></label>
      <label class="opt"><input type="radio" name="home" value="own"><span>Yes, I can fit something under the sink</span></label>
    </div>
  </div>
  <div class="card">
    <h3>How much do you want to spend up front?</h3>
    <div class="opts">
      <label class="opt"><input type="radio" name="bud" value="low" checked><span>As little as possible<small>Pitchers and faucet filters.</small></span></label>
      <label class="opt"><input type="radio" name="bud" value="high"><span>I'll pay more for the right system<small>Countertop or under-sink systems.</small></span></label>
    </div>
  </div>
  <button class="btn" type="submit" style="width:100%;padding:17px">Show my match</button>
  </form>
 </div>
 <div>
  <div class="photo" style="background-image:url('{IMG_TAP}&w=900&h=1125')" role="img" aria-label="A hand filling a glass of water at a kitchen tap"></div>
  <div id="result"></div>
 </div>
</div></section>

<section class="band"><div class="wrap">
  <p class="eyebrow">Before you buy</p>
  <h2 style="font-size:32px;margin:0 0 18px">How to check any filter in three steps</h2>
  <div class="grid3">
    <div class="step"><span class="num">1</span><b>Read the exact claim</b>"Certified to NSF/ANSI 53 for lead reduction" is a certification. "Tested to NSF standards" is not.</div>
    <div class="step"><span class="num">2</span><b>Look it up yourself</b>Find the model in the certifier's own listings: <a href="https://info.nsf.org/Certified/DWTU/" target="_blank" rel="noopener">NSF</a>, or IAPMO or WQA if the box names them.</div>
    <div class="step"><span class="num">3</span><b>Match it to your water</b>NSF/ANSI 42 covers taste and smell. 53 covers health claims like lead and PFAS. 58 is reverse osmosis, for nitrate, arsenic and fluoride.</div>
  </div>
</div></section>

<section class="band paper" id="guides" style="scroll-margin-top:80px"><div class="wrap">
  <p class="eyebrow">Guides</p>
  <h2 style="font-size:30px;margin:0 0 18px">More about the water you live with</h2>
  <div class="coming">
    <a href="/microplastics/"><b>Microplastics</b>What's known, what filters can claim, and what they can't.<i>Read the guide</i></a>
    <a href="/bottled-water-ranked/"><b>Bottled water, ranked</b>From healthiest to least, by where the water comes from and what the bottle is made of.<i>Read the ranking</i></a>
    <a href="/water-types/"><b>Know your water types</b>Tap, purified, spring, alkaline, reverse osmosis and more, in plain words.<i>Learn the types</i></a>
    <div><b>Refill near you</b>Places near your zip code where you can refill your own container for less.</div>
    <div><b>Data centers and local water</b>Where new data centers draw water, and what it means for nearby supplies.</div>
    <a href="/faucet-filter-wont-fit/"><b>Filter won't fit your faucet?</b>Common fixes for fitting a faucet filter: adapters, pull-out and sprayer faucets, and leaks at the connection.<i>See the fixes</i></a>
  </div>
</div></section>
"""

JS = r"""
<script>
const ICAT='https://services.arcgis.com/cJ9YHowT8TU7DUyn/ArcGIS/rest/services/Community_Water_Systems_June_8_2024_all_CWS/FeatureServer/477/query';
const PFASURL='https://services.arcgis.com/cJ9YHowT8TU7DUyn/ArcGIS/rest/services/PFAS_Analytic_Tools_Layers/FeatureServer/1/query';
const PRODUCTS=[
 {name:"Brita Elite filter",amz:"Brita Elite replacement filter",asin:"B01MU7973W",kind:"Pitcher",cost:"low",what:"Certified to NSF/ANSI 53 for lead when used in the Brita Pacifica pitcher. Lasts about 120 gallons, about 6 months.",src:"Brita's lead page",url:"https://www.brita.com/landing/lead/",covers:["lead"]},
 {name:"ZeroWater 5-Stage filter",amz:"ZeroWater 5-Stage replacement filter",asin:"B001CUQ1C8",kind:"Pitcher or dispenser",cost:"low",what:"ZeroWater says the filter is IAPMO certified to reduce PFOA and PFOS, lead, chlorine, chromium and mercury. Pennsylvania's environment department lists ZeroWater pitchers as NSF/ANSI 53 certified for PFOA and PFOS (April 2024 list).",src:"ZeroWater's certification page",url:"https://zerowater.com/pages/performance-certification",covers:["pfas","lead","chlorine"]},
 {name:"PUR PLUS faucet filter (RF9999)",amz:"PUR PLUS RF9999 faucet filter",asin:"B0009G6MLQ",kind:"Faucet mount",cost:"low",what:"Certified by IAPMO to NSF/ANSI 42, 53 and 401, including lead, total PFAS and chlorine taste and odor. Rated for 100 gallons.",src:"PUR's product data sheet",url:"https://www.pur.com/wp-content/uploads/NEW-PDS_RF9999_FM_28OCT25.pdf",covers:["pfas","lead","chlorine"]},
 {name:"Aquasana Claryum 2-Stage",amz:"Aquasana Claryum 2-Stage AQ-6200",asin:"B0FN9H89K7",kind:"Under sink",cost:"high",under:true,what:"WQA Gold Seal to NSF/ANSI 42, 53 and 401, with certified reduction of PFOA and PFOS, lead, chlorine and chloramine. Up to 500 gallons or 6 months. Aquasana says no plumber is needed.",src:"Aquasana's product page",url:"https://www.aquasana.com/under-sink-water-filters/claryum-2-stage-AQ_6200_M.html",covers:["pfas","lead","chlorine"]},
 {name:"AquaTru Classic",amz:"AquaTru Classic countertop reverse osmosis",kind:"Countertop reverse osmosis, no plumbing",cost:"high",what:"AquaTru says it is certified by IAPMO to NSF/ANSI 42, 53, 58 and 401, with certified claims including PFOA and PFOS, lead, arsenic, nitrate, fluoride and chlorine. Plugs into a wall socket; you fill it by hand.",src:"AquaTru's product page",url:"https://aquatru.com/products/countertop-reverse-osmosis-water-purifier",covers:["pfas","lead","chlorine","nitrate","arsenic","fluoride"]},
 {name:"Aquasana OptimH2O reverse osmosis (AQ-RO-3)",amz:"Aquasana OptimH2O AQ-RO-3",kind:"Under-sink reverse osmosis",cost:"high",under:true,what:"Certified by WQA: NSF/ANSI 53 for PFOA and PFOS and lead, NSF/ANSI 58 for arsenic (the pentavalent form only), nitrate and fluoride, NSF/ANSI 42 for chlorine and chloramine.",src:"Aquasana's performance data sheet",url:"https://aquasana.com/on/demandware.static/-/Sites-aquasana-Library/default/dwd945d86f/PDF/AQ-RO-3_Performance_Data.pdf",covers:["pfas","lead","chlorine","nitrate","arsenic","fluoride"]}
];
const NEEDS={
 pfas:{label:"PFAS",cert:"NSF/ANSI 53 (carbon) or NSF/ANSI 58 (reverse osmosis) with a PFOA/PFOS or Total PFAS claim",tier:1},
 lead:{label:"Lead",cert:"NSF/ANSI 53 with a lead reduction claim",tier:0},
 chlorine:{label:"Chlorine taste",cert:"NSF/ANSI 42 for chlorine (or chloramine) taste and odor",tier:0},
 nitrate:{label:"Nitrate",cert:"NSF/ANSI 58 (reverse osmosis) with a nitrate claim",tier:2},
 arsenic:{label:"Arsenic",cert:"NSF/ANSI 58 (reverse osmosis) with an arsenic claim; check which form of arsenic it covers",tier:2},
 fluoride:{label:"Fluoride",cert:"NSF/ANSI 58 (reverse osmosis) with a fluoride claim",tier:2}
};
const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const num=n=>(n==null||isNaN(n))?'0':Number(n).toLocaleString('en-US');
const W=document.getElementById('wresult');
let systems=[];
async function q(url,params){const u=url+'?'+new URLSearchParams(Object.assign({f:'json'},params));const r=await fetch(u);if(!r.ok)throw new Error('HTTP '+r.status);const j=await r.json();if(j.error)throw new Error(j.error.message||'error');return j.features.map(f=>f.attributes);}
const ICATF='PWS_NAME,PWSID,CITY_SERVED,COUNTY_SERVED,ZIP_CODE_SERVED,POPULATION_SERVED_COUNT,SOURCE_WATER_TYPE,HBV_COUNT_QTRS_5YRS,LEAD_ALE_COUNT_5YRS,NUM_LEAD_SERVICE_LINES,NUM_GALVANIZED_REQUIRING_REPLACEMENT_SL,NUM_LEAD_STATUS_UNKNOWN_SL,TOTAL_NUM_SERVICE_LINES_REPORTED,DFR_URL';
const hasZip=(list,zip)=>String(list||'').split(/[^0-9]+/).filter(Boolean).map(z=>z.padStart(5,'0')).includes(zip);
async function place(zip){try{const r=await fetch('https://api.zippopotam.us/us/'+zip);if(!r.ok)return null;const j=await r.json();const p=(j.places||[])[0];return p?{city:String(p['place name']||'').toUpperCase(),st:String(p['state abbreviation']||'').toUpperCase()}:null;}catch(e){return null;}}
document.getElementById('zipform').addEventListener('submit',async e=>{
 e.preventDefault();const zip=document.getElementById('zip').value.trim();
 if(!/^\d{5}$/.test(zip)){W.innerHTML='<div class="card">Please enter a 5 digit zip code.</div>';return;}
 location.hash='water';W.innerHTML='<div class="card"><span class="spin"></span>Looking up water systems for '+zip+'…</div>';
 const map={};const z=zip.replace(/^0+/,'');
 try{
  const [a,b,pl]=await Promise.all([
   q(PFASURL,{where:"ZIP_Codes_Served LIKE '%"+z+"%'",outFields:'F_PWS_ID,PWS_Name,Population_Served,ZIP_Codes_Served',returnDistinctValues:true,returnGeometry:false}),
   q(ICAT,{where:"ZIP_CODE_SERVED LIKE '%"+z+"%'",outFields:'PWSID,PWS_NAME,POPULATION_SERVED_COUNT,ZIP_CODE_SERVED',resultRecordCount:50}),
   place(zip)
  ]);
  a.filter(r=>hasZip(r.ZIP_Codes_Served,zip)).forEach(r=>{const id=(r.F_PWS_ID||'').trim();if(id&&!map[id])map[id]={id,name:r.PWS_Name,pop:r.Population_Served};});
  b.filter(r=>hasZip(r.ZIP_CODE_SERVED,zip)).forEach(r=>{const id=(r.PWSID||'').trim();if(id&&!map[id])map[id]={id,name:r.PWS_NAME,pop:r.POPULATION_SERVED_COUNT};});
  if(pl&&pl.city&&/^[A-Z]{2}$/.test(pl.st)){
   const c=pl.city.replace(/[^A-Z0-9 .-]/g,'').trim();
   if(c){try{const r=await q(ICAT,{where:"PWSID LIKE '"+pl.st+"%' AND POPULATION_SERVED_COUNT>=1000 AND (UPPER(CITY_SERVED) LIKE '%"+c+"%' OR UPPER(PWS_NAME) LIKE '%"+c+"%')",outFields:'PWSID,PWS_NAME,POPULATION_SERVED_COUNT',orderByFields:'POPULATION_SERVED_COUNT DESC',resultRecordCount:6});
    r.forEach(x=>{const id=(x.PWSID||'').trim();if(id&&!map[id])map[id]={id,name:x.PWS_NAME,pop:x.POPULATION_SERVED_COUNT};});}catch(e){}}
  }
 }catch(err){W.innerHTML='<div class="card">We couldn\'t reach the EPA records just now. Please try again in a minute, or <a href="https://sdwis.epa.gov/ords/safewater/f?p=136:102" target="_blank" rel="noopener">find your water report on the EPA\'s site</a>.</div>';return;}
 systems=Object.values(map).sort((x,y)=>(y.pop||0)-(x.pop||0));
 if(!systems.length){W.innerHTML='<div class="card"><h3>We couldn\'t find a water system for '+zip+'</h3><p>Not every system lists the zip codes it serves, and private wells aren\'t in these records. Try a neighboring zip code, or <a href="https://sdwis.epa.gov/ords/safewater/f?p=136:102" target="_blank" rel="noopener">find your water report on the EPA\'s site</a>. You can still use the <a href="#match">filter match</a>.</p></div>';return;}
 if(systems.length===1){showSystem(0);return;}
 W.innerHTML='<div class="card"><h3>'+systems.length+' water systems serve '+zip+' or its town</h3><p class="small" style="margin-top:0">Your water bill names your supplier. Pick yours:</p>'+systems.map((s,i)=>'<button class="sys" onclick="showSystem('+i+')"><b>'+esc(s.name)+'</b><span class="small">Serves about '+num(s.pop)+' people</span></button>').join('')+'</div>';
});
async function showSystem(i){
 const sys=systems[i];const id=String(sys.id).replace(/[^A-Za-z0-9]/g,'');
 W.innerHTML='<div class="card"><span class="spin"></span>Reading records for '+esc(sys.name)+'…</div>';
 let s={PWS_NAME:sys.name,PWSID:id,POPULATION_SERVED_COUNT:sys.pop},have=false;
 try{const r=await q(ICAT,{where:"PWSID='"+id+"'",outFields:ICATF,resultRecordCount:1});if(r.length){s=r[0];have=true;}}catch(err){}
 const swt=(s.SOURCE_WATER_TYPE||'').toUpperCase();
 const src=swt.startsWith('G')?'Groundwater':(swt.startsWith('S')?'Surface water':'');
 const hbv=Number(s.HBV_COUNT_QTRS_5YRS)||0, ale=Number(s.LEAD_ALE_COUNT_5YRS)||0;
 const lsl=Number(s.NUM_LEAD_SERVICE_LINES)||0, galv=Number(s.NUM_GALVANIZED_REQUIRING_REPLACEMENT_SL)||0, unk=Number(s.NUM_LEAD_STATUS_UNKNOWN_SL)||0, tot=Number(s.TOTAL_NUM_SERVICE_LINES_REPORTED)||0;
 let h='<div class="card"><h3>'+esc(s.PWS_NAME)+'</h3><p class="small" style="margin-top:0">System ID '+esc(id)+(s.CITY_SERVED?' · '+esc(s.CITY_SERVED):'')+' · serves about '+num(s.POPULATION_SERVED_COUNT)+' people'+(src?' · '+src:'')+'</p><div class="facts">';
 if(have){
  h+='<div class="fact '+(hbv?'bad':'ok')+'"><div class="k">Health-based violations</div><div class="v">'+(hbv?hbv+' quarter'+(hbv>1?'s':''):'None')+'</div><p>Quarters with a violation in the last 5 years, per EPA compliance records.'+(hbv?' ':' None means no EPA legal limit was broken, not that nothing is in the water. ')+(s.DFR_URL?'<a href="'+esc(String(s.DFR_URL).trim())+'" target="_blank" rel="noopener">See the EPA report</a>':'')+'</p></div>';
  h+='<div class="fact '+(ale?'bad':'ok')+'"><div class="k">Lead above the action level</div><div class="v">'+(ale?ale+' time'+(ale>1?'s':''):'None')+'</div><p>Times in the last 5 years of tap sampling.</p></div>';
  h+='<div class="fact '+((lsl||galv||unk)?'warn':'ok')+'"><div class="k">Lead pipes reported</div><div class="v">'+(tot?num(lsl+galv)+' of '+num(tot):'Not reported')+'</div><p>'+(tot?num(lsl)+' lead and '+num(galv)+' galvanized lines to replace; '+num(unk)+' still unknown.':'No service line count reported yet.')+'</p></div>';
 }else{h+='<div class="fact"><div class="k">Violations and lead records</div><p>Not found in EPA\'s system table for this ID. <a href="https://sdwis.epa.gov/ords/safewater/f?p=136:102" target="_blank" rel="noopener">Find your water report</a>.</p></div>';}
 h+='<div class="fact" id="pfasfact"><div class="k">PFAS testing (EPA UCMR)</div><div class="v"><span class="spin"></span></div><p>Checking EPA results…</p></div>';
 h+='</div><div class="card" style="margin:16px 0 0;background:var(--mist);border:0"><p style="margin:0"><b>Passing EPA rules isn\'t the same as clean water.</b> EPA limits are legal limits, and many were set decades ago. Some contaminants have no legal limit at all. To see this system\'s test results compared with health-based guidelines, visit <a href="https://www.ewg.org/tapwater/system.php?pws='+encodeURIComponent(id)+'" target="_blank" rel="noopener">the Environmental Working Group\'s Tap Water Database</a>. EWG is an independent nonprofit that gathers state test results nationwide, and we\'re grateful for that work.</p></div><p class="small">These records can lag behind; the EPA system list we read was published in June 2024. Your utility\'s yearly water quality report has the latest results.'+(systems.length>1?' <a href="#" onclick="document.getElementById(\'zipform\').requestSubmit();return false">Pick a different system</a>':'')+'</p></div>';
 W.innerHTML=h;
 if(ale||lsl||galv||unk) tick('lead');
 const f=document.getElementById('pfasfact');
 let cyc='UCMR 5',rows=[],n=0;
 try{
  n=(await (await fetch(PFASURL+'?'+new URLSearchParams({f:'json',where:"F_PWS_ID='"+id+"' AND UCMR_Cycle LIKE 'UCMR 5%'",returnCountOnly:true}))).json()).count||0;
  if(!n){cyc='UCMR 3';n=(await (await fetch(PFASURL+'?'+new URLSearchParams({f:'json',where:"F_PWS_ID='"+id+"' AND UCMR_Cycle LIKE 'UCMR 3%'",returnCountOnly:true}))).json()).count||0;}
  if(n)rows=await q(PFASURL,{where:"F_PWS_ID='"+id+"' AND UCMR_Cycle LIKE '"+cyc+"%' AND Result_At_or_Above_UCMR_MRL='Yes'",outFields:'Contaminant,Analytical_Result_Value__ng_L_,Collection_Date',returnGeometry:false,resultRecordCount:2000});
 }catch(err){f.innerHTML='<div class="k">PFAS testing (EPA UCMR)</div><p>We couldn\'t reach EPA\'s PFAS results just now. <a href="https://www.epa.gov/dwucmr/fifth-unregulated-contaminant-monitoring-rule-data-finder" target="_blank" rel="noopener">Check the EPA data finder</a>.</p>';return;}
 const label=cyc==='UCMR 5'?'EPA testing 2023 to 2025':'older EPA testing, 2013 to 2015';
 if(!n){f.innerHTML='<div class="k">PFAS testing (EPA UCMR)</div><div class="v">No results</div><p>EPA\'s national PFAS testing lists no results for this system. Smaller systems weren\'t all required to test. <a href="https://www.epa.gov/dwucmr/fifth-unregulated-contaminant-monitoring-rule-data-finder" target="_blank" rel="noopener">EPA data finder</a></p>';return;}
 rows=rows.filter(r=>!/lithium/i.test(r.Contaminant||''));
 const det={};rows.forEach(r=>{const v=Number(r.Analytical_Result_Value__ng_L_);const c=(r.Contaminant||'').trim();if(v>0&&(!det[c]||v>det[c]))det[c]=v;});
 const names=Object.keys(det).sort((x,y)=>det[y]-det[x]);
 if(!names.length){f.className='fact ok';f.innerHTML='<div class="k">PFAS testing (EPA UCMR)</div><div class="v">None found</div><p>'+num(n)+' results from '+label+', none at or above EPA\'s reporting level.</p>';return;}
 tick('pfas');
 const pfoa=det['PFOA']||0,pfos=det['PFOS']||0,over=(pfoa>4||pfos>4);
 f.className='fact '+(over?'bad':'warn');
 f.innerHTML='<div class="k">PFAS testing (EPA UCMR)</div><div class="v">'+names.length+' PFAS found</div><p>From '+label+'. '+(pfoa?'Highest PFOA result: <b>'+pfoa+' ppt</b>. ':'')+(pfos?'Highest PFOS result: <b>'+pfos+' ppt</b>. ':'')+'EPA\'s limit for each is 4.0 ppt as a yearly average.</p><details style="margin-top:6px"><summary class="small">All PFAS found</summary><table><tr><th>Chemical</th><th>Highest result</th></tr>'+names.map(x=>'<tr><td>'+esc(x)+'</td><td>'+det[x]+' ppt</td></tr>').join('')+'</table><p class="small">One high sample is not the same as breaking the yearly-average limit.</p></details>';
}
function tick(v){const el=document.querySelector('input[name=c][value='+v+']');if(el&&!el.checked){el.checked=true;el.closest('.opt').insertAdjacentHTML('beforeend','<span class="tag auto" style="margin-left:auto;align-self:center">from your records</span>');}}
document.getElementById('f').addEventListener('submit',e=>{
 e.preventDefault();
 const fd=new FormData(e.target);const home=fd.get('home'),bud=fd.get('bud');
 const cs=fd.getAll('c');const hard=cs.includes('hard');const needs=cs.filter(c=>c!=='hard');
 let h='';
 if(!needs.length&&!hard){h+='<div class="card pick"><h3>Tick at least one item</h3><p>If your records and report show nothing of concern and the taste is fine, you may not need a filter at all.</p></div>';show(h);return;}
 if(needs.length){
  const tier=Math.max(...needs.map(n=>NEEDS[n].tier));let type,why;
  if(tier===2){type=home==='own'?"An under-sink reverse osmosis system":"A countertop reverse osmosis system";why="Reverse osmosis is the filter type that carries certified claims for nitrate, arsenic and fluoride. Ordinary carbon pitchers don't.";}
  else if(tier===1){type=bud==='low'?"A pitcher or faucet filter certified for PFAS":(home==='own'?"An under-sink filter certified for PFOA and PFOS":"A countertop system certified for PFOA and PFOS");why="PFAS claims sit under NSF/ANSI 53 for carbon filters and NSF/ANSI 58 for reverse osmosis. Many popular pitchers carry no PFAS claim, so check the claim, not the brand.";}
  else{type=bud==='low'?"A certified pitcher or faucet filter":(home==='own'?"An under-sink carbon filter":"A faucet filter or countertop system");why="Lead and chlorine taste are covered by certified carbon filters, which are the cheapest option.";}
  h+='<div class="card pick"><h3>'+type+'</h3><p>'+why+'</p>'+needs.map(n=>'<span class="tag">'+NEEDS[n].label+'</span>').join('')+'<table><tr><th>For</th><th>The certification to look for</th></tr>'+needs.map(n=>'<tr><td>'+NEEDS[n].label+'</td><td>'+NEEDS[n].cert+'</td></tr>').join('')+'</table></div>';
  const list=PRODUCTS.filter(p=>needs.every(n=>p.covers.includes(n))&&!(home==='rent'&&p.under));
  const fit=list.filter(p=>p.cost===bud),other=list.filter(p=>p.cost!==bud);
  const card=p=>'<div class="prod"><b>'+p.name+'</b><span class="tag">'+p.kind+'</span><br>'+p.what+'<div class="src">Source: <a href="'+p.url+'" target="_blank" rel="noopener">'+p.src+'</a>. Check the certifier\'s listing before you buy.</div>'+(p.amz?'<a class="amz" href="'+(p.asin?'https://www.amazon.com/dp/'+p.asin+'?tag=mywatermatch-20':'https://www.amazon.com/s?k='+encodeURIComponent(p.amz)+'&tag=mywatermatch-20')+'" target="_blank" rel="sponsored noopener">See it on Amazon</a>'+(p.asin?'':'<div class="src">Match the model name on Amazon to the one above.</div>')+'':'')+'<div class="src"><a href="/filter-reminder/">Set a reminder to change it</a></div></div>';
  h+='<div class="card"><h3>Filters that carry every claim you ticked</h3>';
  if(fit.length)h+=fit.map(card).join('');
  if(other.length)h+=(fit.length?'<p><b>'+(bud==='low'?'If you can spend more':'Cheaper options that also qualify')+':</b></p>':'<p>'+(bud==='low'?'Nothing in the low price range carries every claim you ticked. These do, and cost more:':'These carry every claim you ticked:')+'</p>')+other.map(card).join('');
  if(!list.length)h+='<p>No filter we track covers every item you ticked'+(home==='rent'?' without plumbing changes':'')+'. Use the certification list above to check any filter.</p>';
  h+='<div class="note"><b>Certified or only tested?</b> Some systems say they are "tested to" a standard for PFAS. That means a lab ran a test, not that a certifier lists the claim. Only certified claims count here.</div></div>';
 }
 if(hard)h+='<div class="note"><b>Hard water:</b> a drinking water filter won\'t stop scale. That\'s a job for a water softener, which treats the whole house.</div>';
 show(h);
});
function show(h){const r=document.getElementById('result');r.innerHTML=h;r.scrollIntoView({behavior:'smooth',block:'start'});}
</script>
"""

page("", "My Water Match: certified filters matched to your tap water",
     "Enter your zip code to see what EPA records say about your water system, then find filters certified for what's in it.",
     HOME, JS, ld={"@context":"https://schema.org","@type":"WebSite","name":"My Water Match","url":SITE+"/"})

def prose(path,title,desc,inner):
    page(path,title+" | My Water Match",desc,'<main class="wrap"><div class="prose">'+inner+'</div></main>')

prose("how-we-check/","How we check","Where My Water Match's water records and filter certifications come from.","""
<h1>How we check</h1>
<p>Everything on My Water Match comes from public records or from the certifiers that test water filters. We don't sell water tests, and no brand pays to be listed.</p>
<h2>Your water system</h2>
<p>When you enter a zip code, your browser reads the EPA's national table of community water systems, built from the EPA's compliance records (ECHO and SDWIS) and Census data and used in the EPA's Water ICAT map. It lists the zip codes each system says it serves, health-based violations over the last five years, lead action level exceedances, and the lead service line counts systems have reported. Some systems don't report every zip code they serve, so a missing result doesn't mean you have no water system.</p>
<h2>PFAS results</h2>
<p>PFAS results come from the EPA's PFAS Analytic Tools data, which includes the national Unregulated Contaminant Monitoring Rule (UCMR) testing. We show the highest result found for each chemical. The EPA's drinking water limit for PFOA and for PFOS is 4.0 parts per trillion, measured as a running yearly average, so one high sample is not the same as breaking the limit. In May 2026 the EPA proposed moving the compliance date for those limits to 2031.</p>
<h2>Filter certifications</h2>
<p>We only list a filter for a contaminant when the maker's own published certification, or the certifier's listing, names that claim. "Tested to" a standard doesn't count. NSF/ANSI 42 covers taste and smell, 53 covers health claims such as lead and PFOA/PFOS, 58 covers reverse osmosis claims such as nitrate, arsenic and fluoride, and 401 covers some emerging contaminants. Always check the listing before you buy, because certifications change.</p>
<h2>What we don't do</h2>
<p>We don't give medical advice or tell you whether your water is safe to drink. If your utility reports a violation, it must tell customers what to do, and your local health department can help.</p>
""")

prose("about/","About","About My Water Match, an independent guide to tap water records and certified filters.","""
<h1>About</h1>
<p>My Water Match is an independent guide for people who want to know what is in their tap water and which filters are actually certified to deal with it. It puts public EPA records and filter certifications in one calm place, in plain words.</p>
<p>We started with the core: your water system's records and a filter match. We've added <a href="/bottled-water-ranked/">bottled water, ranked</a>, <a href="/water-types/">a guide to water types</a>, <a href="/faucet-filter-wont-fit/">fixes for faucet filters that won't fit</a>, <a href="/microplastics/">a guide to microplastics</a> and a <a href="/filter-reminder/">filter change reminder</a>. Next come a refill finder and how new data centers affect local water supplies.</p>
<h2>Contact</h2>
<p>Spotted a mistake or an outdated certification? Email <a href="mailto:hello@mywatermatch.com">hello@mywatermatch.com</a>.</p>
""")

prose("disclosure/","Disclosure","How My Water Match is funded.","""
<h1>Disclosure</h1>
<p>Some links to filters may earn My Water Match a commission if you buy, at no extra cost to you. That never changes which filters we list: a filter appears only when its certified claims match what you ticked, and no brand can pay for a place.</p>
<p>As an Amazon Associate, My Water Match earns from qualifying purchases.</p>
""")

prose("privacy/","Privacy","Privacy at My Water Match.","""
<h1>Privacy</h1>
<p>We don't ask for your name or email to use the site. The zip code you enter is sent straight from your browser to the EPA's public data service to look up your water system; we don't store it. Fonts load from Google Fonts and photos from Unsplash, which may see your IP address like any website you visit.</p>
<p>The filter change reminder works entirely in your browser. The filter and date you pick aren't sent to us. If you add the reminder to Google Calendar, Google's own privacy terms apply to it there.</p>
""")

IMG_FAUCET = "https://images.unsplash.com/photo-1587993730319-7d4b15931268?auto=format&fit=crop&q=72"
IMG_BOTTLE = "https://images.unsplash.com/photo-1553564552-02656d6a2390?auto=format&fit=crop&q=72"

def guide(path, title, desc, img, pos, h1, lede, inner, credit, date="2026-12-29"):
    body = (f'<section class="ghero" style="background-image:url(\'{img}&w=1800&h=900\');background-position:{pos}"><div class="wrap">'
            f'<p class="eyebrow" style="color:#E3EAE5">My Water Match guide</p><h1>{h1}</h1><p>{lede}</p></div></section>'
            f'<main class="wrap"><div class="guide">{inner}<p class="credit">{credit}</p></div></main>')
    ld = {"@context":"https://schema.org","@type":"Article","headline":h1,"description":desc,"image":img+"&w=1200&h=630",
          "datePublished":date,"dateModified":date,"publisher":{"@type":"Organization","name":"My Water Match","url":SITE+"/"},
          "mainEntityOfPage":SITE+"/"+path}
    page(path, title, desc, body, ld=ld)

guide("faucet-filter-wont-fit/",
 "Faucet filter won't fit? Adapters, pull-out faucets and leaks | My Water Match",
 "Why a faucet water filter won't fit or leaks, how to read your faucet's threads, which faucets can't take one, and what to use instead.",
 IMG_FAUCET, "center 45%",
 "Filter won't fit your faucet?",
 "Most fit problems come down to the threads at the tip of your faucet. Here's how to check yours, fix a leak, and what to do when a faucet filter just won't work.",
 """
<h2>First, look at the tip of your faucet</h2>
<p>A faucet filter screws on where the aerator is, the small screen at the end of the spout.</p>
<ol>
 <li><b>Unscrew the aerator</b> and keep its washer. If it's stuck, PUR suggests gripping it with a rubber jar opener or a rubber band.</li>
 <li><b>Check where the threads are.</b> Threads on the outside of the spout usually fit a faucet filter without an adapter. Threads on the inside need one of the adapters in the box.</li>
 <li><b>Try the filter straight out of the box first,</b> then the adapters one at a time. Brita says you may need to try different adapter and washer pairings.</li>
</ol>
<div class="note">Hand tighten only. Brita warns that pliers can damage the threads; its adapters have a notch you can turn with a coin.</div>

<h2>The adapters in the box</h2>
<p>PUR faucet systems come with three adapters: one for outside threads and two for inside threads. Brita includes two adapters for inside threads. If none of them fit, both makers ask you to contact them before you buy anything else.</p>
<p>The two most common aerator sizes in the US are 15/16 inch with outside threads and 55/64 inch with inside threads, both with 27 threads per inch. Hardware stores sell "dual thread" aerators made to fit either one, which tells you which of the two you likely have.</p>

<h2>Faucets a faucet filter won't fit</h2>
<ul>
 <li><b>Pull-out and pull-down faucets.</b> PUR says pull-out and handheld faucets don't work with its systems.</li>
 <li><b>Faucets with a spray setting built into the end.</b> Brita says its system can't attach to these.</li>
</ul>
<p>If that's your faucet, skip the adapter hunt. A pitcher, a countertop dispenser or an under-sink filter does the same job without touching the spout. <a href="/#match">See filters certified for what's in your water</a>, or read <a href="/water-types/">how filtered and reverse osmosis water compare</a>.</p>

<h2>Leaking where it meets the faucet?</h2>
<ol>
 <li><b>Check the washer.</b> Brita says the washer has to sit between the faucet and the adapter.</li>
 <li><b>Tighten the mounting collar</b> by hand and make sure the threads went on straight, not crossed.</li>
 <li><b>Close a small gap with thread seal tape.</b> Philips suggests a few wraps around the adapter's threads.</li>
 <li><b>Leaking from the filter itself?</b> Brita says to make sure the cartridge is locked in place. Water that leaks or sprays out may not be filtered.</li>
</ol>

<h2>Cold water only</h2>
<p>Hot water can ruin a faucet filter. PUR says not to run water above 82°F (28°C) through its filter, and Brita says above 100°F (38°C). Switch the filter to plain tap before you run hot water.</p>

<h2>Sources</h2>
<ul class="srcs">
 <li><a href="https://www.pur.com/pur-support-faqs-faucet-systems/" target="_blank" rel="noopener">PUR faucet system support and FAQs</a>: fit, adapters, stuck aerators, cold water limit</li>
 <li><a href="https://www.brita.com/support/faucet-systems/" target="_blank" rel="noopener">Brita faucet system support</a>: threads and adapters</li>
 <li><a href="https://assets.ctfassets.net/bugnyha6so6z/4PKC6CQTH7BUVB5MC87taz/bfcf16528eba692147ef6d4e3251e2dc/BritaFaucetUserGuide1.pdf" target="_blank" rel="noopener">Brita faucet system user guide (PDF)</a>: spray faucets, pliers, leaks, hot water</li>
 <li><a href="https://www.philips.com.hk/en/c-f/XC000018341/why-is-the-connection-nut-leaking" target="_blank" rel="noopener">Philips support: why is the connection nut leaking</a>: thread seal tape</li>
 <li><a href="https://www.lowes.com/pd/Danco-15-16-in-27M-X-55-64-in-27F-Chrome-Water-saving-Aerator/3646378" target="_blank" rel="noopener">Danco dual thread aerator at Lowe's</a>: the two common aerator sizes</li>
</ul>
""",
 'Photo: Leif Christoph Gottwald on <a href="https://unsplash.com/photos/silver-steel-tube-on-brown-wooden-table-QRUCRhPKInY" target="_blank" rel="noopener">Unsplash</a>.')

guide("bottled-water-ranked/",
 "Bottled water, ranked: healthiest to least by source and bottle | My Water Match",
 "Bottled water ranked by what the bottle is made of and where the water comes from, using FDA label rules and published studies on plastics and PFAS.",
 IMG_BOTTLE, "center 55%",
 "Bottled water, ranked",
 "From healthiest to least, by what the bottle is made of and where the water comes from. No brand pays to be here, and every point links to its source.",
 """
<p>No study ranks bottled water brands for health, so this ranking is ours. It's built on what the research and the label rules below actually say. We rank the two things you can see on the shelf: the container and the source on the label.</p>

<h2>The bottle: best to worst</h2>
<ol class="rank">
 <li><b>Glass</b>No plastic bottle to shed particles or leach antimony. One catch: a 2025 study by France's food safety agency (ANSES) found paint flakes from metal caps in glass-bottled drinks. In water the levels were low, about 4.5 particles per liter in glass against 1.6 in plastic, and cleaning the caps before bottling cut the flakes sharply. That study and the Columbia one below counted different sizes of particles, so their numbers can't be compared directly. We rank glass first because it avoids the bottle wear and heat leaching tied to plastic bottles.</li>
 <li><b>Paper carton</b>Mostly paper, with a thin plastic coating and a thin aluminum layer inside. Less plastic than a bottle, but cartons have been studied far less, so we can't say how much they shed.</li>
 <li><b>Aluminum can</b>Most cans have a thin plastic coating on the inside to protect the metal. In the US these linings are usually made without added BPA. Water touches that lining, not bare metal.</li>
 <li><b>Plastic (PET) bottle, kept cool</b>A 2024 Columbia University study found an average of about 240,000 plastic particles per liter of bottled water, around 90% of them nanoplastics, small enough to pass into the bloodstream. What that means for health isn't known yet. Antimony from PET barely moves at fridge or room temperature.</li>
 <li><b>Any plastic bottle left in the heat</b>Antimony from PET rises with heat and time. In one 2023 study, water kept at 60°C (140°F) for a month went over the EU limit for antimony. That's a hot car in summer. The Columbia team also traced PET particles to bottle wear from squeezing and heat.</li>
</ol>


<h2>If you buy bottled water: our picks</h2>
<p>We picked one brand for each of the top three containers, judged on a clean source and published lab testing, not price or how fancy the label is. Links to Amazon may earn us a commission. That never decides which brand we pick or where a container ranks.</p>
<div class="prod"><b>Glass: Mountain Valley Spring Water</b>Spring water from Garland County, Arkansas, sold in glass bottles, still or sparkling. Its 2025 water report lists all 18 PFAS it tests for as not detected. That list doesn't cover TFA, the PFAS found in some European waters.<div class="src">Source: <a href="https://cdn.shopify.com/s/files/1/0282/3870/8845/files/Mountain_Valley-Water_Quality_Report-2025-EN.pdf" target="_blank" rel="noopener">Mountain Valley 2025 water report</a></div><a class="amz" href="https://www.amazon.com/s?k=Mountain+Valley+Spring+Water+glass+bottle+12+pack&amp;tag=mywatermatch-20" target="_blank" rel="sponsored noopener">See it on Amazon</a></div>
<div class="prod"><b>Carton: JUST Water</b>Spring water from the Glens Falls watershed in New York, in a mostly paper carton. Massachusetts tested it in 2023 and found 0.48 parts per trillion of PFAS in total, among the lowest of the brands with any detected. JUST's own published report doesn't list PFAS.<div class="src">Sources: <a href="https://www.mass.gov/doc/2023-pfas-bottled-water-surveillance-pilot-program/download" target="_blank" rel="noopener">Massachusetts 2023 bottled water PFAS tests</a>, <a href="https://cdn.shopify.com/s/files/1/1628/8781/files/JUST_Water_Quality_Analysis_Report_2021_RL_101221.pdf" target="_blank" rel="noopener">JUST water report</a></div><a class="amz" href="https://www.amazon.com/s?k=JUST+Water+spring+water+carton+12+pack&amp;tag=mywatermatch-20" target="_blank" rel="sponsored noopener">See it on Amazon</a></div>
<div class="prod"><b>Aluminum: Proud Source Water</b>Spring water from Mackay, Idaho, in an aluminum bottle. Its 2022 report from NSF's lab lists all 17 PFAS tested as not detected. Like cans, aluminum bottles have a thin plastic lining inside.<div class="src">Source: <a href="https://inruqrymqosbfeygykdx.supabase.co/storage/v1/object/public/website/items/124/Water%20Quality%20Report%202022.pdf" target="_blank" rel="noopener">Proud Source 2022 water report</a></div><a class="amz" href="https://www.amazon.com/s?k=Proud+Source+Water+aluminum+bottle+12+pack&amp;tag=mywatermatch-20" target="_blank" rel="sponsored noopener">See it on Amazon</a></div>
<p class="small">Close behind: Boxed Water Is Better, a purified water in a carton, measured 0.64 parts per trillion in the same Massachusetts test. We don't pick a plastic bottle, since plastic ranks last above. We left out Acqua Panna: Greenpeace Italy's 2025 tests found it had the highest TFA level of the eight Italian brands tested. Check the brand's newest report before you buy, because results change.</p>
<h2>The source: what the label tells you</h2>
<p>In the US, the FDA sets what each name means. Here's what you're buying, from most to least information about the source. For more on each one, see <a href="/water-types/">Know your water types</a>.</p>
<ol class="rank">
 <li><b>Spring, artesian or mineral water</b>Comes from an underground source that the label must identify. Mineral water has at least 250 ppm of naturally dissolved minerals, and nothing may be added.</li>
 <li><b>Purified, distilled or reverse osmosis water</b>Treated until it meets a set purity standard. It can start as any water, including city tap water, and the label doesn't have to say which.</li>
 <li><b>Water "from a municipal source"</b>This is tap water in a bottle. The FDA requires that wording unless the water was treated enough to be called purified.</li>
 <li><b>Sparkling water</b>In Consumer Reports' 2020 tests of more than 40 brands, sparkling waters were more likely than still waters to have higher levels of PFAS, the "forever chemicals." Some still waters had measurable levels too, so check your brand's latest water quality report.</li>
</ol>

<h2>How bottled water compares with your tap</h2>
<p>Your tap water is overseen by the EPA, and your utility publishes a yearly report. Bottled water is overseen by the FDA instead. A 2009 government review (GAO) found the FDA's protections for bottled water were often weaker than the EPA's for tap water, and its call for better label information was never put into effect. The Columbia researchers also note that earlier studies found far fewer plastic particles in tap water than in bottled water.</p>
<p>If you'd rather drink from the tap, <a href="/#water">check what your water system reports</a> and match a certified filter to it.</p>

<h2>Sources</h2>
<ul class="srcs">
 <li><a href="https://www.law.cornell.edu/cfr/text/21/165.110" target="_blank" rel="noopener">FDA bottled water rules, 21 CFR 165.110</a>: spring, artesian, mineral, purified and municipal source labels</li>
 <li><a href="https://news.climate.columbia.edu/2024/01/08/bottled-water-can-contain-hundreds-of-thousands-of-previously-uncounted-tiny-plastic-bits-study-finds/" target="_blank" rel="noopener">Columbia Climate School, January 2024</a>: nanoplastics in bottled water (study in PNAS)</li>
 <li><a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC10609323/" target="_blank" rel="noopener">Antimony in PET-bottled beverages, Molecules (2023)</a>: heat and storage time</li>
 <li><a href="https://www.zmescience.com/ecology/environmental-issues/glass-more-microplastics-than-plastic" target="_blank" rel="noopener">ZME Science on the 2025 ANSES study</a> (Journal of Food Composition and Analysis): glass bottles and cap paint</li>
 <li><a href="https://www.foodpackagingforum.org/resources/background-articles/can-coatings" target="_blank" rel="noopener">Food Packaging Forum: can coatings</a>: plastic linings inside cans</li>
 <li><a href="https://www.fooddive.com/news/boxed-water-sustainability/438179/" target="_blank" rel="noopener">Food Dive: what boxed water cartons are made of</a></li>
 <li><a href="https://www.cbsnews.com/news/pfas-chemicals-in-sparkling-water-polar-topo-chico-study" target="_blank" rel="noopener">CBS News on Consumer Reports' 2020 PFAS tests</a>: sparkling and still waters</li>
 <li><a href="https://www.cdc.gov/drinking-water/about/drinking-water-standards-and-regulations-an-overview.html" target="_blank" rel="noopener">CDC: drinking water standards</a>: EPA for tap, FDA for bottled</li>
 <li><a href="https://www.gao.gov/products/gao-09-610" target="_blank" rel="noopener">GAO-09-610, Bottled Water</a>: FDA protections compared with EPA's</li>
 <li><a href="https://www.mass.gov/doc/2023-pfas-bottled-water-surveillance-pilot-program/download" target="_blank" rel="noopener">Massachusetts 2023 bottled water PFAS pilot</a>: JUST Water, Boxed Water and others</li>
 <li><a href="https://www.greenpeace.org/italy/storia/29048/pfas-acqua-in-bottiglia/" target="_blank" rel="noopener">Greenpeace Italy, October 2025</a>: TFA in Italian bottled waters</li>
 <li>Brand water reports: <a href="https://cdn.shopify.com/s/files/1/0282/3870/8845/files/Mountain_Valley-Water_Quality_Report-2025-EN.pdf" target="_blank" rel="noopener">Mountain Valley 2025</a>, <a href="https://cdn.shopify.com/s/files/1/1628/8781/files/JUST_Water_Quality_Analysis_Report_2021_RL_101221.pdf" target="_blank" rel="noopener">JUST 2021</a>, <a href="https://inruqrymqosbfeygykdx.supabase.co/storage/v1/object/public/website/items/124/Water%20Quality%20Report%202022.pdf" target="_blank" rel="noopener">Proud Source 2022</a></li>
</ul>
""",
 'Photo: Brendan Church on <a href="https://unsplash.com/photos/person-holding-bottle-pouring-water-on-drinking-glass-4bFKX8G419Q" target="_blank" rel="noopener">Unsplash</a>.')


IMG_TYPES = "https://images.unsplash.com/photo-1782713301199-d7cf499e67b3?auto=format&fit=crop&q=72"

guide("water-types/",
 "Know your water types: tap, spring, mineral, purified, distilled, RO, alkaline | My Water Match",
 "What tap, spring, mineral, sparkling, purified, distilled, reverse osmosis and alkaline water each are, who checks them, and what you give up with each one.",
 IMG_TYPES, "center 40%",
 "Know your water types",
 "Tap, spring, mineral, purified, distilled, reverse osmosis and alkaline water. What each one is, who checks it, and what you give up, in plain words.",
 """
<p>In the US, the EPA oversees the water from your tap and the FDA oversees bottled water. The FDA defines what most bottled water names mean. A word that isn't in those rules, like "alkaline," is a description the seller chose, not a defined type.</p>

<h2>At a glance</h2>
<table>
<tr><th>Type</th><th>What it is</th><th>Who sets the rules</th></tr>
<tr><td><b>Tap</b></td><td>Water from your public water system</td><td>EPA; your utility reports yearly</td></tr>
<tr><td><b>Spring</b></td><td>Underground water that flows to the surface on its own</td><td>FDA; the label must name the source</td></tr>
<tr><td><b>Artesian or well</b></td><td>Water from a well that taps an underground aquifer</td><td>FDA</td></tr>
<tr><td><b>Mineral</b></td><td>Underground water with at least 250 ppm of natural minerals, none added</td><td>FDA</td></tr>
<tr><td><b>Sparkling</b></td><td>Water with the same fizz it had at its source</td><td>FDA</td></tr>
<tr><td><b>Purified</b> (includes distilled and reverse osmosis)</td><td>Treated until it meets a set purity standard, by distilling, reverse osmosis or another method</td><td>FDA</td></tr>
<tr><td><b>Alkaline</b></td><td>Water with a pH above 7, often raised with added minerals</td><td>No FDA definition</td></tr>
</table>

<h2>Tap water</h2>
<p>Your public water system has to meet EPA limits on more than 90 contaminants, and it has to send you a water quality report at least once a year. If it breaks a limit, it has to tell you. These rules cover public systems, not private wells.</p>
<p>Meeting the limits isn't the same as having nothing in the water. <a href="/#water">Check what your water system reports</a>.</p>

<h2>Filtered tap water</h2>
<p>A pitcher, faucet or under-sink filter cleans the tap water you already have. The EPA says three kinds of home filter can reduce PFAS: activated carbon, reverse osmosis and ion exchange. Look for NSF/ANSI 53 or 58 on the box for PFAS, and change the filter on the maker's schedule. The EPA warns that an old filter stops doing its job.</p>
<p><a href="/#match">See filters certified for what's in your water</a>. If one won't go on your faucet, here's <a href="/faucet-filter-wont-fit/">how to fix the fit</a>.</p>

<h2>Spring and artesian water</h2>
<p>Spring water comes from an underground source that flows to the surface naturally, and the label must say where the spring is. Artesian water comes from a well that taps a confined aquifer, where the water rises above the top of the aquifer on its own. Well water is water drawn through a hole drilled into an aquifer.</p>
<p>The tradeoff: a natural source doesn't mean nothing else got in. In Massachusetts' 2023 tests, low levels of PFAS turned up in some bottled spring waters, so check the brand's newest water report. Our <a href="/bottled-water-ranked/">bottled water ranking</a> covers which containers shed the least.</p>

<h2>Mineral water</h2>
<p>Mineral water must have at least 250 parts per million of dissolved minerals, come from a protected underground source, and keep a steady mix of minerals at the source. Nothing may be added. Below 500 ppm the label must say "low mineral content," and above 1,500 ppm it must say "high mineral content."</p>
<p>The tradeoff: the minerals change the taste, and each brand's mix is different. Read the label if you're watching something like sodium.</p>

<h2>Sparkling water</h2>
<p>Sparkling bottled water has the same amount of carbon dioxide it had at its source. The maker may take the gas out while treating the water and put it back, but only up to that level.</p>
<p>The tradeoff: in Consumer Reports' 2020 tests, sparkling waters were more likely than still waters to have higher PFAS levels. Some still waters had measurable levels too.</p>

<h2>Purified water</h2>
<p>Purified water is made by distilling, deionizing, reverse osmosis or another method until it meets the US Pharmacopeia's standard for purified water. It can also be labeled "demineralized," "deionized," "distilled" or "reverse osmosis" water, depending on how it was made.</p>
<p>It can start as any water, including city tap water. A bottle from a city supply has to say "from a municipal source," unless the water was treated enough to be called purified. So a bottle of purified water may be treated tap water, and the label doesn't have to tell you.</p>

<h3>Distilled water</h3>
<p>A distiller boils water and collects the steam as it cools. The University of Nebraska says this removes nearly all impurities, including minerals, nitrate and lead, and kills most bacteria and viruses. Some chemicals that turn to vapor easily, like benzene, can carry over with the steam unless the unit has a vent or a carbon filter. People often call the taste flat. At home it's slow, about 3 to 10 gallons a day, and one of the more expensive ways to treat water because of the electricity.</p>

<h3>Reverse osmosis water</h3>
<p>Reverse osmosis pushes water through a very thin membrane that holds back many contaminants. It also takes out minerals like calcium, magnesium and sodium. The EPA lists it as one of the filter types that can reduce PFAS. The University of Nebraska notes that some pesticides, solvents and volatile chemicals aren't removed by reverse osmosis alone.</p>
<p>The tradeoff is water. The EPA says a typical home system sends five gallons or more down the drain for each gallon you drink. Systems with the EPA's WaterSense label waste 2.3 gallons or less.</p>

<h2>Alkaline water</h2>
<p>Alkaline water has a pH above 7, the neutral point. Bottled alkaline water often has minerals like calcium and magnesium added to raise it. "Alkaline" isn't one of the FDA's defined bottled water names.</p>
<p>Mayo Clinic says that for most people, alkaline water isn't better than plain water. Claims that it prevents disease need more research. Mayo also notes safety concerns, mainly when the pH is above 9.8, including high blood potassium, which is most dangerous for people with kidney disease.</p>

<h2>So which should you drink?</h2>
<p>This part is our view, not a health recommendation. For most homes, the simplest choice is your tap water, checked against your water system's report and run through a filter certified for what's in it. It costs the least and skips the plastic. If you buy bottled, the source on the label and the container matter more than words like "alkaline." <a href="/bottled-water-ranked/">See our bottled water ranking</a>.</p>

<h2>Sources</h2>
<ul class="srcs">
 <li><a href="https://www.law.cornell.edu/cfr/text/21/165.110" target="_blank" rel="noopener">FDA bottled water rules, 21 CFR 165.110</a>: spring, artesian, well, mineral, sparkling and purified water, and municipal source labels</li>
 <li><a href="https://www.cdc.gov/drinking-water/about/drinking-water-standards-and-regulations-an-overview.html" target="_blank" rel="noopener">CDC: drinking water standards</a>: EPA for tap, FDA for bottled, more than 90 contaminants, yearly reports</li>
 <li><a href="https://www.epa.gov/system/files/documents/2024-04/water-filter-fact-sheet.pdf" target="_blank" rel="noopener">EPA water filter fact sheet (PDF)</a>: filter types that can reduce PFAS, NSF/ANSI 53 and 58, changing filters</li>
 <li><a href="https://extensionpubs.unl.edu/publication/g1493/html/view" target="_blank" rel="noopener">University of Nebraska, Drinking Water Treatment: Distillation</a></li>
 <li><a href="https://extensionpubs.unl.edu/publication/g1490/na/html/view" target="_blank" rel="noopener">University of Nebraska, Drinking Water Treatment: Reverse Osmosis</a></li>
 <li><a href="https://www.epa.gov/watersense/point-use-reverse-osmosis-systems" target="_blank" rel="noopener">EPA WaterSense: reverse osmosis systems</a>: water sent down the drain</li>
 <li><a href="https://www.mayoclinic.org/healthy-lifestyle/nutrition-and-healthy-eating/expert-answers/alkaline-water/faq-20058029" target="_blank" rel="noopener">Mayo Clinic: Alkaline water, better than plain water?</a></li>
 <li><a href="https://www.cbsnews.com/news/pfas-chemicals-in-sparkling-water-polar-topo-chico-study" target="_blank" rel="noopener">CBS News on Consumer Reports' 2020 PFAS tests</a>: sparkling and still waters</li>
 <li><a href="https://www.mass.gov/doc/2023-pfas-bottled-water-surveillance-pilot-program/download" target="_blank" rel="noopener">Massachusetts 2023 bottled water PFAS pilot</a>: PFAS in bottled spring waters</li>
</ul>
""",
 'Photo: Mustafa ak&#305;n on <a href="https://unsplash.com/photos/a-hand-catches-fresh-water-flowing-from-a-stone-fountain-At6KKhzvSg4" target="_blank" rel="noopener">Unsplash</a>.', date="2026-12-30")

exec(open(pathlib.Path(__file__).parent/'pages_more.py').read())

(OUT/"assets").mkdir(parents=True,exist_ok=True)
(OUT/"assets/site.css").write_text(CSS)
(OUT/"favicon.svg").write_text(LOGO.replace('width="28" height="28" ','xmlns="http://www.w3.org/2000/svg" ').replace(' aria-hidden="true"',''))
(OUT/"robots.txt").write_text("User-agent: *\nAllow: /\nSitemap: https://mywatermatch.com/sitemap.xml\n")
urls=["","water-types/","microplastics/","filter-reminder/","faucet-filter-wont-fit/","bottled-water-ranked/","how-we-check/","about/","disclosure/","privacy/"]
(OUT/"sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+"".join(f'  <url><loc>{SITE}/{u}</loc><lastmod>2026-12-31</lastmod></url>\n' for u in urls)+'</urlset>\n')
print("built")

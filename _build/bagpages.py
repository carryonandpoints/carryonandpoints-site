# Bag database: search data + one page per bag. Run from build.py via exec(), so it shares its names.
import re, unicodedata
STRICT = {"Ryanair","Wizz Air","Frontier","easyJet"}
DB = json.loads((pathlib.Path("/home/claude/cop-build")/"bagdb.json").read_text())
EXTRA = [  # bags already on the site, merged into the database
 dict(n="CabinZero Classic Backpack 28L",b="CabinZero",t="pack",u=1,d=[39,29.5,20],a="B0F3DC34G6",src="https://www.cabinzero.com/"),
 dict(n="Solgaard Carry-On Closet Lite",b="Solgaard",t="hard",d=[52.8,34,22.9],a="B0DZCL7C4N",src="https://www.amazon.com/dp/B0DZCL7C4N"),
 dict(n="Solgaard Carry-On Closet (22.4 in)",b="Solgaard",t="hard",d=[57,37,24],a="B0HB5SFJD6",src="https://www.amazon.com/dp/B0HB5SFJD6"),
 dict(n="Travelpro Maxlite 5 Compact Carry-On Spinner",b="Travelpro",t="soft",d=[55.9,35.6,22.9],a="B0BNQVZGZC",x="Expands 2 in; only fits limits unexpanded.",src="https://travelpro.com/products/maxlite%C2%AE-5-compact-carry-on-expandable-spinner"),
 dict(n="Samsonite Omni 2 Carry-On Spinner",b="Samsonite",t="hard",d=[55.9,35.6,22.9],a="B08BX8TDB3",src="https://www.amazon.com/dp/B08BX8TDB3"),
 dict(n="Samsonite Freeform Carry-On Spinner",b="Samsonite",t="hard",d=[58.4,38.1,24.8],a="B07BKLHKD9",x="Expands 1 in.",src="https://shop.samsonite.com/luggage-carry-on-luggage/freeform-carry-on-spinner/78255XXXX.html"),
 dict(n="Briggs & Riley Baseline Essential 22 Carry-On Spinner",b="Briggs & Riley",t="soft",d=[55.9,35.6,22.9],a="B0HFXLD2B1",x="Expandable; only fits limits unexpanded.",src="https://www.amazon.com/dp/B0HFXLD2B1"),
]
_names = {b["n"] for b in DB}
DB = DB + [e for e in EXTRA if e["n"] not in _names]

def slugify(t):
    t = unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", t.lower().replace("&", "and")).strip("-")

for b in DB:
    b["s"] = slugify(b["n"])
DB.sort(key=lambda b: (b["b"].lower(), b["n"].lower()))

AMZ_BRANDS = {"Samsonite","Travelpro","American Tourister","Delsey","Amazon Basics","Osprey","CabinZero","Cabin Max","Thule","Briggs & Riley","Tumi","Cotopaxi","Peak Design","Calpak","Solgaard"}

def shop(b):
    if b.get("a"):
        return buy(b["a"])
    if b["b"] in AMZ_BRANDS:
        q = b["n"].replace("&", "and").replace(" ", "+")
        return f'<a class="buy" href="https://www.amazon.com/s?k={q}&amp;tag={TAG}" rel="sponsored nofollow noopener" target="_blank">Search for it on Amazon</a>'
    return f'<a class="buy" href="{b["src"]}" rel="nofollow noopener" target="_blank">See it on {b["b"]}\'s site</a>'

def tier(d, lim, name):
    bb = sorted(d, reverse=True); l = sorted(lim, reverse=True)
    w = max(bb[i] - l[i] for i in range(3))
    if w <= 0.05: return "ok", 0
    if w <= 2.5 and name not in STRICT: return "line", round(w, 1)
    return "no", round(w, 1)

def tiers_html(d, m):
    rows = {"ok": [], "line": [], "no": []}
    for a in AIRLINES:
        lim = a[m]
        if not lim: continue
        t, w = tier(d, lim, a["n"])
        link = f'<a href="/airlines/{a["s"]}">{a["n"]}</a>'
        rows[t].append(link if t == "ok" else f'{link} (+{w:g} cm)')
    h = '<ul class="tiers">'
    if rows["ok"]: h += f'<li><b class="t-ok">Fits</b> {", ".join(rows["ok"])}</li>'
    if rows["line"]: h += f'<li><b class="t-line">On the line</b> {", ".join(rows["line"])}</li>'
    if rows["no"]: h += f'<li><b class="t-no">Too big</b> {", ".join(rows["no"])}</li>'
    return h + '</ul>'

TIER_CSS = FIG_CSS + '<style>.tierkey,.tiers{list-style:none;padding:0;margin:12px 0;display:grid;gap:8px}.tierkey b,.tiers b{display:inline-block;min-width:118px;font-weight:800}.t-ok{color:var(--ok)}.t-line{color:#9a6a00}.t-no{color:var(--no)}@media(prefers-color-scheme:dark){.t-line{color:#ffcc00}}</style>'
KEY = ('<ul class="tierkey"><li><b class="t-ok">Fits</b> Inside the airline\'s published limit.</li>'
       '<li><b class="t-line">On the line</b> Up to 2.5 cm over, at an airline that rarely measures carry-ons.</li>'
       '<li><b class="t-no">Too big</b> Further over, or any amount over at a budget airline that sizes bags at the gate (Ryanair, Wizz Air, easyJet, Frontier).</li></ul>')

for b in DB:
    d = b["d"]; inch_ = inch(d); nn = b["n"].replace(" The ", " ")
    body = (f'<p>The {b["n"]} measures <b>{cm(d)} cm</b> ({inch_} in) on the outside, by {b["b"]}\'s own published size'
            f'{"" if b.get("t") == "pack" else ", wheels and handles included"}. Here is how that compares with the cabin bag limits of the 15 airlines we track.</p>')
    body += fig_bag(d, under=bool(b.get("u")))
    if b.get("x"): body += f'<p class="note"><span>{b["x"]}</span></p>'
    body += KEY + '<h2>As an overhead carry-on</h2>' + tiers_html(d, "ci")
    if b.get("u"):
        body += '<h2>As a free under-seat bag</h2>' + tiers_html(d, "pi")
        body += '<p>Delta and Alaska set no fixed under-seat size; the bag only has to fit under the seat in front of you.</p>'
    if b.get("t") == "pack":
        body += '<p>Backpacks and soft bags can bulge when packed full. Packed to its listed size, it measures like the numbers above.</p>'
    body += f'<p>{shop(b)}</p>'
    body += '<p>Flying more than one airline? Put this size into the <a href="/#checker">bag checker</a> with every airline on your trip, or <a href="/bags/">look up another bag</a>.</p>'
    body += (f'<p class="src">Size from <a href="{b["src"]}" rel="nofollow noopener">{b["b"]}\'s listing</a>, checked December 2026. '
             'Makers change bags without notice, so check the size on the listing before you buy. Airline limits last checked December 2026. '
             'Some links may earn us a commission at no cost to you. <a href="/disclosure/">How we earn</a>.</p>')
    title = f'Does the {nn} fit as a carry-on? Airline by airline'
    desc = f'The {b["n"]} is {cm(d)} cm ({inch_} in). See which of 15 airlines it fits, where it is on the line, and where it is too big. Checked December 2026.'
    page(f'bag/{b["s"]}', title, desc, f'Does the {nn} fit?', f'{cm(d)} cm ({inch_} in), checked against 15 airlines.', "Last checked December 2026", body, extra_head=TIER_CSS)

for b in DB:
    dd = SITE / "bag" / b["s"]
    (dd / "index.html").replace(SITE / "bag" / (b["s"] + ".html")); shutil.rmtree(dd)

(SITE / "data" / "bags.js").write_text("/* Bag database for search. Generated by build.py. */\nwindow.BAGDB=" +
    json.dumps([{"n": b["n"], "s": b["s"], "d": b["d"]} for b in DB], ensure_ascii=False) + ";\n")

ALL_BAGS = f'<h2 id="all">Every bag we have checked</h2><p>{len(DB)} bags, each sized from its maker\'s own listing. Pick one to see every airline it fits.</p>'
for br in sorted({b["b"] for b in DB}, key=str.lower):
    ALL_BAGS += f'<h3>{br}</h3><ul class="alist">' + "".join(f'<li><a href="/bag/{b["s"]}">{b["n"]}</a> <span class="mut">{cm(b["d"])} cm</span></li>' for b in DB if b["b"] == br) + '</ul>'

SEARCH = ('<div class="bsearch"><label for="bq">Look up your bag</label>'
          '<input id="bq" type="search" placeholder="Try Away, Monos, Farpoint, Travelpro..." autocomplete="off">'
          '<ul id="bres" class="bres"></ul>'
          '<p class="small">Not listed? Put your bag\'s measurements into the <a href="/#checker">bag checker</a>, or <a href="#all">browse every bag we have checked</a>.</p></div>')

BAGS_V = "20261215"  # bump when data/bags.js changes
SEARCH_JS = ('<script src="/data/bags.js?v=' + BAGS_V + '"></script><script>{'
  'const D=window.BAGDB||[],q=document.getElementById("bq"),r=document.getElementById("bres");'
  'const esc=t=>String(t).replace(/[&<>"\']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",\'"\':"&quot;","\'":"&#39;"}[c]));'
  'const norm=t=>t.toLowerCase().normalize("NFD").replace(/[\\u0300-\\u036f]/g,"").replace(/&/g,"and");'
  'q.addEventListener("input",()=>{const w=norm(q.value).split(/\\s+/).filter(Boolean);if(!w.length){r.innerHTML="";return}'
  'const hit=D.filter(b=>{const n=norm(b.n);return w.every(x=>n.includes(x))}).slice(0,12);'
  'r.innerHTML=hit.length?hit.map(b=>`<li><a href="/bag/${b.s}"><b>${esc(b.n)}</b> <span>${b.d.join(" × ")} cm</span></a></li>`).join(""):'
  '\'<li class="none">No match yet. Use the bag checker with your own measurements.</li>\'})'
  '}</script>')

SEARCH_CSS = ('<style>.bsearch{background:var(--panel);border-radius:4px;padding:18px;margin:0 0 28px}'
  '.bsearch label{display:block;font-weight:700;margin-bottom:8px}'
  '.bsearch input{width:100%;font:16px "Albert Sans",sans-serif;padding:12px;border:1px solid var(--line);border-radius:8px;background:var(--bg);color:var(--ink);min-height:48px}'
  '.bres{list-style:none;padding:0;margin:8px 0 0}.bres li a{display:flex;justify-content:space-between;gap:12px;padding:10px 4px;border-bottom:1px solid var(--line);text-decoration:none}'
  '.bres li a:hover b{text-decoration:underline}.bres span{color:var(--mut);white-space:nowrap}.bres .none{padding:10px 4px;color:var(--mut)}</style>')

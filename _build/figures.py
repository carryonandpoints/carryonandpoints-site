# To-scale SVG figures. Run from build.py via exec() before the bag and airline pages are built.
US_CI = ("US airlines' overhead limit", [56, 36, 23], "var(--ok)")
FR_CI = ("Ryanair Priority overhead limit", [55, 40, 20], "var(--no)")
FR_PI = ("Ryanair free under-seat limit", [40, 30, 20], "var(--no)")
US_PI = ("United under-seat limit", [43, 25, 22], "var(--ok)")

def _s(d):
    return sorted(d, reverse=True)

def fig_bag(d, under=False):
    """Front and side view of a bag against two airline frames, all to one scale."""
    refs = [FR_PI, US_PI] if under else [US_CI, FR_CI]
    b = _s(d)
    k = 3.4 if not under else 5.0           # px per cm
    top = max([b[0]] + [_s(r[1])[0] for r in refs])
    H = top * k
    fw = max([b[1]] + [_s(r[1])[1] for r in refs]) * k
    sw = max([b[2]] + [_s(r[1])[2] for r in refs]) * k
    pad, gap, base = 30, 70, H + 34
    W = pad + fw + gap + sw + pad + 20
    o = []
    def panel(x0, wi, label, which):
        cx = x0 + wi / 2
        bw, bh = b[which] * k, b[0] * k
        o.append(f'<rect x="{cx-bw/2:.1f}" y="{base-bh:.1f}" width="{bw:.1f}" height="{bh:.1f}" rx="7" fill="#ffcc00" fill-opacity=".55" stroke="#121417" stroke-width="1.5"/>')
        o.append(f'<rect x="{cx-14:.1f}" y="{base-bh-9:.1f}" width="28" height="10" rx="3" fill="none" stroke="#121417" stroke-width="2"/>')
        for name, rd, col in refs:
            r = _s(rd); rw, rh = r[which] * k, r[0] * k
            o.append(f'<rect x="{cx-rw/2:.1f}" y="{base-rh:.1f}" width="{rw:.1f}" height="{rh:.1f}" fill="none" stroke="{col}" stroke-width="2.5" stroke-dasharray="7 4"/>')
        o.append(f'<text x="{cx:.1f}" y="{base+20:.1f}" text-anchor="middle" font-size="13" fill="currentColor">{label} {b[which]:g} × {b[0]:g} cm</text>')
    panel(pad, fw, "Front", 1)
    panel(pad + fw + gap, sw, "Side", 2)
    o.insert(0, f'<line x1="4" y1="{base:.1f}" x2="{W-4:.1f}" y2="{base:.1f}" stroke="var(--line)" stroke-width="2"/>')
    legend = ('<div class="figkey"><span><i style="background:#ffcc00;border:1px solid #121417"></i>This bag</span>'
              + "".join(f'<span><i style="border-top:2px dashed {c}"></i>{n} ({" × ".join(f"{x:g}" for x in rd)} cm)</span>' for n, rd, c in refs) + '</div>')
    alt = f'To-scale drawing of a {b[0]:g} by {b[1]:g} by {b[2]:g} cm bag against the ' + " and ".join(r[0] for r in refs)
    return (f'<figure class="fig"><svg viewBox="0 -16 {W:.0f} {base+46:.0f}" role="img" aria-label="{alt}" style="max-width:{W*1.15:.0f}px">'
            + "".join(o) + f'</svg>{legend}<figcaption>Drawn to scale. Dashed lines are airline frames; anything outside a line is over that limit.</figcaption></figure>')

def fig_airline(ci, pi, name):
    """Front views of an airline's overhead and under-seat frames, to one scale."""
    k = 3.6
    items = [("Overhead carry-on", ci, "#ffcc00")] + ([("Under-seat bag", pi, "#ffcc00")] if pi else [])
    top = max(_s(x[1])[0] for x in items) * k
    base, pad, gap = top + 16, 16, 40
    o, x = [], pad
    for label, d, fill in items:
        s = _s(d); w, h = s[1] * k, s[0] * k
        o.append(f'<rect x="{x:.1f}" y="{base-h:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" fill-opacity="{0.9 if label.startswith("Over") else 0.55}" stroke="#121417" stroke-width="1.5" rx="4"/>')
        o.append(f'<text x="{x+w/2:.1f}" y="{base-h/2:.1f}" text-anchor="middle" font-size="14" font-weight="700" fill="#121417">{s[0]:g} × {s[1]:g}</text>')
        o.append(f'<text x="{x+w/2:.1f}" y="{base-h/2+18:.1f}" text-anchor="middle" font-size="12" fill="#121417">{s[2]:g} cm deep</text>')
        o.append(f'<text x="{x+w/2:.1f}" y="{base+20:.1f}" text-anchor="middle" font-size="13" fill="currentColor">{label}</text>')
        x += w + gap
    W = x - gap + pad
    o.insert(0, f'<line x1="4" y1="{base:.1f}" x2="{W-4:.1f}" y2="{base:.1f}" stroke="var(--line)" stroke-width="2"/>')
    note = "" if pi else '<figcaption>No fixed under-seat size: the bag only has to fit under the seat in front of you.</figcaption>'
    return (f'<figure class="fig"><svg viewBox="0 0 {W:.0f} {base+30:.0f}" role="img" aria-label="{name} bag size limits drawn to scale" style="max-width:{W*1.2:.0f}px">'
            + "".join(o) + f'</svg>{note}<figcaption>{name}{"\'" if name.endswith("s") else "\'s"} limits, drawn to scale.</figcaption></figure>')

FIG_CSS = ('<style>.fig{margin:22px 0;padding:16px;background:var(--panel);border-radius:4px}.fig svg{display:block;width:100%;height:auto;color:var(--ink);font-family:"Albert Sans",sans-serif}'
           '.fig figcaption{font-size:14px;color:var(--mut);margin-top:8px}.figkey{display:flex;flex-wrap:wrap;gap:6px 18px;font-size:14px;margin-top:10px}'
           '.figkey span{display:flex;align-items:center;gap:6px}.figkey i{display:inline-block;width:22px;height:12px;border-radius:2px}</style>')

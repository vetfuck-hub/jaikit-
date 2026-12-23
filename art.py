"""SVG illustration generator for After Vespers — medieval outfit paper-dolls."""
import math

OUT = "#3a2a1c"
SKIN = "#edcdab"
SKIN_D = "#dcb28d"
HAIR = "#5a3a22"
GOLD = "#c49a3f"
STEEL = "#b7bcc2"
STEEL_D = "#8f959c"
LEATHER = "#6d4a2c"
LEATHER_D = "#4f3420"
WOOD = "#8a5f36"
FUR = "#efe4cf"
PAPER = "#fbf5e6"

PAL = {
    "Crimson": "#8d1f26", "Burgundy": "#5e1422", "Red": "#b33a2e", "Rose": "#c98588",
    "Pink": "#dba7a0", "Gold": "#c39a3f", "Yellow": "#d8b65a", "Ochre": "#b07a2a",
    "Orange": "#c96a32", "Rust": "#a3512c", "Brown": "#6f4528", "Forest": "#33523a",
    "Green": "#4d6b45", "Moss": "#77804a", "Azure": "#46688a", "Blue": "#5a7fa3",
    "Indigo": "#3c3d6b", "Purple": "#6a4a7c", "Silver": "#a9adb3", "Gray": "#8a8479",
    "Sable": "#2a221d", "Black": "#1c1815", "Ivory": "#efe2c4", "Cream": "#e8d5ac",
    "White": "#f7f0e1",
}


def hex2rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def rgb2hex(c):
    return "#%02x%02x%02x" % tuple(max(0, min(255, int(round(v)))) for v in c)


def mix(h1, h2, t):
    a, b = hex2rgb(h1), hex2rgb(h2)
    return rgb2hex([a[i] + (b[i] - a[i]) * t for i in range(3)])


def lighten(h, t=0.25):
    return mix(h, "#ffffff", t)


def darken(h, t=0.25):
    return mix(h, "#000000", t)


def lum(h):
    r, g, b = hex2rgb(h)
    return (0.299 * r + 0.587 * g + 0.114 * b) / 255


def ink_for(fill):
    """Outline colour that works on light and dark cloth."""
    return "#2c2016" if lum(fill) > 0.45 else "#1c140e"


def is_light(h):
    return lum(h) > 0.62


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


# ---------------------------------------------------------------- patterns
def pattern_def(kind, base, alt):
    if not kind:
        return ""
    if kind == "stripe":
        return (f'<pattern id="pat" width="20" height="20" patternUnits="userSpaceOnUse">'
                f'<rect width="20" height="20" fill="{base}"/>'
                f'<rect width="6" height="20" fill="{alt}"/></pattern>')
    if kind == "stripeh":
        return (f'<pattern id="pat" width="20" height="20" patternUnits="userSpaceOnUse">'
                f'<rect width="20" height="20" fill="{base}"/>'
                f'<rect width="20" height="6" fill="{alt}"/></pattern>')
    if kind == "check":
        return (f'<pattern id="pat" width="44" height="44" patternUnits="userSpaceOnUse">'
                f'<rect width="44" height="44" fill="{base}"/>'
                f'<rect x="22" width="22" height="22" fill="{alt}"/>'
                f'<rect y="22" width="22" height="22" fill="{alt}"/></pattern>')
    if kind == "lozenge":
        return (f'<pattern id="pat" width="26" height="26" patternUnits="userSpaceOnUse">'
                f'<rect width="26" height="26" fill="{base}"/>'
                f'<path d="M13 2 L24 13 L13 24 L2 13 Z" fill="none" stroke="{alt}" stroke-width="2"/></pattern>')
    if kind == "fleur":
        return (f'<pattern id="pat" width="28" height="28" patternUnits="userSpaceOnUse">'
                f'<rect width="28" height="28" fill="{base}"/>'
                f'<path d="M14 4 C13 8 10 9 7 10 C10 13 13 12 14 9 C15 12 18 13 21 10 C18 9 15 8 14 4 Z" fill="{alt}"/>'
                f'<rect x="10" y="15" width="8" height="3" rx="1" fill="{alt}"/>'
                f'<path d="M14 15 C11 19 8 20 8 23 C11 23 13 21 14 18 C15 21 17 23 20 23 C20 20 17 19 14 15 Z" fill="{alt}"/></pattern>')
    if kind == "floral":
        return (f'<pattern id="pat" width="26" height="26" patternUnits="userSpaceOnUse">'
                f'<rect width="26" height="26" fill="{base}"/>'
                f'<g fill="{alt}"><circle cx="13" cy="8" r="3.2"/><circle cx="8" cy="13" r="3.2"/>'
                f'<circle cx="18" cy="13" r="3.2"/><circle cx="13" cy="18" r="3.2"/>'
                f'<circle cx="13" cy="13" r="2.4" fill="{lighten(base, .35)}"/></g></pattern>')
    if kind == "dot":
        return (f'<pattern id="pat" width="18" height="18" patternUnits="userSpaceOnUse">'
                f'<rect width="18" height="18" fill="{base}"/>'
                f'<circle cx="9" cy="9" r="3" fill="{alt}"/></pattern>')
    if kind == "star":
        return (f'<pattern id="pat" width="26" height="26" patternUnits="userSpaceOnUse">'
                f'<rect width="26" height="26" fill="{base}"/>'
                f'<path d="M13 5 Q14 12 21 13 Q14 14 13 21 Q12 14 5 13 Q12 12 13 5 Z" fill="{alt}"/></pattern>')
    if kind == "ermine":
        return (f'<pattern id="pat" width="24" height="24" patternUnits="userSpaceOnUse">'
                f'<rect width="24" height="24" fill="{base}"/>'
                f'<path d="M6 4 q2.2 3.4 0 6.6 q-2.2 -3.2 0 -6.6 M4 8.6 h4.6 M17 14 q2.2 3.4 0 6.6 q-2.2 -3.2 0 -6.6 M15 18.6 h4.6" fill="{alt}"/></pattern>')
    if kind == "herald":
        # transparent base so the garment colour shows through the alternate quarters
        return (f'<pattern id="pat" width="200" height="200" patternUnits="userSpaceOnUse">'
                f'<rect x="100" width="100" height="100" fill="{alt}"/>'
                f'<rect y="100" width="100" height="100" fill="{alt}"/></pattern>')
    if kind == "uzor":
        return (f'<pattern id="pat" width="28" height="28" patternUnits="userSpaceOnUse">'
                f'<rect width="28" height="28" fill="{base}"/>'
                f'<path d="M14 3 L25 14 L14 25 L3 14 Z" fill="none" stroke="{alt}" stroke-width="2"/>'
                f'<path d="M14 9 L19 14 L14 19 L9 14 Z" fill="{alt}"/>'
                f'<circle cx="14" cy="14" r="1.6" fill="{base}"/>'
                f'<circle cx="0" cy="0" r="2.2" fill="{alt}"/><circle cx="28" cy="0" r="2.2" fill="{alt}"/>'
                f'<circle cx="0" cy="28" r="2.2" fill="{alt}"/><circle cx="28" cy="28" r="2.2" fill="{alt}"/>'
                f'</pattern>')
    return ""


# ---------------------------------------------------------------- helpers
def star(x, y, s, color, op=0.8):
    return (f'<path d="M{x} {y - s} Q{x + .12 * s} {y - .12 * s} {x + s} {y} '
            f'Q{x + .12 * s} {y + .12 * s} {x} {y + s} Q{x - .12 * s} {y + .12 * s} {x - s} {y} '
            f'Q{x - .12 * s} {y - .12 * s} {x} {y - s} Z" fill="{color}" opacity="{op}"/>')


def mir(s):
    return f'<g transform="translate(400 0) scale(-1 1)">{s}</g>'


def fillsw(color, pat, sw=2.6):
    return f'fill="{color}" stroke="{OUT}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"'


# ---------------------------------------------------------------- background
def background(a):
    tint2 = mix(a, PAPER, 0.86)
    tint1 = mix(a, PAPER, 0.76)
    edge = mix(a, PAPER, 0.60)
    return (
        f'<rect width="400" height="500" fill="{PAPER}"/>'
        f'<path d="M62 466 V214 A138 138 0 0 1 338 214 V466 Z" fill="{tint2}"/>'
        f'<circle cx="200" cy="190" r="98" fill="{tint1}"/>'
        f'<path d="M62 466 V214 A138 138 0 0 1 338 214 V466 Z" fill="none" stroke="{edge}" stroke-width="3"/>'
        f'<ellipse cx="200" cy="458" rx="128" ry="12" fill="{mix(a, PAPER, 0.70)}"/>'
        + star(88, 132, 9, a, .55) + star(322, 150, 10, a, .5) + star(74, 306, 7, a, .5)
        + star(332, 296, 8, a, .5) + star(110, 62, 6, a, .45) + star(300, 66, 7, a, .45)
    )


# ---------------------------------------------------------------- garment pieces
def skirt_path(kind):
    if kind == "wide":
        return ("M170 220 L230 220 C252 300 300 372 324 442 Q260 460 200 448 "
                "Q140 460 76 442 C100 372 148 300 170 220 Z")
    if kind == "narrow":
        return ("M175 220 L225 220 C232 300 244 380 252 444 Q228 454 200 448 "
                "Q172 454 148 444 C156 380 168 300 175 220 Z")
    if kind == "tucked":
        # skirt gathered up at right hip, under-skirt peeking
        return ("M173 220 L227 220 C236 290 254 360 268 430 Q236 448 200 442 "
                "Q164 448 128 430 C142 360 162 290 173 220 Z")
    # default a-line
    return ("M173 220 L227 220 C236 300 262 382 282 444 Q240 456 200 448 "
            "Q160 456 118 444 C138 382 164 300 173 220 Z")


def skirt(spec, m, s, pat):
    kind = spec.get("skirt", "aline")
    d = skirt_path(kind)
    out = f'<path d="{d}" {fillsw(m, pat)}/>'
    if pat:
        out += f'<path d="{d}" fill="url(#pat)" stroke="none"/>'
    # folds
    out += (f'<path d="M196 240 C188 300 176 380 166 444 M214 240 C222 310 236 384 248 442 '
            f'M200 250 C200 320 200 390 200 446" fill="none" stroke="{OUT}" stroke-width="2" '
            f'opacity=".22" stroke-linecap="round"/>')
    out += (f'<path d="M186 250 C176 310 158 380 142 438" fill="none" stroke="#fff" '
            f'stroke-width="3" opacity=".18" stroke-linecap="round"/>')
    if kind in ("wide", "aline") and spec.get("train"):
        out += (f'<path d="M118 444 C80 452 44 460 20 468 Q72 480 150 464 Z" {fillsw(m, pat)}/>')
        if pat:
            out += f'<path d="M118 444 C80 452 44 460 20 468 Q72 480 150 464 Z" fill="url(#pat)"/>'
    if spec.get("underskirt"):
        out = (f'<path d="{skirt_path("wide")}" {fillsw(s, None)}/>' + out)
    return out


def hem_shoes(color=LEATHER_D):
    left = (f'<path d="M166 446 L190 446 Q188 458 156 461 Q162 452 166 446 Z" {fillsw(color, None)}/>')
    right = (f'<path d="M234 446 L210 446 Q212 458 244 461 Q238 452 234 446 Z" {fillsw(color, None)}/>')
    return left + right


def legs(hose, boots=True):
    out = ""
    for side in ("L", "R"):
        d = "M173 254 L199 254 L197 400 L195 446 L171 446 L169 400 Z"
        body = f'<path d="{d}" {fillsw(hose, None)}/>'
        if boots:
            body += (f'<path d="M169 366 L197 366 L195 446 L171 446 Z" {fillsw(LEATHER, None)}/>'
                     f'<path d="M168 440 L196 440 Q192 456 154 460 Q162 450 168 440 Z" {fillsw(LEATHER, None)}/>')
        out += body if side == "L" else mir(body)
    return out


def torso_path(kind="gown"):
    if kind == "robe":
        return ("M164 148 C178 139 222 139 236 148 C244 220 258 340 268 446 "
                "Q200 462 132 446 C142 340 156 220 164 148 Z")
    if kind == "doublet":
        return ("M166 148 C178 139 222 139 234 148 L232 214 C236 242 224 260 200 260 "
                "C176 260 164 242 168 214 Z")
    return "M166 148 C178 139 222 139 234 148 L227 224 L173 224 Z"


def torso(spec, m, pat):
    d = torso_path(spec.get("tpl", "gown"))
    out = f'<path d="{d}" {fillsw(m, pat)}/>'
    if pat:
        out += f'<path d="{d}" fill="url(#pat)" stroke="none"/>'
    return out


def neckline(spec, m, s):
    kind = spec.get("neck", "square")
    if kind == "high":
        return (f'<path d="M188 144 Q200 156 212 144 L214 150 Q200 162 186 150 Z" '
                f'fill="{s}" stroke="{OUT}" stroke-width="2"/>')
    if kind == "v":
        return (f'<path d="M182 143 L218 143 L200 176 Z" fill="{SKIN}" stroke="{OUT}" stroke-width="2"/>'
                f'<path d="M182 143 L218 143" stroke="{s}" stroke-width="5" fill="none"/>')
    if kind == "boat":
        return (f'<path d="M176 143 Q200 160 224 143 L222 152 Q200 168 178 152 Z" fill="{SKIN}" '
                f'stroke="{OUT}" stroke-width="2"/>')
    # square
    return (f'<path d="M180 142 L220 142 L217 166 L183 166 Z" fill="{SKIN}" stroke="{OUT}" stroke-width="2"/>'
            f'<path d="M180 142 L220 142" stroke="{s}" stroke-width="4" fill="none"/>')


def bodice_detail(spec, m, a):
    """Lacing, stomacher, buttons."""
    out = ""
    if spec.get("lacing"):
        out += (f'<path d="M194 176 L206 190 M206 176 L194 190 M194 196 L206 210 M206 196 L194 210 '
                f'M194 214 L206 222 M206 214 L194 222" stroke="{a}" stroke-width="2.4" fill="none" '
                f'stroke-linecap="round"/>')
    if spec.get("stomacher"):
        out += (f'<path d="M186 170 L214 170 L210 222 L190 222 Z" fill="{a}" stroke="{OUT}" '
                f'stroke-width="2"/>')
        out += (f'<path d="M200 174 L200 218 M190 186 L210 186 M190 204 L210 204" stroke="{OUT}" '
                f'stroke-width="1.6" opacity=".55"/>')
    if spec.get("buttons"):
        out += "".join(f'<circle cx="200" cy="{y}" r="2.6" fill="{a}" stroke="{OUT}" stroke-width="1.2"/>'
                       for y in range(176, 224, 12))
    return out


# ---------------------------------------------------------------- sleeves
def arm_shape(kind, m, s, pat):
    """Left arm + hand, drawn in garment colour."""
    hand = ""
    if kind == "bare":
        sleeve = (f'<path d="M166 148 C152 154 143 176 140 206 L136 262 C136 271 151 275 155 266 '
                  f'L158 210 C160 188 168 170 180 158 Z" fill="{SKIN}" stroke="{OUT}" stroke-width="2.6"/>')
        hand = f'<ellipse cx="146" cy="281" rx="9.5" ry="11" fill="{SKIN}" stroke="{OUT}" stroke-width="2.6"/>'
    elif kind == "hanging":
        sleeve = (f'<path d="M166 148 C150 154 140 176 136 206 L133 226 C116 246 110 290 118 326 '
                  f'C136 316 150 284 156 246 L158 210 C160 188 168 170 180 158 Z" {fillsw(m, pat)}/>')
        if pat:
            sleeve += (f'<path d="M166 148 C150 154 140 176 136 206 L133 226 C116 246 110 290 118 326 '
                       f'C136 316 150 284 156 246 L158 210 C160 188 168 170 180 158 Z" fill="url(#pat)"/>')
        sleeve += f'<path d="M134 232 C128 262 124 292 124 314" stroke="{OUT}" stroke-width="2" opacity=".35" fill="none"/>'
        hand = f'<ellipse cx="143" cy="252" rx="9" ry="11" fill="{SKIN}" stroke="{OUT}" stroke-width="2.6"/>'
    elif kind == "puffed":
        sleeve = (f'<ellipse cx="152" cy="176" rx="27" ry="32" {fillsw(m, pat)}/>'
                  f'<path d="M150 198 C142 216 138 242 137 266 C138 275 154 275 156 266 '
                  f'C158 242 162 220 170 200 Z" {fillsw(s, None)}/>')
        if pat:
            sleeve = (f'<ellipse cx="152" cy="176" rx="27" ry="32" {fillsw(m, None)}/>'
                      f'<ellipse cx="152" cy="176" rx="27" ry="32" fill="url(#pat)"/>'
                      f'<path d="M150 198 C142 216 138 242 137 266 C138 275 154 275 156 266 '
                      f'C158 242 162 220 170 200 Z" {fillsw(s, None)}/>')
        sleeve += f'<path d="M132 176 Q152 190 172 176 M132 160 Q152 174 172 160" stroke="{OUT}" stroke-width="1.8" fill="none" opacity=".45"/>'
        hand = f'<ellipse cx="147" cy="281" rx="9" ry="11" fill="{SKIN}" stroke="{OUT}" stroke-width="2.6"/>'
    elif kind == "trumpet":
        sleeve = (f'<path d="M166 148 C150 154 140 176 136 206 L131 230 C117 250 110 272 108 294 '
                  f'C130 303 157 293 170 270 L158 210 C160 188 168 170 180 158 Z" {fillsw(m, pat)}/>')
        if pat:
            sleeve += (f'<path d="M166 148 C150 154 140 176 136 206 L131 230 C117 250 110 272 108 294 '
                       f'C130 303 157 293 170 270 L158 210 C160 188 168 170 180 158 Z" fill="url(#pat)"/>')
        sleeve += f'<path d="M118 288 Q138 297 162 280" stroke="{s}" stroke-width="5" fill="none"/>'
        hand = f'<ellipse cx="142" cy="296" rx="8.5" ry="10" fill="{SKIN}" stroke="{OUT}" stroke-width="2.6"/>'
    elif kind == "mail":
        sleeve = (f'<path d="M166 148 C150 154 140 176 136 206 L132 258 C132 268 152 272 156 264 '
                  f'L158 210 C160 188 168 170 180 158 Z" {fillsw(STEEL_D, None)}/>')
        sleeve += (f'<path d="M166 148 C150 154 140 176 136 206 L132 258 C132 268 152 272 156 264 '
                   f'L158 210 C160 188 168 170 180 158 Z" fill="url(#mail)"/>')
        hand = f'<ellipse cx="144" cy="279" rx="9" ry="10" fill="{LEATHER}" stroke="{OUT}" stroke-width="2.6"/>'
    else:  # fitted
        sleeve = (f'<path d="M166 148 C150 154 140 176 136 206 L130 262 C130 271 148 275 152 266 '
                  f'L158 210 C160 188 168 170 180 158 Z" {fillsw(m, pat)}/>')
        if pat:
            sleeve += (f'<path d="M166 148 C150 154 140 176 136 206 L130 262 C130 271 148 275 152 266 '
                       f'L158 210 C160 188 168 170 180 158 Z" fill="url(#pat)"/>')
        hand = f'<ellipse cx="141" cy="281" rx="9" ry="11" fill="{SKIN}" stroke="{OUT}" stroke-width="2.6"/>'
    return sleeve, hand


def arms(spec, m, s, a, pat):
    kind = spec.get("sleeve", "fitted")
    sleeve, hand = arm_shape(kind, m, s, pat)
    out = sleeve + hand + mir(sleeve) + mir(hand)
    if kind in ("fitted", "hanging", "trumpet") and spec.get("cuffs"):
        cuff = f'<path d="M129 254 Q141 262 153 255" stroke="{a}" stroke-width="6" fill="none"/>'
        out += cuff + mir(cuff)
    return out


# ---------------------------------------------------------------- headwear
def face(cy=106, rx=24, ry=28):
    return f'<ellipse cx="200" cy="{cy}" rx="{rx}" ry="{ry}" fill="{SKIN}" stroke="{OUT}" stroke-width="2.6"/>'


def headwear(kind, hc, spec):
    """Return (behind, front): behind is drawn before the head, front after."""
    behind = front = ""
    c = hc
    if kind == "veil":
        behind = (f'<path d="M158 120 C146 54 254 54 242 120 C242 150 236 172 200 178 '
                  f'C164 172 158 150 158 120 Z" {fillsw(c, None)}/>'
                  f'<path d="M160 124 C154 160 160 188 200 196 C240 188 246 160 240 124 '
                  f'C234 150 222 164 200 168 C178 164 166 150 160 124 Z" fill="{c}" stroke="{OUT}" stroke-width="2.4"/>')
        front = (f'<path d="M170 80 C182 66 218 66 230 80 L230 92 C214 80 186 80 170 92 Z" '
                 f'{fillsw(c, None)}/>')
    elif kind == "wimple":
        behind = (f'<path d="M160 122 C148 54 252 54 240 122 C242 150 240 170 200 178 '
                  f'C160 170 158 150 160 122 Z" {fillsw(c, None)}/>'
                  f'<path d="M162 126 C150 150 156 180 200 188 C244 180 250 150 238 126 '
                  f'C238 158 226 176 200 180 C174 176 162 158 162 126 Z" fill="{c}" stroke="{OUT}" stroke-width="2.4"/>')
        front = (f'<path d="M172 78 C184 64 216 64 228 78 L230 96 C216 84 184 84 170 96 Z" '
                 f'{fillsw(c, None)}/>')
    elif kind == "caul":
        behind = (f'<path d="M162 118 C154 60 246 60 238 118 C236 138 226 150 200 154 '
                  f'C174 150 164 138 162 118 Z" {fillsw(c, None)}/>'
                  f'<path d="M164 100 Q200 78 236 100 M166 114 Q200 92 234 114 M176 84 L176 140 '
                  f'M200 76 L200 152 M224 84 L224 140" stroke="{OUT}" stroke-width="1.6" fill="none" opacity=".5"/>'
                  f'<circle cx="182" cy="118" r="3.4" fill="#f6efe0" stroke="{OUT}" stroke-width="1.2"/>'
                  f'<circle cx="200" cy="126" r="3.4" fill="#f6efe0" stroke="{OUT}" stroke-width="1.2"/>'
                  f'<circle cx="218" cy="118" r="3.4" fill="#f6efe0" stroke="{OUT}" stroke-width="1.2"/>')
        front = (f'<path d="M172 84 Q200 66 228 84" stroke="{c}" stroke-width="9" fill="none" '
                 f'stroke-linecap="round"/>')
    elif kind == "hennin":
        behind = (f'<path d="M186 76 L200 6 L214 76 Z" {fillsw(c, None)}/>'
                  f'<path d="M212 26 C236 62 238 122 228 158 C224 122 220 88 206 58 Z" '
                  f'fill="{mix(c, "#ffffff", .45)}" stroke="{OUT}" stroke-width="2.2"/>')
        front = (f'<path d="M180 80 L200 6 L220 80" fill="none" stroke="{OUT}" stroke-width="2.6" stroke-linejoin="round"/>'
                 f'<rect x="178" y="70" width="44" height="13" rx="6" {fillsw(c, None)}/>'
                 f'<circle cx="200" cy="76" r="4" fill="#f6efe0" stroke="{OUT}" stroke-width="1.4"/>')
    elif kind == "horned":
        behind = (f'<path d="M176 80 C148 66 132 44 138 22 C158 34 172 52 180 72 Z" {fillsw(c, None)}/>'
                  + mir(f'<path d="M176 80 C148 66 132 44 138 22 C158 34 172 52 180 72 Z" {fillsw(c, None)}/>')
                  + f'<path d="M158 116 C150 58 250 58 242 116 C240 146 232 166 200 172 '
                    f'C168 166 160 146 158 116 Z" fill="{mix(c, "#ffffff", .55)}" stroke="{OUT}" stroke-width="2.4"/>')
        front = (f'<path d="M174 78 C186 64 214 64 226 78 L228 94 C214 82 186 82 172 94 Z" {fillsw(c, None)}/>'
                 f'<circle cx="200" cy="74" r="5" fill="#f6efe0" stroke="{OUT}" stroke-width="1.4"/>')
    elif kind == "crown":
        front = (f'<path d="M174 80 L174 58 L186 70 L193 48 L200 66 L207 48 L214 70 L226 58 L226 80 Z" '
                 f'{fillsw(GOLD, None)}/>'
                 f'<circle cx="200" cy="66" r="4" fill="{spec.get("gem", "#8d1f26")}" stroke="{OUT}" stroke-width="1.3"/>'
                 f'<circle cx="186" cy="72" r="3" fill="#f6efe0" stroke="{OUT}" stroke-width="1.2"/>'
                 f'<circle cx="214" cy="72" r="3" fill="#f6efe0" stroke="{OUT}" stroke-width="1.2"/>')
    elif kind == "circlet":
        front = (f'<path d="M172 84 C184 72 216 72 228 84" fill="none" stroke="{GOLD}" stroke-width="7" stroke-linecap="round"/>'
                 f'<circle cx="200" cy="75" r="4.5" fill="{spec.get("gem", "#8d1f26")}" stroke="{OUT}" stroke-width="1.3"/>')
    elif kind == "coif":
        behind = (f'<path d="M162 116 C154 58 246 58 238 116 C236 140 226 154 200 158 '
                  f'C174 154 164 140 162 116 Z" {fillsw(c, None)}/>')
        front = (f'<path d="M170 86 C182 70 218 70 230 86 L232 100 C216 86 184 86 168 100 Z" {fillsw(c, None)}/>'
                 f'<path d="M162 122 C150 134 146 148 150 162 M238 122 C250 134 254 148 250 162" '
                 f'stroke="{OUT}" stroke-width="2.4" fill="none"/>')
    elif kind == "strawhat":
        behind = f'<ellipse cx="200" cy="76" rx="78" ry="21" {fillsw("#d9b467", None)}/>'
        front = (f'<path d="M170 76 C170 36 230 36 230 76 Z" {fillsw("#cfa552", None)}/>'
                 f'<path d="M172 68 Q200 80 228 68" stroke="{spec.get("band", "#8d1f26")}" stroke-width="8" fill="none"/>'
                 f'<ellipse cx="200" cy="76" rx="78" ry="21" fill="none" stroke="{OUT}" stroke-width="2.6"/>')
    elif kind == "kettle":
        behind = f'<ellipse cx="200" cy="76" rx="62" ry="16" {fillsw(STEEL, None)}/>'
        front = (f'<path d="M170 76 C172 42 228 42 230 76 Z" {fillsw(STEEL, None)}/>'
                 f'<path d="M200 44 L200 76" stroke="{OUT}" stroke-width="2" opacity=".5"/>'
                 f'<ellipse cx="200" cy="76" rx="62" ry="16" fill="none" stroke="{OUT}" stroke-width="2.6"/>')
    elif kind == "bascinet":
        front = (f'<path d="M168 112 C164 56 236 56 232 112 L234 132 C220 146 180 146 166 132 Z" {fillsw(STEEL, None)}/>'
                 f'<path d="M176 100 L224 100 L222 110 L178 110 Z" fill="#2a1f17"/>'
                 f'<path d="M200 56 L200 100 M176 122 L224 122" stroke="{OUT}" stroke-width="2" opacity=".6"/>'
                 f'<path d="M196 40 Q208 20 226 22 Q214 34 204 48 Z" fill="{spec.get("plume", "#8d1f26")}" stroke="{OUT}" stroke-width="2"/>')
    elif kind == "greathelm":
        front = (f'<path d="M170 108 C168 56 232 56 230 108 L232 140 C220 152 180 152 168 140 Z" {fillsw(STEEL, None)}/>'
                 f'<rect x="178" y="96" width="44" height="7" fill="#2a1f17"/>'
                 f'<rect x="197" y="103" width="6" height="34" fill="#2a1f17"/>'
                 f'<path d="M182 126 L188 126 M192 132 L198 132 M206 132 L212 132 M216 126 L222 126" stroke="#2a1f17" stroke-width="3"/>'
                 f'<path d="M170 84 L230 84" stroke="{spec.get("band", "#8d1f26")}" stroke-width="8"/>')
    elif kind == "sallet":
        front = (f'<path d="M168 108 C166 54 234 54 232 108 L236 126 L164 126 Z" {fillsw(STEEL, None)}/>'
                 f'<path d="M168 104 L232 104" stroke="{OUT}" stroke-width="2" opacity=".5"/>'
                 f'<path d="M176 112 L224 112 L220 120 L180 120 Z" fill="#2a1f17"/>'
                 f'<path d="M164 126 L150 138 L170 132 Z" {fillsw(STEEL, None)}/>')
    elif kind == "chaperon":
        behind = (f'<path d="M244 72 C264 84 270 112 260 132 C254 110 244 96 232 86 Z" {fillsw(c, None)}/>')
        front = (f'<ellipse cx="200" cy="68" rx="52" ry="22" {fillsw(c, None)}/>'
                 f'<ellipse cx="200" cy="64" rx="32" ry="11" fill="{darken(c, .25)}" stroke="{OUT}" stroke-width="2.2"/>'
                 f'<path d="M170 88 Q200 100 230 88" stroke="{OUT}" stroke-width="2" fill="none" opacity=".5"/>')
    elif kind in ("hood", "cowl"):
        behind = (f'<path d="M200 42 C158 46 138 86 142 130 C144 154 160 166 200 168 '
                  f'C240 166 256 154 258 130 C262 86 242 46 200 42 Z" {fillsw(c, None)}/>')
        front = (f'<path d="M178 108 C178 76 222 76 222 108 C222 132 212 146 200 148 '
                 f'C188 146 178 132 178 108 Z" fill="{SKIN}" stroke="{OUT}" stroke-width="2.4"/>')
    elif kind == "mailcoif":
        behind = (f'<path d="M160 120 C150 56 250 56 240 120 C240 150 232 170 200 174 '
                  f'C168 170 160 150 160 120 Z" {fillsw(STEEL_D, None)}/>'
                  f'<path d="M160 120 C150 56 250 56 240 120 C240 150 232 170 200 174 '
                  f'C168 170 160 150 160 120 Z" fill="url(#mail)"/>')
        front = (f'<path d="M174 108 C174 76 226 76 226 108 C226 132 216 146 200 148 '
                 f'C184 146 174 132 174 108 Z" fill="{SKIN}" stroke="{OUT}" stroke-width="2.4"/>')
    elif kind == "wreath":
        cols = spec.get("wreath", ["#4d6b45", "#c98588", "#c49a3f"])
        items = ""
        for i in range(9):
            ang = math.radians(200 + i * 17.5)
            x = 200 + 38 * math.cos(ang)
            y = 80 + 15 * math.sin(ang)
            items += (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7" fill="{cols[i % len(cols)]}" '
                      f'stroke="{OUT}" stroke-width="1.8"/>')
            if i % 3 == 0:
                items += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.4" fill="#f6efe0"/>'
        front = items
    elif kind == "turban":
        front = (f'<ellipse cx="200" cy="70" rx="50" ry="27" {fillsw(c, None)}/>'
                 f'<ellipse cx="200" cy="62" rx="40" ry="17" {fillsw(mix(c, "#ffffff", .25), None)}/>'
                 f'<path d="M164 76 Q200 92 236 76" stroke="{OUT}" stroke-width="2" fill="none" opacity=".45"/>'
                 f'<circle cx="200" cy="84" r="5" fill="{spec.get("gem", "#c49a3f")}" stroke="{OUT}" stroke-width="1.4"/>')
    elif kind in ("flatcap", "feathercap"):
        front = (f'<path d="M164 76 C164 52 236 52 236 76 Z" {fillsw(c, None)}/>'
                 f'<ellipse cx="200" cy="77" rx="46" ry="11" {fillsw(c, None)}/>'
                 f'<path d="M170 70 Q200 82 230 70" stroke="{OUT}" stroke-width="1.8" fill="none" opacity=".4"/>')
        if kind == "feathercap":
            front += (f'<path d="M226 62 C250 40 274 34 288 40 C270 52 252 66 236 78 Z" '
                      f'fill="{spec.get("plume", "#efe2c4")}" stroke="{OUT}" stroke-width="2.2"/>'
                      f'<path d="M230 68 C248 54 266 44 282 40" stroke="{OUT}" stroke-width="1.4" fill="none" opacity=".5"/>')
    elif kind == "frenchhood":
        behind = (f'<path d="M158 120 C150 62 250 62 242 120 C242 146 232 162 200 166 '
                  f'C168 162 158 146 158 120 Z" fill="{mix(c, "#ffffff", .35)}" stroke="{OUT}" stroke-width="2.4"/>')
        front = (f'<path d="M166 88 C170 58 230 58 234 88 C234 98 226 104 200 106 '
                 f'C174 104 166 98 166 88 Z" {fillsw(c, None)}/>'
                 f'<path d="M166 90 C176 100 224 100 234 90" stroke="{GOLD}" stroke-width="4" fill="none"/>'
                 f'<circle cx="200" cy="72" r="4.5" fill="{spec.get("gem", "#c49a3f")}" stroke="{OUT}" stroke-width="1.3"/>')
    elif kind == "boxhat":
        behind = (f'<path d="M150 86 L250 86 L258 40 L142 40 Z" {fillsw(c, None)}/>'
                  f'<path d="M158 116 C152 66 248 66 242 116 C240 140 232 156 200 160 '
                  f'C168 156 160 140 158 116 Z" fill="{mix(c, "#ffffff", .45)}" stroke="{OUT}" stroke-width="2.4"/>')
        front = (f'<path d="M168 90 L232 90" stroke="{GOLD}" stroke-width="6"/>'
                 f'<path d="M150 86 L250 86" stroke="{OUT}" stroke-width="2.4"/>')
    elif kind == "furhat":
        front = (f'<path d="M160 88 C160 44 240 44 240 88 Z" {fillsw(c, None)}/>'
                 f'<path d="M156 88 Q200 100 244 88 Q244 104 200 108 Q156 104 156 88 Z" {fillsw(FUR, None)}/>'
                 f'<path d="M168 92 q4 4 0 8 M184 96 q4 4 0 8 M200 98 q4 4 0 8 M216 96 q4 4 0 8 M232 92 q4 4 0 8" '
                 f'stroke="{OUT}" stroke-width="1.6" fill="none" opacity=".55"/>')
    elif kind == "papercrown":
        front = (f'<path d="M172 80 L176 54 L188 68 L194 44 L200 64 L208 44 L214 68 L226 54 L228 80 Z" '
                 f'{fillsw(c, None)}/>'
                 f'<path d="M182 70 L186 62 M200 70 L200 58 M218 70 L214 62" stroke="{OUT}" stroke-width="1.6" opacity=".5"/>')
    elif kind == "hollycrown":
        front = ""
        for i in range(8):
            ang = math.radians(198 + i * 20)
            x = 200 + 36 * math.cos(ang)
            y = 80 + 14 * math.sin(ang)
            front += (f'<path d="M{x:.1f} {y:.1f} l-9 -4 l4 8 l-8 2 l9 5 l-1 -8 Z" fill="#3d5c3c" '
                      f'stroke="{OUT}" stroke-width="1.5"/>'
                      f'<circle cx="{x:.1f}" cy="{y + 5:.1f}" r="3.4" fill="#b33a2e" stroke="{OUT}" stroke-width="1.3"/>')
    elif kind == "icecrown":
        front = (f'<path d="M174 80 L176 50 L188 66 L194 36 L200 62 L206 36 L212 66 L224 50 L226 80 Z" '
                 f'fill="#dbe6ee" stroke="{OUT}" stroke-width="2.4" stroke-linejoin="round"/>'
                 f'<circle cx="200" cy="66" r="4" fill="#7fa9c9" stroke="{OUT}" stroke-width="1.3"/>'
                 f'<circle cx="186" cy="72" r="3" fill="#f6efe0" stroke="{OUT}" stroke-width="1.2"/>'
                 f'<circle cx="214" cy="72" r="3" fill="#f6efe0" stroke="{OUT}" stroke-width="1.2"/>')
    elif kind == "mask":
        front = (f'<path d="M178 96 C186 84 214 84 222 96 C222 112 214 122 200 124 '
                 f'C186 122 178 112 178 96 Z" fill="#f4ecda" stroke="{OUT}" stroke-width="2.4"/>'
                 f'<path d="M190 100 L196 100 M204 100 L210 100" stroke="{OUT}" stroke-width="3.4"/>'
                 f'<path d="M200 108 L220 122 L212 104 Z" fill="#c49a3f" stroke="{OUT}" stroke-width="2"/>')
        behind = (f'<path d="M166 96 C154 62 178 44 200 44 C222 44 246 62 234 96 '
                  f'C226 70 212 60 200 60 C188 60 174 70 166 96 Z" fill="#f7f1e2" stroke="{OUT}" stroke-width="2.2"/>')
    elif kind == "kokoshnik":
        veil = spec.get("veilc", "#f3ebd8")
        behind = (f'<path d="M160 120 C150 58 250 58 240 120 C242 150 236 172 200 178 '
                  f'C164 172 158 150 160 120 Z" fill="{veil}" stroke="{OUT}" stroke-width="2.4"/>')
        front = (f'<path d="M166 86 C164 52 182 26 200 18 C218 26 236 52 234 86 Z" {fillsw(c, None)}/>'
                 f'<path d="M176 84 C176 58 188 40 200 33 C212 40 224 58 224 84 Z" '
                 f'fill="{lighten(c, .3)}" stroke="{OUT}" stroke-width="2"/>'
                 f'<path d="M200 33 L200 84 M187 52 L213 52 M182 68 L218 68" stroke="{OUT}" '
                 f'stroke-width="1.6" opacity=".45" fill="none"/>'
                 + "".join(f'<circle cx="{x}" cy="{y}" r="2.8" fill="#f6efe0" stroke="{OUT}" stroke-width="1.1"/>'
                           for x, y in ((174, 80), (181, 60), (190, 40), (200, 24), (210, 40), (219, 60), (226, 80)))
                 + "".join(f'<circle cx="{x}" cy="90" r="2.6" fill="#f6efe0" stroke="{OUT}" stroke-width="1"/>'
                           for x in (180, 187, 194, 200, 206, 213, 220))
                 + f'<path d="M168 86 Q200 98 232 86" stroke="{OUT}" stroke-width="2.2" fill="none"/>')
    elif kind == "kika":
        veil = spec.get("veilc", "#f3ebd8")
        behind = (f'<path d="M158 122 C148 60 252 60 242 122 C244 152 236 174 200 180 '
                  f'C164 174 156 152 158 122 Z" fill="{veil}" stroke="{OUT}" stroke-width="2.4"/>')
        front = (f'<path d="M166 88 C166 62 178 46 190 42 C194 56 197 64 200 68 '
                 f'C203 64 206 56 210 42 C222 46 234 62 234 88 C224 78 212 72 200 72 '
                 f'C188 72 176 78 166 88 Z" {fillsw(c, None)}/>'
                 f'<path d="M177 86 C177 66 186 52 193 46 C195 58 197 66 200 70 '
                 f'C203 66 205 58 207 46 C214 52 223 66 223 86 C214 79 186 79 177 86 Z" '
                 f'fill="{lighten(c, .28)}" stroke="{OUT}" stroke-width="1.8"/>'
                 + "".join(f'<circle cx="{x}" cy="90" r="2.6" fill="#f6efe0" stroke="{OUT}" stroke-width="1"/>'
                           for x in (178, 186, 194, 200, 206, 214, 222))
                 + f'<path d="M168 88 Q200 100 232 88" stroke="{OUT}" stroke-width="2.2" fill="none"/>')
    elif kind == "soroka":
        behind = (f'<path d="M158 120 C150 60 250 60 242 120 C242 150 236 172 200 178 '
                  f'C164 172 158 150 158 120 Z" {fillsw(c, None)}/>')
        front = (f'<path d="M170 86 C184 70 216 70 230 86 L232 98 C216 84 184 84 168 98 Z" {fillsw(c, None)}/>'
                 f'<circle cx="238" cy="94" r="7" {fillsw(c, None)}/>'
                 f'<path d="M242 100 C252 112 254 132 246 148 M236 100 C240 116 238 130 230 142" '
                 f'stroke="{c}" stroke-width="6" fill="none" stroke-linecap="round"/>'
                 f'<path d="M242 100 C252 112 254 132 246 148 M236 100 C240 116 238 130 230 142" '
                 f'stroke="{OUT}" stroke-width="1.6" fill="none" opacity=".4"/>')
    elif kind == "kolpak":
        front = (f'<path d="M178 80 L200 16 L222 80 Z" {fillsw(c, None)}/>'
                 f'<circle cx="200" cy="14" r="5" {fillsw(c, None)}/>'
                 f'<path d="M172 80 Q200 92 228 80 Q228 96 200 100 Q172 96 172 80 Z" {fillsw(FUR, None)}/>'
                 f'<path d="M200 20 L200 78" stroke="{OUT}" stroke-width="1.6" opacity=".35" fill="none"/>')
    elif kind == "murmolka":
        front = (f'<path d="M172 82 L176 42 Q200 32 224 42 L228 82 Z" {fillsw(c, None)}/>'
                 f'<path d="M168 82 Q200 94 232 82 Q232 98 200 102 Q168 98 168 82 Z" {fillsw(FUR, None)}/>'
                 f'<path d="M200 34 L200 84" stroke="{OUT}" stroke-width="1.6" opacity=".35" fill="none"/>'
                 f'<path d="M188 38 L188 84 M212 38 L212 84" stroke="{OUT}" stroke-width="1.2" '
                 f'opacity=".25" fill="none"/>')
    elif kind == "sholom":
        behind = (f'<path d="M166 96 C156 116 160 144 176 162 L224 162 C240 144 244 116 234 96 Z" '
                  f'fill="url(#mail)" stroke="{OUT}" stroke-width="2.4"/>')
        front = (f'<path d="M172 94 C172 68 184 50 200 26 C216 50 228 68 228 94 C214 84 186 84 172 94 Z" '
                 f'{fillsw(STEEL, None)}/>'
                 f'<path d="M200 26 L200 92" stroke="{OUT}" stroke-width="1.8" opacity=".45" fill="none"/>'
                 f'<path d="M196 86 L204 86 L204 116 L196 116 Z" {fillsw(STEEL_D, None)}/>'
                 f'<path d="M200 26 L200 12" stroke="{OUT}" stroke-width="3"/>'
                 f'<circle cx="200" cy="11" r="5" {fillsw(GOLD, None)}/>'
                 f'<path d="M176 92 Q200 104 224 92" stroke="{GOLD}" stroke-width="4" fill="none"/>')
    elif kind == "klobuk":
        behind = (f'<path d="M164 92 C150 104 146 140 156 176 C176 182 200 182 200 182 '
                  f'C200 182 224 182 244 176 C254 140 250 104 236 92 Z" {fillsw(c, None)}/>')
        front = (f'<path d="M170 88 L170 54 Q200 42 230 54 L230 88 Z" {fillsw(c, None)}/>'
                 f'<ellipse cx="200" cy="52" rx="30" ry="9" {fillsw(c, None)}/>'
                 f'<path d="M170 88 Q200 100 230 88" stroke="{OUT}" stroke-width="2.2" fill="none"/>'
                 f'<path d="M200 58 L200 82 M193 66 L207 66" stroke="{GOLD}" stroke-width="3" fill="none"/>')
    return behind, front


# ---------------------------------------------------------------- props
def belt(y, a, wide=10):
    return (f'<rect x="168" y="{y}" width="64" height="{wide}" rx="5" {fillsw(a, None)}/>'
            f'<rect x="191" y="{y - 2}" width="18" height="{wide + 4}" rx="3" fill="{darken(a, .25)}" '
            f'stroke="{OUT}" stroke-width="2"/>')


def pouch(x=234, y=238, c=LEATHER):
    return (f'<path d="M{x} {y} h30 l4 30 q-19 8 -38 0 Z" {fillsw(c, None)}/>'
            f'<path d="M{x} {y} h30 l-4 12 q-11 4 -22 0 Z" fill="{lighten(c, .18)}" stroke="{OUT}" stroke-width="2"/>'
            f'<circle cx="{x + 15}" cy="{y + 16}" r="2.6" fill="{GOLD}" stroke="{OUT}" stroke-width="1.2"/>')


def sword(ox=246, oy=230, rot=-20):
    return (f'<g transform="translate({ox} {oy}) rotate({rot})">'
            f'<rect x="-6" y="0" width="12" height="176" rx="4" {fillsw("#3d2b1d", None)}/>'
            f'<rect x="-26" y="-8" width="52" height="9" rx="4" {fillsw(GOLD, None)}/>'
            f'<rect x="-5" y="-32" width="10" height="26" rx="3" {fillsw(LEATHER, None)}/>'
            f'<circle cx="0" cy="-36" r="7.5" {fillsw(GOLD, None)}/></g>')


def dagger(ox=238, oy=236, rot=26):
    return (f'<g transform="translate({ox} {oy}) rotate({rot})">'
            f'<path d="M-5 4 L0 78 L5 4 Z" {fillsw(STEEL, None)}/>'
            f'<rect x="-16" y="-3" width="32" height="7" rx="3" {fillsw(GOLD, None)}/>'
            f'<rect x="-4" y="-24" width="8" height="22" rx="3" {fillsw(LEATHER, None)}/>'
            f'<circle cx="0" cy="-27" r="5.5" {fillsw(GOLD, None)}/></g>')


def staff(x=120, top=96, bottom=452, c=WOOD):
    return (f'<path d="M{x} {bottom} C{x - 6} 360 {x + 5} 250 {x} {top}" stroke="{OUT}" stroke-width="11" '
            f'stroke-linecap="round" fill="none"/>'
            f'<path d="M{x} {bottom} C{x - 6} 360 {x + 5} 250 {x} {top}" stroke="{c}" stroke-width="6.5" '
            f'stroke-linecap="round" fill="none"/>')


def crook(x=120, top=96, bottom=452, c=WOOD):
    return (staff(x, top, bottom, c) +
            f'<path d="M{x} {top} C{x - 2} {top - 26} {x + 30} {top - 32} {x + 30} {top - 8}" '
            f'stroke="{OUT}" stroke-width="11" stroke-linecap="round" fill="none"/>'
            f'<path d="M{x} {top} C{x - 2} {top - 26} {x + 30} {top - 32} {x + 30} {top - 8}" '
            f'stroke="{c}" stroke-width="6.5" stroke-linecap="round" fill="none"/>')


def bow(x=112, c=WOOD):
    return (f'<path d="M{x + 12} 120 C{x - 26} 210 {x - 26} 330 {x + 14} 420" fill="none" '
            f'stroke="{OUT}" stroke-width="10" stroke-linecap="round"/>'
            f'<path d="M{x + 12} 120 C{x - 26} 210 {x - 26} 330 {x + 14} 420" fill="none" '
            f'stroke="{c}" stroke-width="5.5" stroke-linecap="round"/>'
            f'<path d="M{x + 12} 120 L{x + 14} 420" stroke="{OUT}" stroke-width="1.6" opacity=".8"/>')


def lute(x=262, y=286):
    return (f'<g transform="translate({x} {y}) rotate(28)">'
            f'<ellipse cx="0" cy="0" rx="33" ry="42" {fillsw("#b9833f", None)}/>'
            f'<circle cx="0" cy="6" r="10" fill="#4a3018" stroke="{OUT}" stroke-width="2"/>'
            f'<rect x="-9" y="-92" width="18" height="64" rx="4" {fillsw("#6d4a2c", None)}/>'
            f'<path d="M-7 -90 L-3 -20 M0 -92 L0 -20 M7 -90 L3 -20" stroke="#f1e2c0" stroke-width="1.4"/>'
            f'<rect x="-12" y="-102" width="24" height="12" rx="3" {fillsw("#8a5f36", None)}/>'
            f'<path d="M-16 -8 L-22 -2 M16 -8 L22 -2" stroke="{OUT}" stroke-width="3.4" stroke-linecap="round"/></g>')


def book(x=228, y=286, c="#8d1f26"):
    return (f'<g transform="translate({x} {y}) rotate(-8)">'
            f'<rect x="0" y="0" width="46" height="58" rx="3" {fillsw(c, None)}/>'
            f'<rect x="5" y="5" width="38" height="48" fill="#f4ecd6" stroke="{OUT}" stroke-width="1.8"/>'
            f'<path d="M12 14 H36 M12 22 H36 M12 30 H36 M12 38 H28" stroke="{OUT}" stroke-width="1.6" opacity=".45"/>'
            f'<rect x="0" y="0" width="8" height="58" rx="3" fill="{darken(c, .2)}" stroke="{OUT}" stroke-width="2"/>'
            f'<path d="M42 58 v10 h-10" stroke="{GOLD}" stroke-width="3" fill="none"/></g>')


def basket(x=112, y=288, fillc="#c98588", handle=True):
    out = (f'<path d="M{x} {y} h64 l-8 52 q-24 9 -48 0 Z" {fillsw("#c39a5e", None)}/>'
           f'<path d="M{x + 6} {y + 12} h52 M{x + 9} {y + 26} h46 M{x + 12} {y + 40} h40" '
           f'stroke="{OUT}" stroke-width="1.8" opacity=".5"/>')
    for i, cx in enumerate((x + 14, x + 30, x + 46)):
        out += f'<circle cx="{cx}" cy="{y - 2 + (i % 2) * 4}" r="10" fill="{fillc}" stroke="{OUT}" stroke-width="2"/>'
    if handle:
        out += (f'<path d="M{x + 4} {y + 2} C{x + 10} {y - 40} {x + 54} {y - 40} {x + 60} {y + 2}" '
                f'fill="none" stroke="{OUT}" stroke-width="6" stroke-linecap="round"/>'
                f'<path d="M{x + 4} {y + 2} C{x + 10} {y - 40} {x + 54} {y - 40} {x + 60} {y + 2}" '
                f'fill="none" stroke="#c39a5e" stroke-width="3" stroke-linecap="round"/>')
    return out


def lantern(x=128, y=300):
    return (f'<path d="M{x + 14} {y - 22} L{x + 14} {y} " stroke="{OUT}" stroke-width="3"/>'
            f'<rect x="{x}" y="{y}" width="28" height="40" rx="4" fill="#f7d87e" stroke="{OUT}" stroke-width="2.6"/>'
            f'<rect x="{x - 4}" y="{y - 6}" width="36" height="8" rx="3" {fillsw(STEEL_D, None)}/>'
            f'<rect x="{x - 4}" y="{y + 38}" width="36" height="8" rx="3" {fillsw(STEEL_D, None)}/>'
            f'<path d="M{x + 14} {y + 6} C{x + 8} {y + 18} {x + 14} {y + 26} {x + 14} {y + 32} '
            f'C{x + 20} {y + 26} {x + 20} {y + 14} {x + 14} {y + 6} Z" fill="#e98a2e"/>')


def banner(x=304, y=100, h=350, c="#8d1f26", a=GOLD):
    return (f'<path d="M{x} {y} L{x} {y + h}" stroke="{OUT}" stroke-width="8" stroke-linecap="round"/>'
            f'<path d="M{x} {y} L{x} {y + h}" stroke="{WOOD}" stroke-width="4" stroke-linecap="round"/>'
            f'<path d="M{x} {y} L{x + 62} {y + 18} L{x} {y + 44} Z" {fillsw(c, None)}/>'
            f'<circle cx="{x + 22}" cy="{y + 20}" r="6" fill="{a}" stroke="{OUT}" stroke-width="1.6"/>')


def shield(c="#46688a", c2=GOLD, pat=False):
    d = "M96 208 H180 V282 C180 322 148 348 138 352 C128 348 96 322 96 282 Z"
    out = f'<path d="{d}" {fillsw(c, None)}/>'
    if pat:
        out += f'<path d="{d}" fill="url(#pat)"/>'
    out += (f'<path d="{d}" fill="none" stroke="{OUT}" stroke-width="3"/>'
            f'<path d="M96 208 H180" stroke="{c2}" stroke-width="8"/>'
            f'<circle cx="138" cy="270" r="14" fill="{c2}" stroke="{OUT}" stroke-width="2.4"/>')
    return out


def rosary(x=196, y=228):
    pts = []
    for i in range(11):
        t = i / 10
        ang = math.radians(0 + t * 300)
        pts.append((x + 20 * math.cos(ang) * (0.6 + 0.4 * t), y + 18 + t * 62 + 8 * math.sin(ang)))
    out = f'<path d="M{pts[0][0]:.1f} {pts[0][1]:.1f} ' + " ".join(f"L{p[0]:.1f} {p[1]:.1f}" for p in pts[1:]) + \
          f'" fill="none" stroke="{OUT}" stroke-width="1.6" opacity=".6"/>'
    for i, (px, py) in enumerate(pts):
        out += f'<circle cx="{px:.1f}" cy="{py:.1f}" r="3.4" fill="{"#c49a3f" if i % 4 else "#f6efe0"}" stroke="{OUT}" stroke-width="1.3"/>'
    return out


def flowers(x=140, y=286):
    out = ""
    for i, (dx, dy, r) in enumerate(((-12, 0, 11), (6, -10, 10), (10, 8, 10), (-2, 16, 8))):
        cols = ["#c98588", "#dba7a0", "#c49a3f", "#f7f0e1"]
        out += f'<circle cx="{x + dx}" cy="{y + dy}" r="{r}" fill="{cols[i]}" stroke="{OUT}" stroke-width="2"/>'
        out += f'<circle cx="{x + dx}" cy="{y + dy}" r="{r * 0.35:.1f}" fill="#f4e3b6"/>'
    out += (f'<path d="M{x} {y + 22} C{x + 4} {y + 40} {x - 2} {y + 52} {x + 2} {y + 66}" stroke="{OUT}" '
            f'stroke-width="4" fill="none" stroke-linecap="round"/>')
    return out


def quiver(x=240, y=210, rot=18):
    return (f'<g transform="translate({x} {y}) rotate({rot})">'
            f'<rect x="-13" y="0" width="26" height="88" rx="7" {fillsw(LEATHER, None)}/>'
            f'<path d="M-10 6 l4 -26 l4 26 M-2 6 l4 -30 l4 30 M6 6 l4 -24 l4 24" '
            f'fill="#efe2c4" stroke="{OUT}" stroke-width="1.8"/>'
            f'<rect x="-14" y="14" width="28" height="7" fill="{GOLD}" stroke="{OUT}" stroke-width="1.6"/></g>')


def keys(x=214, y=236):
    out = ""
    for dx, dy, r in ((0, 0, 0), (12, 6, 10)):
        out += (f'<g transform="translate({x + dx} {y + dy}) rotate({r})">'
                f'<circle cx="0" cy="12" r="7" fill="none" stroke="{OUT}" stroke-width="5"/>'
                f'<circle cx="0" cy="12" r="7" fill="none" stroke="{GOLD}" stroke-width="2.4"/>'
                f'<rect x="-2" y="19" width="4" height="26" fill="{GOLD}" stroke="{OUT}" stroke-width="1.4"/>'
                f'<path d="M2 38 h7 v5 h-7 M2 44 h5" fill="none" stroke="{OUT}" stroke-width="3.4"/></g>')
    return out


def scroll(x=250, y=292):
    return (f'<g transform="translate({x} {y}) rotate(-14)">'
            f'<rect x="0" y="0" width="52" height="26" rx="8" fill="#f4ecd6" stroke="{OUT}" stroke-width="2.4"/>'
            f'<ellipse cx="52" cy="13" rx="5" ry="13" fill="#e6d8b4" stroke="{OUT}" stroke-width="2.2"/>'
            f'<path d="M10 10 H40 M10 17 H34" stroke="{OUT}" stroke-width="1.6" opacity=".45"/>'
            f'<circle cx="34" cy="22" r="5" fill="#b33a2e" stroke="{OUT}" stroke-width="1.6"/></g>')


def apron(c="#f4ecd6"):
    return (f'<path d="M176 226 L224 226 L242 424 Q200 436 158 424 Z" {fillsw(c, None)}/>'
            f'<path d="M176 226 L224 226 L224 238 L176 238 Z" fill="{darken(c, .1)}" stroke="{OUT}" stroke-width="2"/>'
            f'<path d="M196 330 H204 M182 330 H190 M210 330 H218" stroke="{OUT}" stroke-width="0" />'
            f'<path d="M176 226 L150 214 M224 226 L250 214" stroke="{OUT}" stroke-width="5" fill="none" stroke-linecap="round"/>')


def fur_collar(c=FUR):
    return (f'<path d="M158 144 C172 172 228 172 242 144 C240 178 226 192 200 194 '
            f'C174 192 160 178 158 144 Z" {fillsw(c, None)}/>'
            f'<path d="M170 160 q5 5 0 10 M186 168 q5 5 0 10 M200 172 q5 5 0 10 M214 168 q5 5 0 10 M230 160 q5 5 0 10" '
            f'stroke="{OUT}" stroke-width="1.6" fill="none" opacity=".5"/>')


def horn(x=250, y=246, c="#efe2c4"):
    return (f'<path d="M{x} {y + 22} C{x + 28} {y + 18} {x + 44} {y - 2} {x + 46} {y - 26} '
            f'C{x + 58} {y - 6} {x + 52} {y + 20} {x + 32} {y + 34} C{x + 18} {y + 42} {x + 4} {y + 38} {x} {y + 34} Z" '
            f'{fillsw(c, None)}/>'
            f'<path d="M{x + 2} {y + 28} Q{x + 30} {y + 26} {x + 44} {y - 14}" stroke="{GOLD}" stroke-width="4" fill="none"/>')


def spear(x=300, top=60, bottom=456):
    return (f'<path d="M{x} {top + 34} L{x} {bottom}" stroke="{OUT}" stroke-width="8" stroke-linecap="round"/>'
            f'<path d="M{x} {top + 34} L{x} {bottom}" stroke="{WOOD}" stroke-width="4" stroke-linecap="round"/>'
            f'<path d="M{x} {top - 4} L{x + 10} {top + 22} L{x} {top + 40} L{x - 10} {top + 22} Z" {fillsw(STEEL, None)}/>')


def halberd(x=304, top=52, bottom=456):
    return (spear(x, top, bottom) +
            f'<path d="M{x} {top + 40} C{x - 30} {top + 46} {x - 36} {top + 66} {x - 30} {top + 82} '
            f'C{x - 16} {top + 70} {x - 8} {top + 60} {x} {top + 56} Z" {fillsw(STEEL, None)}/>')


def pitchfork(x=112, top=70, bottom=456):
    return (f'<path d="M{x} {top} L{x} {bottom}" stroke="{OUT}" stroke-width="8" stroke-linecap="round"/>'
            f'<path d="M{x} {top} L{x} {bottom}" stroke="{WOOD}" stroke-width="4" stroke-linecap="round"/>'
            f'<path d="M{x - 20} {top - 16} L{x - 20} {top + 22} M{x} {top - 20} L{x} {top + 22} '
            f'M{x + 20} {top - 16} L{x + 20} {top + 22} M{x - 20} {top + 22} H{x + 20}" '
            f'stroke="{OUT}" stroke-width="7" stroke-linecap="round" fill="none"/>'
            f'<path d="M{x - 20} {top - 16} L{x - 20} {top + 22} M{x} {top - 20} L{x} {top + 22} '
            f'M{x + 20} {top - 16} L{x + 20} {top + 22} M{x - 20} {top + 22} H{x + 20}" '
            f'stroke="{STEEL}" stroke-width="3.4" stroke-linecap="round" fill="none"/>')


def satchel(c=LEATHER):
    return (f'<path d="M160 186 L246 250" stroke="{OUT}" stroke-width="6"/>'
            f'<path d="M160 186 L246 250" stroke="{c}" stroke-width="3"/>'
            + pouch(236, 246, c).replace('h30 l4 30 q-19 8 -38 0 Z', 'h34 l5 34 q-22 9 -44 0 Z'))


def candle():
    return (f'<rect x="136" y="286" width="14" height="38" rx="3" fill="#f4ecd6" stroke="{OUT}" stroke-width="2.2"/>'
            f'<path d="M143 280 C137 268 143 258 143 250 C149 262 149 272 143 280 Z" fill="#f0a43a" stroke="{OUT}" stroke-width="1.6"/>'
            f'<circle cx="143" cy="266" r="16" fill="#f7d87e" opacity=".28"/>')


def bowl():
    return (f'<path d="M118 296 Q146 338 174 296 Z" {fillsw("#8a5f36", None)}/>'
            f'<ellipse cx="146" cy="296" rx="28" ry="8" fill="#f4ecd6" stroke="{OUT}" stroke-width="2.2"/>'
            f'<path d="M138 282 q-6 -10 0 -18 M150 280 q-6 -10 0 -18 M160 284 q-5 -8 0 -14" '
            f'stroke="{OUT}" stroke-width="2" fill="none" opacity=".45" stroke-linecap="round"/>')


def hammer():
    return (f'<path d="M148 244 L128 330" stroke="{OUT}" stroke-width="9" stroke-linecap="round"/>'
            f'<path d="M148 244 L128 330" stroke="{WOOD}" stroke-width="5" stroke-linecap="round"/>'
            f'<g transform="translate(146 238) rotate(-18)"><rect x="-30" y="-15" width="60" height="28" rx="4" '
            f'{fillsw(STEEL_D, None)}/><rect x="-34" y="-15" width="10" height="28" rx="3" {fillsw(STEEL, None)}/></g>')


def sceptre():
    return (f'<path d="M258 250 L286 336" stroke="{OUT}" stroke-width="8" stroke-linecap="round"/>'
            f'<path d="M258 250 L286 336" stroke="{GOLD}" stroke-width="4" stroke-linecap="round"/>'
            f'<circle cx="256" cy="244" r="12" {fillsw(GOLD, None)}/>'
            f'<circle cx="256" cy="244" r="4.5" fill="#b33a2e"/>'
            f'<path d="M258 252 q14 6 10 22 M260 252 q-12 8 -8 22" stroke="{OUT}" stroke-width="2.4" fill="none"/>')


def pail():
    return (f'<path d="M118 290 h54 l-7 46 q-20 7 -40 0 Z" {fillsw("#b08a56", None)}/>'
            f'<path d="M118 290 h54 l-2 12 h-50 Z" fill="#d8bd8b" stroke="{OUT}" stroke-width="2"/>'
            f'<path d="M124 296 C130 262 160 262 166 296" fill="none" stroke="{OUT}" stroke-width="5"/>')


def glove():  # leather falconry glove on the right hand
    return (f'<path d="M244 270 q20 -6 24 12 l6 30 q-12 10 -26 2 Z" {fillsw(LEATHER, None)}/>')


def mask_hint():
    return ""


def balalaika(x=258, y=272, rot=24):
    return (f'<g transform="translate({x} {y}) rotate({rot})">'
            f'<path d="M0 -18 L30 60 L-30 60 Z" {fillsw("#c9924a", None)}/>'
            f'<path d="M-16 34 L0 -6 L16 34 Z" fill="#5a3a1c" stroke="{OUT}" stroke-width="1.6"/>'
            f'<rect x="-4" y="-70" width="8" height="56" rx="2" {fillsw("#6d4a2c", None)}/>'
            f'<path d="M-2 -68 L-2 -18 M2 -68 L2 -18" stroke="#f1e2c0" stroke-width="1.2"/>'
            f'<circle cx="0" cy="-74" r="6" {fillsw("#8a5f36", None)}/>'
            f'<path d="M-20 52 L20 52" stroke="{OUT}" stroke-width="2" opacity=".4"/></g>')


EXTRAS = {
    "pouch": lambda a: pouch(),
    "sword": lambda a: sword(),
    "dagger": lambda a: dagger(),
    "staff": lambda a: staff(),
    "crook": lambda a: crook(),
    "bow": lambda a: bow(),
    "lute": lambda a: lute(),
    "book": lambda a: book(),
    "basket": lambda a: basket(fillc=a),
    "lantern": lambda a: lantern(),
    "banner": lambda a: banner(c=a),
    "shield": lambda a: shield(),
    "rosary": lambda a: rosary(),
    "flowers": lambda a: flowers(),
    "quiver": lambda a: quiver(),
    "keys": lambda a: keys(),
    "scroll": lambda a: scroll(),
    "apron": lambda a: apron(),
    "fur": lambda a: fur_collar(),
    "horn": lambda a: horn(),
    "spear": lambda a: spear(),
    "halberd": lambda a: halberd(),
    "pitchfork": lambda a: pitchfork(),
    "satchel": lambda a: satchel(),
    "candle": lambda a: candle(),
    "bowl": lambda a: bowl(),
    "hammer": lambda a: hammer(),
    "sceptre": lambda a: sceptre(),
    "pail": lambda a: pail(),
    "glove": lambda a: glove(),
    "balalaika": lambda a: balalaika(),
}

# props drawn behind the figure (so the body overlaps them naturally)
BACK_PROPS = {"staff", "crook", "bow", "spear", "halberd", "pitchfork", "banner", "quiver"}
# props that replace the default belt (drawn at the waist themselves)
FRONT_PROPS = {"belt"}


def mail_def():
    return ('<pattern id="mail" width="9" height="9" patternUnits="userSpaceOnUse">'
            '<rect width="9" height="9" fill="#9aa1a8"/>'
            '<circle cx="4.5" cy="4.5" r="3.2" fill="none" stroke="#5f666d" stroke-width="1.5"/>'
            '<circle cx="0" cy="0" r="3.2" fill="none" stroke="#5f666d" stroke-width="1.5"/>'
            '<circle cx="9" cy="0" r="3.2" fill="none" stroke="#5f666d" stroke-width="1.5"/>'
            '<circle cx="0" cy="9" r="3.2" fill="none" stroke="#5f666d" stroke-width="1.5"/>'
            '<circle cx="9" cy="9" r="3.2" fill="none" stroke="#5f666d" stroke-width="1.5"/></pattern>')


def armor_pieces(spec, m, s, a, pat):
    """Cuirass, pauldrons, tassets, greaves for armoured looks."""
    out = ""
    # legs: steel greaves
    leg = (f'<path d="M173 250 L199 250 L197 400 L195 446 L171 446 L169 400 Z" {fillsw(STEEL, None)}/>'
           f'<path d="M169 300 H197 M169 360 H197" stroke="{OUT}" stroke-width="2" opacity=".45"/>'
           f'<path d="M168 438 L196 438 Q192 456 154 460 Q162 450 168 438 Z" {fillsw(STEEL_D, None)}/>')
    out += leg + mir(leg)
    # tassets
    out += (f'<path d="M172 236 L228 236 L242 300 Q200 314 158 300 Z" {fillsw(STEEL, None)}/>'
            f'<path d="M172 256 Q200 268 228 256 M168 278 Q200 292 232 278 M200 238 L200 306" '
            f'stroke="{OUT}" stroke-width="2" opacity=".5" fill="none"/>')
    # cuirass
    out += (f'<path d="M166 148 C178 139 222 139 234 148 L230 204 C228 222 224 232 222 242 L178 242 '
            f'C176 232 172 222 170 204 Z" {fillsw(STEEL, None)}/>'
            f'<path d="M200 150 L200 240 M178 186 Q200 198 222 186 M176 214 Q200 226 224 214" '
            f'stroke="{OUT}" stroke-width="2" opacity=".5" fill="none"/>'
            f'<path d="M182 156 Q188 190 186 236" stroke="#fff" stroke-width="3" opacity=".35" fill="none"/>')
    if spec.get("tabard"):
        td = "M168 146 C180 138 220 138 232 146 L238 250 L228 250 L228 420 L172 420 L172 250 L162 250 Z"
        out += f'<path d="{td}" {fillsw(s, pat)}/>'
        if pat:
            out += f'<path d="{td}" fill="url(#pat)"/>'
        out += (f'<path d="M172 250 L200 268 L228 250" stroke="{OUT}" stroke-width="2.4" fill="none"/>'
                f'<path d="M200 268 L200 420" stroke="{OUT}" stroke-width="2.4" opacity=".5"/>')
    return out


def pauldrons(m, s):
    p = (f'<ellipse cx="156" cy="154" rx="27" ry="21" {fillsw(STEEL, None)}/>'
         f'<path d="M138 150 Q156 164 174 150 M140 162 Q156 174 172 162" stroke="{OUT}" stroke-width="2" '
         f'opacity=".5" fill="none"/>')
    return p + mir(p)


def trunk_hose(s, pat):
    out = ""
    for cx in (178, 222):
        d = f"M{cx - 30} 258 q30 -8 60 0 q6 34 -6 62 q-24 8 -48 0 q-12 -28 -6 -62 Z"
        out += f'<path d="{d}" {fillsw(s, pat)}/>'
        if pat:
            out += f'<path d="{d}" fill="url(#pat)"/>'
        out += (f'<path d="M{cx} 254 v64 M{cx - 16} 276 q16 6 32 0 M{cx - 16} 296 q16 6 32 0" '
                f'stroke="{OUT}" stroke-width="2" opacity=".45" fill="none"/>')
    # lower legs in hose
    for side in ("L", "R"):
        leg = (f'<path d="M172 318 L198 318 L196 402 L194 446 L172 446 L170 402 Z" {fillsw(mix(s, "#ffffff", .0), None)}/>'
               f'<path d="M168 438 L196 438 Q192 456 154 460 Q162 450 168 438 Z" {fillsw(LEATHER, None)}/>')
        out += leg if side == "L" else mir(leg)
    return out


# ---------------------------------------------------------------- assembly
def build_svg(spec):
    tpl = spec.get("tpl", "gown")
    m = PAL[spec["m"]]
    s = PAL[spec["s"]]
    a = PAL[spec["a"]]
    pat = spec.get("p", None)
    pat_cols = (m, a)
    if pat == "ermine":
        pat_cols = ("#f6efdd", "#2a221d")
    elif pat in ("fleur", "star", "dot", "floral", "lozenge"):
        pat_cols = (m, a)
    defs = pattern_def(pat, pat_cols[0], pat_cols[1]) + mail_def()

    back = background(a)

    # --- props behind the figure
    for x in spec.get("x", []):
        if x in BACK_PROPS and x in EXTRAS:
            back += EXTRAS[x](a)

    # --- headwear behind
    hk = spec.get("h", "none")
    hc = PAL[spec["hc"]] if spec.get("hc") else None
    if hc is None:
        if hk in ("veil", "wimple", "coif"):
            hc = "#f3ebd8"
        elif hk in ("hennin", "horned", "chaperon", "hood", "cowl", "turban", "flatcap",
                    "feathercap", "frenchhood", "boxhat", "furhat", "papercrown"):
            hc = a
        else:
            hc = GOLD
    hb, hf = headwear(hk, hc, spec)
    back += hb

    body = ""
    hood_ring = ""

    # --- cloak behind
    cloak = spec.get("cloak")
    if cloak in ("open", "fur", "hooded"):
        cc = PAL[spec.get("cc", spec["s"])]
        body += (f'<path d="M200 44 C150 60 118 130 108 240 C100 330 96 400 94 452 L306 452 '
                 f'C304 400 300 330 292 240 C282 130 250 60 200 44 Z" {fillsw(cc, None)}/>')
    # --- hair behind
    hair = spec.get("hair", "long")
    if hk not in ("hood", "cowl", "mailcoif", "veil", "wimple", "hennin", "horned", "chaperon",
                  "turban", "frenchhood", "boxhat", "coif", "caul", "greathelm", "bascinet", "sallet",
                  "kettle", "mask", "furhat", "flatcap", "feathercap",
                  "kokoshnik", "kika", "soroka", "klobuk", "sholom"):
        if hair == "long":
            body += (f'<path d="M200 60 C160 60 150 96 152 142 C154 170 160 184 172 190 L228 190 '
                     f'C240 184 246 170 248 142 C250 96 240 60 200 60 Z" fill="{HAIR}" stroke="{OUT}" stroke-width="2.4"/>')
        elif hair == "braids":
            body += (f'<path d="M200 60 C164 60 152 96 154 136 L246 136 C248 96 236 60 200 60 Z" '
                     f'fill="{HAIR}" stroke="{OUT}" stroke-width="2.4"/>')
        elif hair == "bun":
            body += (f'<circle cx="200" cy="70" r="20" fill="{HAIR}" stroke="{OUT}" stroke-width="2.4"/>'
                     f'<path d="M170 96 C168 66 232 66 230 96 Z" fill="{HAIR}" stroke="{OUT}" stroke-width="2.4"/>')
        elif hair == "short":
            body += (f'<path d="M170 106 C166 66 234 66 230 106 C222 84 178 84 170 106 Z" fill="{HAIR}" '
                     f'stroke="{OUT}" stroke-width="2.4"/>')

    # --- garment body
    if tpl == "armor":
        body += armor_pieces(spec, m, s, a, pat)
        sl_kind = "mail"
        body += arms(dict(spec, sleeve=sl_kind), STEEL_D, s, a, None)
        body += pauldrons(m, s)
        if spec.get("tabard"):
            # redraw the tabard over the arms
            td = "M168 146 C180 138 220 138 232 146 L238 250 L228 250 L228 420 L172 420 L172 250 L162 250 Z"
            body += f'<path d="{td}" {fillsw(s, pat)}/>'
            if pat:
                body += f'<path d="{td}" fill="url(#pat)"/>'
    elif tpl == "mailshirt":
        body += legs(PAL[spec.get("hose", spec["s"])], boots=spec.get("boots", True))
        sd = skirt_path(spec.get("skirt", "aline"))
        body += f'<path d="{sd}" fill="{STEEL}" stroke="{OUT}" stroke-width="2.6" stroke-linejoin="round"/>'
        body += f'<path d="{sd}" fill="url(#mail)" stroke="none"/>'
        td = torso_path("gown")
        body += f'<path d="{td}" fill="{STEEL}" stroke="{OUT}" stroke-width="2.6" stroke-linejoin="round"/>'
        body += f'<path d="{td}" fill="url(#mail)" stroke="none"/>'
        body += arms(dict(spec, sleeve="mail"), STEEL_D, s, a, None)
        body += neckline(spec, m, s)
        body += bodice_detail(spec, m, a)
    elif tpl == "doublet":
        body += trunk_hose(s, pat if spec.get("legs_pat", False) else None)
        body += torso(spec, m, pat)
        body += arms(spec, m, s, a, pat)
        body += neckline(spec, m, s)
        body += bodice_detail(spec, m, a)
    else:
        # gown / houppelande / kirtle / tunic / robe / tabard
        show_legs = tpl in ("tunic", "tabard")
        if show_legs:
            body += legs(PAL[spec.get("hose", spec["s"])], boots=spec.get("boots", True))
        else:
            body += hem_shoes()
        if tpl == "tabard":
            td = "M168 146 C180 138 220 138 232 146 L236 240 L248 380 L228 380 L228 244 L172 244 L172 380 L152 380 L164 240 Z"
            body += f'<path d="{td}" {fillsw(m, pat)}/>'
            if pat:
                body += f'<path d="{td}" fill="url(#pat)"/>'
            body += f'<path d="M200 148 L200 244" stroke="{OUT}" stroke-width="2.2" opacity=".5"/>'
        else:
            body += skirt(spec, m, s, pat)
            body += torso(spec, m, pat)
        body += arms(spec, m, s, a, pat)
        body += neckline(spec, m, s)
        body += bodice_detail(spec, m, a)

    # --- cloak front panels
    if cloak in ("open", "fur", "hooded"):
        cc = PAL[spec.get("cc", spec["s"])]
        panel = (f'<path d="M164 146 C140 220 124 340 118 452 L156 452 C158 350 168 250 182 160 Z" '
                 f'{fillsw(cc, None)}/>')
        body += panel + mir(panel)
        if cloak == "fur":
            trim = (f'<path d="M164 146 C140 220 124 340 118 452 L130 452 C136 340 152 222 176 152 Z" '
                    f'{fillsw(FUR, None)}/>')
            body += trim + mir(trim)
        if cloak == "hooded":
            # hood ring is drawn after the head so the face stays visible inside it
            hood_ring = (f'<path fill-rule="evenodd" d="M200 40 C158 44 136 84 140 130 C142 154 160 168 200 170 '
                         f'C240 168 258 154 260 130 C264 84 242 44 200 40 Z '
                         f'M178 106 C178 76 222 76 222 106 C222 132 211 146 200 148 C189 146 178 132 178 106 Z" '
                         f'{fillsw(cc, None)}/>'
                         f'<path d="M178 106 C178 76 222 76 222 106" fill="none" stroke="{OUT}" stroke-width="2.4"/>')

    # --- neck, head, hair front
    head = f'<rect x="188" y="118" width="24" height="34" rx="8" fill="{SKIN}" stroke="{OUT}" stroke-width="2.4"/>'
    head += face()
    if hk not in ("hood", "cowl", "mailcoif", "greathelm", "bascinet", "sallet", "kettle",
                  "mask", "veil", "wimple", "hennin", "horned", "coif", "caul", "chaperon",
                  "turban", "frenchhood", "boxhat", "furhat", "klobuk", "sholom"):
        if hair == "long":
            head += (f'<path d="M172 92 C176 66 224 66 228 92 C216 78 184 78 172 92 Z" fill="{HAIR}" '
                     f'stroke="{OUT}" stroke-width="2.2"/>')
        elif hair == "braids":
            br = (f'<path d="M170 120 C158 148 162 184 170 212 C180 218 190 210 184 196 '
                  f'C176 174 178 146 184 126 Z" fill="{HAIR}" stroke="{OUT}" stroke-width="2.4"/>'
                  f'<path d="M164 206 q12 6 22 0" stroke="{a}" stroke-width="5" fill="none"/>')
            head += br + mir(br)
        elif hair == "short":
            head += (f'<path d="M170 96 C168 64 232 64 230 96 C220 78 180 78 170 96 Z" fill="{HAIR}" '
                     f'stroke="{OUT}" stroke-width="2.2"/>')
        elif hair == "bun":
            head += (f'<path d="M172 92 C176 68 224 68 228 92 C214 80 186 80 172 92 Z" fill="{HAIR}" '
                     f'stroke="{OUT}" stroke-width="2.2"/>')
    body += head
    body += hf
    body += hood_ring

    # --- front props
    props = spec.get("x", [])
    if "shield" in props:
        body += shield(c=PAL[spec["s"]], c2=a, pat=bool(pat))
    if "belt" in props:
        body += belt(220 if tpl not in ("robe", "armor") else 228, a)
    for x in props:
        if x in FRONT_PROPS:
            continue
        if x == "shield":
            continue
        if x in EXTRAS and x not in BACK_PROPS:
            if x == "apron":
                body += EXTRAS[x](a)
            elif x == "fur":
                body += fur_collar(PAL[spec["furc"]]) if spec.get("furc") else fur_collar()
            else:
                body += EXTRAS[x](a)

    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 500" width="400" height="500">'
            f'<defs>{defs}</defs>{back}{body}</svg>')


if __name__ == "__main__":
    svg = build_svg({"tpl": "gown", "m": "Burgundy", "s": "Ivory", "a": "Gold", "p": "fleur",
                     "h": "caul", "x": ["belt", "book", "fur"], "sleeve": "hanging",
                     "skirt": "wide", "train": True})
    print(svg[:400])

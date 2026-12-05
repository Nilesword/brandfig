# Guide covers: one idea per guide, drawn for it, on one ground. Run from the repo root, then look at every cover.
#   PYTHONUTF8=1 python notes/covers.py
# Writes img/covers/<slug>.webp (1200x1200, 1:1) and .jpg (1200x630 share image). Rules: notes/GUIDE-COVERS.md. Needs Chrome and Pillow.
import os, re, subprocess, tempfile, math
from PIL import Image
W = H = 1200
GROUND, BLUE, WHITE, INK, PINK, LIME = '#1c1c20', '#133fff', '#ffffff', '#0d0d0d', '#ff2d78', '#b8fa4e'
FIT = .8                                               # breathing space around every cover
S1, S2, S3 = '#26262b', '#32323a', '#4a4a54'          # shapes that stay in the background
CHROME = 'C:/Program Files/Google/Chrome/Application/chrome.exe'
logo = open('img/articles/et-logo.svg', encoding='utf-8').read()
paths = re.findall(r'<path (?:[^>]*? )?d="([^"]+)"', logo)
MARK = paths[0]                                        # 0..134 x 0..122

def mark(cx, cy, h, fill, extra=''):
    k = h / 122
    return f'<path transform="translate({cx-67.2*k:.1f} {cy-61*k:.1f}) scale({k:.4f})" d="{MARK}" fill="{fill}" {extra}/>'
def full(cx, cy, w, fill):
    k = w / 745
    return f'<g transform="translate({cx-w/2:.1f} {cy-61*k:.1f}) scale({k:.4f})" fill="{fill}">' + ''.join(f'<path d="{p}"/>' for p in paths) + '</g>'
def rect(x, y, w, h, fill, r=0, extra=''):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r}" fill="{fill}" {extra}/>'
def text(x, y, s, size, fill=WHITE, weight=600, anchor='start'):
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">{s}</text>'
def cursor(x, y, k=3.2):                               # Lucide mouse-pointer-2
    return f'<path transform="translate({x-4*k} {y-4*k}) scale({k})" d="M4.037 4.688a.495.495 0 0 1 .651-.651l16 6.5a.5.5 0 0 1-.063.947l-6.124 1.58a2 2 0 0 0-1.438 1.435l-1.579 6.126a.5.5 0 0 1-.947.063z" fill="{WHITE}" stroke="{INK}" stroke-width="1.2" stroke-linejoin="round"/>'
def check(cx, cy, r):                                  # Lucide check
    k = r / 15
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{BLUE}"/><path transform="translate({cx-12*k} {cy-11.5*k}) scale({k})" d="M20 6 9 17l-5-5" stroke="{WHITE}" stroke-width="2.6" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
def selection(x, y, w, h):
    o = rect(x, y, w, h, 'none', 0, f'stroke="{BLUE}" stroke-width="4"')
    for X in (x, x+w):
        for Y in (y, y+h):
            o += rect(X-9, Y-9, 18, 18, WHITE, 0, f'stroke="{BLUE}" stroke-width="4"')
    return o

def export():
    # the same mark six times, each drawn as its format: vectors keep their outline, pixels step
    ORANGE, CREAM = '#ff5c28', '#fff1e6'
    q, R, gx, gy = 75, 150, 120, 70                     # clover of four circles, radius q
    inside = lambda a, b: abs(a) <= q and abs(b) <= q or any((a-u*q)**2+(b-v*q)**2 <= q*q for u in (-1, 1) for v in (-1, 1))
    x0, y0, o = 600-R-gx/2, 600-2*R-gy, ''
    for i, n in enumerate(('AI', 'EPS', 'SVG', 'PDF', 'PNG', 'JPG')):
        x, y = x0+(i % 2)*(2*R+gx), y0+(i//2)*(2*R+gy)
        d = f'M{x} {y-q}A{q} {q} 0 1 1 {x+q} {y}A{q} {q} 0 1 1 {x} {y+q}A{q} {q} 0 1 1 {x-q} {y}A{q} {q} 0 1 1 {x} {y-q}z'
        fg = CREAM
        if n in ('AI', 'SVG'):
            o += f'<path d="{d}" stroke="{ORANGE}" stroke-width="5"/>'
            for u in (-1, 1):
                for v in (-1, 1):
                    for ax, ay, hx, hy in ((u*q, v*R, 1, 0), (u*R, v*q, 0, 1)):
                        if n == 'AI':
                            h = q*.5523
                            o += f'<path d="M{x+ax-hx*h} {y+ay-hy*h}L{x+ax+hx*h} {y+ay+hy*h}" stroke="{CREAM}" stroke-width="3"/>' + ''.join(f'<circle cx="{x+ax+t*hx*h}" cy="{y+ay+t*hy*h}" r="6" fill="{CREAM}"/>' for t in (-1, 1))
                        o += rect(x+ax-9, y+ay-9, 18, 18, CREAM, 0, f'stroke="{ORANGE}" stroke-width="4"')
            fg = ORANGE
        elif n in ('PNG', 'JPG'):
            c = R/9
            if n == 'JPG': o += rect(x-R, y-R, 2*R, 2*R, CREAM)
            o += ''.join(rect(x-R+a*c, y-R+b*c, c+.5, c+.5, ORANGE) for a in range(18) for b in range(18) if inside(-R+(a+.5)*c, -R+(b+.5)*c))
        else:
            o += f'<path d="{d}" fill="{ORANGE if n == "EPS" else CREAM}"/>'
            if n == 'PDF': fg = ORANGE
        o += text(x, y+17, n, 48, fg, 600, 'middle')
    return o

def construction():
    # left half: what it is built from. right half: the mark
    k = 6
    cx, cy = 600, 620
    ox, oy = cx-67.2*k, cy-61*k
    P = lambda x, y: (ox+x*1.4*k, oy+y*1.4*k)
    o = f'<clipPath id="l"><rect width="{cx}" height="{H}"/></clipPath><clipPath id="r"><rect x="{cx}" width="{W}" height="{H}"/></clipPath>'
    o += f'<g clip-path="url(#r)">{mark(cx, cy, 122*k, WHITE)}</g><g clip-path="url(#l)">' + mark(cx, cy, 122*k, S1, f'stroke="{WHITE}" stroke-width="{4/k:.2f}"')
    def line(a, b, e):
        (x1, y1), (x2, y2) = P(*a), P(*b)
        L = math.hypot(x2-x1, y2-y1)
        u, v = (x2-x1)/L, (y2-y1)/L
        return f'<path d="M{x1-u*e:.1f} {y1-v*e:.1f}L{x2+u*e:.1f} {y2+v*e:.1f}" stroke="{PINK}" stroke-width="3"/>'
    for x in (36.353, 39.942):
        o += line((x, 0), (x, 86), 70)
    o += line((0, 0), (48, 0), 100) + line((0, 41.72), (48, 41.72), 100)
    o += line((1.895, 65.842), (26.113, 49.956), 150) + line((14.59, 86.302), (36.353, 72.015), 150) + line((.602, 71.503), (8.703, 84.964), 90)
    for x, y, r in ((28.15, 38.6, 8.2), (47.998, 49.6, 7.9)):
        X, Y = P(x, y)
        o += f'<circle cx="{X:.1f}" cy="{Y:.1f}" r="{r*1.4*k:.1f}" fill="none" stroke="{PINK}" stroke-width="2.5"/>'
    for p in ((36.353, 4.183), (40.538, 0), (36.353, 38.708), (26.113, 49.956), (1.895, 65.842), (.602, 71.503), (8.703, 84.964), (14.59, 86.302), (36.353, 72.015), (39.942, 65.368), (39.942, 49.547)):
        X, Y = P(*p)
        o += rect(X-8, Y-8, 16, 16, GROUND, 0, f'stroke="{PINK}" stroke-width="3.5"')
    return o + '</g>' + f'<path d="M{cx} 130V{H-110}" stroke="{BLUE}" stroke-width="6"/>' + cursor(cx+10, 950, 4.6)

def package():
    # a node graph: one logo, its versions, its files. One path is lit
    MINT, NODE, LINE, o = '#5fe3b3', '#2a2a30', '#45454f', ''
    def pin(cx, cy, r, f):                              # sample mark: a four-blade pinwheel of quarter discs
        return ''.join(f'<path transform="rotate({k*90} {cx} {cy})" d="M{cx} {cy}V{cy-r}A{r} {r} 0 0 1 {cx+r} {cy}z" fill="{f}" stroke="none"/>' if k % 2 == 0 else
                       f'<path transform="rotate({k*90} {cx} {cy})" d="M{cx+r} {cy-r}V{cy}H{cx}A{r} {r} 0 0 1 {cx+r} {cy-r}z" fill="{f}"/>' for k in range(4))
    root = (85, 470, 260, 260)
    vers = [(475, 200+i*290, 260, 220) for i in range(3)]
    files = [(885, 96+i*174, 230, 138, n) for i, n in enumerate(('AI', 'EPS', 'SVG', 'PDF', 'PNG', 'JPG'))]
    mid = lambda n: n[1]+n[3]/2
    def wire(x1, y1, x2, y2, lit=False):
        d = (x2-x1)*.5
        return f'<path d="M{x1} {y1}C{x1+d} {y1} {x2-d} {y2} {x2} {y2}" stroke="{MINT if lit else LINE}" stroke-width="{7 if lit else 4}"/>'
    def port(x, y, lit=False): return f'<circle cx="{x}" cy="{y}" r="13" fill="{MINT if lit else "#8b8b96"}" stroke="{GROUND}" stroke-width="6"/>'
    V, F = 1, 2                                         # the lit path: full logo, SVG
    lit = ''
    for i, v in enumerate(vers):
        w = wire(root[0]+root[2], 600, v[0], mid(v), i == V)
        if i == V: lit += w
        else: o += w
        for j, f in enumerate(files if i == V else ()):  # only the chosen version, or the lines tangle
            w = wire(v[0]+v[2], mid(v), f[0], mid(f), i == V and j == F)
            if i == V and j == F: lit += w
            else: o += w
    o += lit + rect(*root, MINT, 30) + pin(215, 600, 84, INK)
    for i, v in enumerate(vers):
        on = i == V
        cx, cy, fg = v[0]+v[2]/2, mid(v), INK if on else WHITE
        o += rect(*v, MINT if on else NODE, 26)
        if i == 0: o += pin(cx, cy, 66, fg)
        if i == 1: o += pin(cx, cy-38, 42, fg) + text(cx, cy+74, 'Kora', 58, fg, 600, 'middle')
        if i == 2: o += text(cx, cy+25, 'Kora', 76, fg, 600, 'middle')
    for j, f in enumerate(files):
        on = j == F
        o += rect(*f[:4], MINT if on else NODE, 24) + text(f[0]+f[2]/2, mid(f)+20, f[4], 56, INK if on else WHITE, 600, 'middle')
    o += port(root[0]+root[2], 600, True)
    for i, v in enumerate(vers): o += port(v[0], mid(v), i == V) + (port(v[0]+v[2], mid(v), True) if i == V else '')
    for j, f in enumerate(files): o += port(f[0], mid(f), j == F)
    return o

def clear():
    # a crowded page that keeps its distance
    o = ''
    c, g = 124, 16
    for j in range(-2, 11):
        for i in range(-2, 11):
            if not (1 <= i <= 7 and 3 <= j <= 5):
                o += rect(-22+i*(c+g), -22+j*(c+g), c, c, S2 if (i*5+j*3) % 7 in (0, 3) else S1, 12)
    lw = 660                                            # the unit is the cap height
    u, lh = lw*67.2/745, lw*122/745
    zx, zy, zw, zh = 600-lw/2-u, 600-lh/2-u, lw+2*u, lh+2*u
    o += rect(zx, zy, zw, zh, 'none', 0, f'stroke="{BLUE}" stroke-width="5" stroke-dasharray="14 10"')
    for X in (zx, zx+zw-u):
        for Y in (zy, zy+zh-u):
            o += rect(X, Y, u, u, BLUE) + text(X+u/2, Y+u/2+9, 'x', 30, WHITE, 500, 'middle')
    return o + full(600, 600, lw, WHITE)

def guidelines():
    # the checklist itself: some done, one being ticked, one to go
    LILAC, NODE, RING, o = '#b9a5ff', '#2a2a30', '#5a5a66', ''
    w, h, g = 1000, 164, 26
    x0, y0 = 600-w/2, 600-(5*h+4*g)/2
    def tick(cx, cy, r, bg, fg):
        k = r/15
        return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{bg}"/><path transform="translate({cx-12*k} {cy-11.5*k}) scale({k})" d="M20 6 9 17l-5-5" stroke="{fg}" stroke-width="2.6" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    for i, n in enumerate(('Logo', 'Clear space', 'Colour', 'Type', 'Examples')):
        y, on = y0+i*(h+g), i == 3
        m, e, fg = y+h/2, x0+w-56, INK if on else WHITE
        o += rect(x0, y, w, h, LILAC if on else NODE, 30)
        if i < 4: o += tick(x0+88, m, 34, INK if on else LILAC, LILAC if on else INK)
        else: o += f'<circle cx="{x0+88}" cy="{m}" r="31" stroke="{RING}" stroke-width="6"/>'
        o += text(x0+164, m+23, n, 66, fg if i < 4 else '#9a9aa6')
        if i == 0: o += f'<path d="M{e-92} {m-46}h46a46 46 0 0 1 0 92h-46z" fill="{LILAC}"/><circle cx="{e-23}" cy="{m-23}" r="23" fill="{WHITE}"/>'
        if i == 1: o += rect(e-128, m-46, 128, 92, 'none', 0, f'stroke="{LILAC}" stroke-width="4" stroke-dasharray="11 8"') + rect(e-92, m-16, 56, 32, LILAC, 16)
        if i == 2: o += ''.join(f'<circle cx="{e-38-j*88}" cy="{m}" r="38" fill="{c}"/>' for j, c in enumerate((WHITE, LILAC, '#6d55d6')))
        if i == 3: o += text(e, m+36, 'Aa', 104, INK, 600, 'end')
        if i == 4: o += ''.join(rect(e-74-j*88, m-46, 74, 92, RING, 12) for j in range(3))
    return o + cursor(x0+92, y0+3*(h+g)+h/2+40, 4.2)

def presentation():
    # the deck as a flow: the brief, three concepts shown the same way, one chosen
    SKY, NODE, LINE, o = '#7cc4ff', '#2a2a30', '#45454f', ''
    def wire(x1, y1, x2, y2, lit=False):
        d = (x2-x1)*.5
        return f'<path d="M{x1} {y1}C{x1+d} {y1} {x2-d} {y2} {x2} {y2}" stroke="{SKY if lit else LINE}" stroke-width="{7 if lit else 4}"/>'
    def glyph(k, cx, cy, r, f):                         # three sample marks: circle, square, triangle
        if k == 0: return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{f}"/>'
        if k == 1: return rect(cx-r*.88, cy-r*.88, r*1.76, r*1.76, f, r*.3)
        return f'<path d="M{cx} {cy-r}L{cx+r*1.05} {cy+r*.8}H{cx-r*1.05}z" fill="{f}" stroke="{f}" stroke-width="{r*.3}" stroke-linejoin="round"/>'
    brief = (70, 470, 250, 260)
    cons = [(430, 150+i*320, 340, 260) for i in range(3)]
    pick = (880, 470, 250, 260)
    mid = lambda n: n[1]+n[3]/2
    L = 1
    for i, c in enumerate(cons):
        o += wire(brief[0]+brief[2], 600, c[0], mid(c), i == L) + wire(c[0]+c[2], mid(c), pick[0], 600, i == L)
    o += rect(*brief, NODE, 28) + ''.join(rect(110, 556+j*40, (150, 170, 110, 140)[j], 18, '#5a5a66', 9) for j in range(4))
    o += text(110, 530, 'Brief', 44, WHITE)
    for i, c in enumerate(cons):
        on = i == L
        o += rect(*c, SKY if on else NODE, 28)
        for j in range(3):                              # the same pages for every concept
            o += rect(c[0]+30+j*96, c[1]+c[3]-74, 82, 46, (INK if on else '#3c3c45'), 10)
        o += glyph(i, c[0]+c[2]/2, c[1]+96, 58, INK if on else WHITE)
    o += rect(*pick, SKY, 28) + glyph(1, 1005, 560, 54, INK) + text(1005, 690, 'Chosen', 46, INK, 600, 'middle')
    return o + f'<circle cx="{brief[0]+brief[2]}" cy="600" r="13" fill="{SKY}" stroke="{GROUND}" stroke-width="6"/><circle cx="{pick[0]}" cy="600" r="13" fill="{SKY}" stroke="{GROUND}" stroke-width="6"/>'

def bento():
    # one frame split into tiles, each labelled with what it shows
    SUN, NODE, o = '#ffd23f', '#2a2a30', ''
    x0, y0, g = 120, 170, 24
    W2, H2 = 960, 860
    c, r = (W2-2*g)/3, (H2-3*g)/4
    tiles = [(0, 0, 2, 2, 'Logo'), (2, 0, 1, 1, 'Colours'), (2, 1, 1, 1, 'Type'), (0, 2, 1, 2, 'Construction'), (1, 2, 1, 1, 'Icon'), (2, 2, 1, 2, 'Image'), (1, 3, 1, 1, 'Pattern')]
    for i, j, w, h, n in tiles:
        x, y, tw, th = x0+i*(c+g), y0+j*(r+g), w*c+(w-1)*g, h*r+(h-1)*g
        on = n == 'Logo'
        o += rect(x, y, tw, th, SUN if on else NODE, 26) + text(x+30, y+56, n, 38, INK if on else '#a6a6b0', 600)
        cx, cy = x+tw/2, y+th/2+20
        f = INK if on else '#5a5a66'
        if n == 'Logo': o += f'<circle cx="{cx-70}" cy="{cy}" r="96" fill="{INK}"/><circle cx="{cx+70}" cy="{cy}" r="96" fill="none" stroke="{INK}" stroke-width="26"/>'
        if n == 'Colours': o += ''.join(f'<circle cx="{x+60+k*62}" cy="{cy+12}" r="26" fill="{q}"/>' for k, q in enumerate((SUN, WHITE, '#5a5a66', INK)))
        if n == 'Type': o += text(x+30, cy+50, 'Aa', 96, WHITE, 600)
        if n == 'Construction': o += f'<circle cx="{cx}" cy="{cy}" r="88" stroke="{f}" stroke-width="4"/><path d="M{x+20} {cy}H{x+tw-20}M{cx} {y+90}V{y+th-30}" stroke="{f}" stroke-width="4"/>'
        if n == 'Icon': o += rect(cx-46, cy-26, 92, 92, '#5a5a66', 22)
        if n == 'Image': o += f'<path d="M{x+30} {y+th-40}l80-110 52 62 36-40 76 88z" fill="#5a5a66"/><circle cx="{x+tw-70}" cy="{cy-60}" r="24" fill="#5a5a66"/>'
        if n == 'Pattern': o += ''.join(f'<circle cx="{x+50+k*50}" cy="{cy+18}" r="14" fill="#5a5a66"/>' for k in range(5))
    return o + rect(x0-14, y0-14, W2+28, H2+28, 'none', 34, f'stroke="{SUN}" stroke-width="4" stroke-dasharray="14 10"')

def label(cx, cy, s, size, bg, fg, padx=24, h=None):
    # a pill sized to its text, the text centred on both axes (measured with Geist SemiBold)
    from PIL import ImageFont
    f = ImageFont.truetype('fonts/geist-600.woff2', size)
    w = f.getlength(s)+2*padx
    h = h or round(size*1.8)
    top, bottom = f.getbbox('H')[1], f.getbbox('H')[3]
    return rect(cx-w/2, cy-h/2, w, h, bg, h/2) + text(cx, cy+(bottom-top)/2, s, size, fg, 600, 'middle'), w

def brandbook():
    # one page, set up: margins, columns, a heading, the footer and its page number, each labelled
    CORAL, PAGE, o = '#ff8fa3', '#f4f1ec', ''
    w, h, m = 1000, 560, 56
    x, y = 600-w/2, 600-h/2+10
    o += rect(x+32, y-40, w, h, '#3a3a42', 20) + rect(x+16, y-20, w, h, '#55555f', 20) + rect(x, y, w, h, PAGE, 20)
    g = 16
    cw = (w-2*m-11*g)/12
    col = lambda k: x+m+k*(cw+g)
    o += ''.join(rect(col(k), y+m, cw, h-2*m, CORAL, 4, 'opacity=".16"') for k in range(12))
    o += rect(x+m, y+m, w-2*m, h-2*m, 'none', 0, f'stroke="{CORAL}" stroke-width="3" stroke-dasharray="10 8"')
    o += text(x+m+24, y+m+84, 'Colour', 62, INK, 600)
    sw = (w-2*m-48-3*16)/4
    o += ''.join(rect(x+m+24+k*(sw+16), y+m+124, sw, 200, q, 14) for k, q in enumerate((CORAL, INK, '#c9c4bb', '#ffffff')))
    fy = y+h-m-44                                       # footer line: brand name left, page number right, inside the margin
    o += rect(x+m+24, fy-7, 150, 14, '#c9c4bb', 7) + text(x+w-m-24, fy+11, '12', 30, INK, 600, 'end')
    LH, top, bot = 56, y-150, y+h+130
    def tag(tx, ty, s, row):                            # vertical leader from the pill's middle to a dot on the element
        cy = top if row == 'top' else bot
        pill, pw = label(tx, cy, s, 30, CORAL, INK)
        edge = cy+LH/2 if row == 'top' else cy-LH/2
        return f'<path d="M{tx} {edge}V{ty}" stroke="{CORAL}" stroke-width="3"/><circle cx="{tx}" cy="{ty}" r="9" fill="{CORAL}" stroke="{PAGE}" stroke-width="4"/>' + pill
    o += tag(x+m, y+m, 'Margins', 'top') + tag(col(8)+cw/2, y+m, 'Columns', 'top')
    o += tag(x+m+99, fy+7, 'Footer', 'bottom') + tag(x+w-m-43, fy+30, 'Page number', 'bottom')
    return o

def lockup():
    # a horizontal lockup, measured: the mark against the cap height, the gap as one unit
    from PIL import ImageFont
    VIO, o = '#c4a6ff', ''
    size = 190
    f = ImageFont.truetype('fonts/geist-600.woff2', size)
    ct, cb = f.getbbox('H')[1], f.getbbox('H')[3]
    cap = cb-ct
    tw = f.getlength('Halo')
    mh = round(cap*1.6)
    u = round(cap*.45)
    total = mh+u+tw
    mx, cy = 600-total/2, 560
    tx = mx+mh+u
    base = cy+cap/2                                     # type baseline; caps centred on the mark
    o += rect(mx, cy-mh/2, mh, mh, WHITE, mh*.3) + f'<circle cx="{mx+mh/2}" cy="{cy}" r="{mh*.22}" fill="{GROUND}"/>'
    o += text(tx, base, 'Halo', size, WHITE, 600)
    dim = lambda d: f'<path d="{d}" stroke="{VIO}" stroke-width="3"/>'
    # mark height, on the left
    lx = mx-50
    o += dim(f'M{lx} {cy-mh/2}V{cy+mh/2}M{lx-14} {cy-mh/2}H{lx+14}M{lx-14} {cy+mh/2}H{lx+14}')
    # cap height, on the right
    rx = tx+tw+50
    o += dim(f'M{rx} {cy-cap/2}V{cy+cap/2}M{rx-14} {cy-cap/2}H{rx+14}M{rx-14} {cy+cap/2}H{rx+14}')
    o += f'<path d="M{tx} {cy-cap/2}H{rx-18}M{tx} {cy+cap/2}H{rx-18}" stroke="{VIO}" stroke-width="2" stroke-dasharray="8 7" opacity=".7"/>'
    # the gap: one unit square between mark and type
    gy = cy+mh/2+44
    o += rect(mx+mh, gy, u, u, VIO, 4) + f'<path d="M{mx+mh} {cy-mh/2}V{gy}M{tx} {cy-mh/2}V{gy}" stroke="{VIO}" stroke-width="2" stroke-dasharray="8 7" opacity=".7"/>'
    l1 = label(lx, cy-mh/2-60, '1.6 × cap', 30, VIO, INK)[0]
    l2 = label(rx, cy-cap/2-60, 'Cap height', 30, VIO, INK)[0]
    l3 = label(mx+mh+u/2, gy+u+56, 'Gap = 1 unit', 30, VIO, INK)[0]
    o += dim(f'M{lx} {cy-mh/2-32}V{cy-mh/2}') + dim(f'M{rx} {cy-cap/2-32}V{cy-cap/2}') + dim(f'M{mx+mh+u/2} {gy+u}V{gy+u+28}')
    return o + l1 + l2 + l3

def formats():
    # one printed inch: 72 pixels look stepped, 300 stay smooth, a vector has no pixels at all
    TEAL, o = '#5ee6cf', ''
    sz, y0 = 300, 420
    def disc(x, n, fill):
        c = sz/n
        on = [(a, b) for a in range(n) for b in range(n) if ((a+.5)/n-.5)**2+((b+.5)/n-.5)**2 <= .2]
        return rect(x, y0, sz, sz, '#2a2a30', 18) + ''.join(rect(x+a*c, y0+b*c, c+.3, c+.3, fill) for a, b in on)
    xs = (90, 450, 810)
    o += disc(xs[0], 9, TEAL) + disc(xs[1], 36, TEAL)
    o += rect(xs[2], y0, sz, sz, '#2a2a30', 18) + f'<circle cx="{xs[2]+sz/2}" cy="{y0+sz/2}" r="{sz*.447}" fill="{TEAL}"/>'
    for X in (xs[2]+sz/2, xs[2]+sz/2+sz*.447, xs[2]+sz/2-sz*.447):
        pass
    r0 = sz*.447
    for ax, ay in ((0, -1), (1, 0), (0, 1), (-1, 0)):
        o += rect(xs[2]+sz/2+ax*r0-10, y0+sz/2+ay*r0-10, 20, 20, WHITE, 0, f'stroke="{INK}" stroke-width="4"')
    for x, t in zip(xs, ('72 PPI', '300 PPI', 'Vector')):
        o += label(x+sz/2, y0+sz+80, t, 36, TEAL if t == '300 PPI' else '#3a3a44', INK if t == '300 PPI' else WHITE, 28, 64)[0]
    o += f'<path d="M90 {y0-70}H390M90 {y0-86}V{y0-54}M390 {y0-86}V{y0-54}" stroke="{TEAL}" stroke-width="3"/>' + label(240, y0-70, '1 inch', 30, GROUND, TEAL, 16, 44)[0]
    return o

def grids():
    # choose the grid by the shape: a square on a square grid, a triangle on a triangle grid, a ring on a circular grid
    CY, TILE, LINE, o = '#62d8f5', '#26262b', '#3e3e47', ''
    t, g = 350, 30
    x0, y0 = 600-1.5*t-g, 600-(t+100)/2
    u = t/10                                            # one grid step
    for i, n in enumerate(('Square', 'Triangle', 'Circular')):
        x, y = x0+i*(t+g), y0
        cx, cy = x+t/2, y+t/2
        o += f'<clipPath id="t{i}">{rect(x, y, t, t, WHITE, 28)}</clipPath>' + rect(x, y, t, t, TILE, 28)
        start = len(o)
        o += f'<g clip-path="url(#t{i})" stroke="{LINE}" stroke-width="2" fill="none">'
        if n == 'Square':
            o += ''.join(f'<path d="M{x+k*u} {y}V{y+t}M{x} {y+k*u}H{x+t}"/>' for k in range(1, 10))
        if n == 'Triangle':
            h = u*math.sqrt(3)/2
            for k in range(-12, 13):
                o += f'<path d="M{x} {cy+k*h}H{x+t}"/>'
                o += f'<path d="M{cx+k*u-t} {cy+t*math.sqrt(3)}L{cx+k*u+t} {cy-t*math.sqrt(3)}"/><path d="M{cx+k*u-t} {cy-t*math.sqrt(3)}L{cx+k*u+t} {cy+t*math.sqrt(3)}"/>'
        if n == 'Circular':
            o += ''.join(f'<circle cx="{cx}" cy="{cy}" r="{k*u}"/>' for k in range(1, 8))
            o += f'<path d="M{cx} {y}V{y+t}M{x} {cy}H{x+t}"/>'
        o += '</g>'
        lines = o[start:]
        if n == 'Square':                               # 6 x 6 steps, a notch of 2 x 2: a shape the grid explains
            a0, b0 = cx-3*u, cy-3*u
            o += f'<path d="M{a0} {b0}H{a0+6*u}V{b0+4*u}H{a0+4*u}V{b0+6*u}H{a0}z" fill="{CY}"/>'
        if n == 'Triangle':
            h = u*math.sqrt(3)/2
            o += f'<path d="M{cx} {cy-4*h}L{cx+4*u} {cy+4*h}H{cx-4*u}z" fill="{CY}"/>'
        if n == 'Circular':
            o += f'<path d="M{cx} {cy-4*u}a{4*u} {4*u} 0 1 1 0 {8*u}a{4*u} {4*u} 0 1 1 0 {-8*u}zM{cx} {cy-2*u}a{2*u} {2*u} 0 1 0 0 {4*u}a{2*u} {2*u} 0 1 0 0 {-4*u}z" fill="{CY}" fill-rule="evenodd"/>'
        o += lines.replace(f'stroke="{LINE}"', f'stroke="{INK}" stroke-opacity=".22"')
        o += label(cx, y+t+70, n, 34, '#2f2f36', WHITE)[0]
    return o


def scale():
    # the Scale tool: a small logo grows from its corner, strokes and corners growing with it
    GREEN, GHOST, o = '#6ee7a0', '#4a4a54', ''
    def logo(x, y, w, f, dash=False):                   # sample mark: a rounded tile with a ring and a bar, all strokes
        k = w/100
        d = f' stroke-dasharray="{6*k} {5*k}"' if dash else ''
        sw = 7*k
        return (f'<rect x="{x+sw/2}" y="{y+sw/2}" width="{w-sw}" height="{w-sw}" rx="{24*k}" stroke="{f}" stroke-width="{sw}"{d}/>'
                f'<circle cx="{x+50*k}" cy="{y+42*k}" r="{19*k}" stroke="{f}" stroke-width="{sw}"{d}/>'
                f'<path d="M{x+28*k} {y+76*k}H{x+72*k}" stroke="{f}" stroke-width="{sw}" stroke-linecap="round"{d}/>')
    x0, y0, s0 = 90, 120, 150                           # the original, small
    x1, y1, s1 = 330, 330, 600                          # scaled: same proportions, strokes and corners
    k = s1/100
    o += logo(x0, y0, s0, '#8b8b96')
    o += f'<path d="M{x0+s0+16} {y0+s0+16}L{x1-24} {y1-24}" stroke="{GHOST}" stroke-width="3" stroke-dasharray="10 10"/>'
    o += logo(x1, y1, s1, GREEN)
    o += selection(x1, y1, s1, s1)
    o += label(x1+s1/2, y1+s1+52, f'{s1} × {s1}', 28, BLUE, WHITE, 16, 44)[0]
    o += cursor(x1+s1+12, y1+s1+12, 4.4)
    o += rect(x1+s1+46, y1+s1-34, 58, 58, WHITE, 12) + text(x1+s1+75, y1+s1+7, 'K', 34, INK, 600, 'middle')
    def note(ty, s, ax, ay):                            # pill on the right, a straight leader to a dot on the edge
        pill, pw = label(1070, ty, s, 28, '#2f2f36', WHITE)
        return f'<path d="M{1070-pw/2} {ty}H{ax}V{ay}" stroke="{GREEN}" stroke-width="3" fill="none"/><circle cx="{ax}" cy="{ay}" r="9" fill="{GREEN}" stroke="{GROUND}" stroke-width="4"/>' + pill
    # dots sit on the middle of each stroke: the tile's top-right corner arc, and the ring's right side
    sw, rx = 7*k, 24*k
    cxr, cyr = x1+s1-sw/2-rx+(rx-sw/2)*0.7071+sw/2*0.7071, y1+sw/2+rx-(rx-sw/2)*0.7071-sw/2*0.7071
    o += note(y1+20, 'Corners', x1+s1-sw/2-(rx-sw/2)*(1-0.7071), y1+sw/2+(rx-sw/2)*(1-0.7071))
    o += note(y1+42*k, 'Strokes', x1+69*k, y1+42*k)
    return o

COVERS = {'export-logo-files-from-figma': export, 'logo-construction-grid-in-figma': construction, 'client-logo-package': package,
          'logo-clear-space-and-minimum-size': clear, 'what-to-include-in-brand-guidelines': guidelines,
          'how-to-present-logo-concepts': presentation, 'brand-bento-grid-in-figma': bento, 'brand-book-in-figma': brandbook,
          'logo-lockup-in-figma': lockup, 'logo-file-formats': formats, 'which-logo-grid-to-use': grids,
          'scale-logo-in-figma': scale}

if __name__ == '__main__':
    tmp = tempfile.mkdtemp().replace('\\', '/')
    fonts = os.path.abspath('../brandkit-figma-plugin/src/ui/assets/fonts').replace('\\', '/')
    font = ''.join(f"@font-face{{font-family:G;font-weight:{w};src:url('file:///{fonts}/geist-{w}.woff2')}}" for w in (400, 500, 600))
    for slug, f in COVERS.items():
        open(f'{tmp}/c.html', 'w', encoding='utf-8').write(f'<meta charset="utf-8"><style>{font}body{{margin:0}}svg{{display:block;font-family:G}}</style><svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" fill="none">{rect(0, 0, W, H, GROUND)}<g transform="translate({W*(1-FIT)/2} {H*(1-FIT)/2}) scale({FIT})">{f()}</g></svg>')
        subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--allow-file-access-from-files', '--force-device-scale-factor=2', f'--window-size={W},{H+200}', f'--screenshot={tmp}/c.png', f'file:///{tmp}/c.html'], capture_output=True)
        im = Image.open(f'{tmp}/c.png').convert('RGB').crop((0, 0, W*2, H*2)).resize((W, H), Image.LANCZOS)
        im.save(f'img/covers/{slug}.webp', quality=92)
        share = Image.new('RGB', (1200, 630), GROUND)
        share.paste(im.resize((630, 630), Image.LANCZOS), (285, 0))
        share.save(f'img/covers/{slug}.jpg', quality=90)
    print(len(COVERS), 'covers')

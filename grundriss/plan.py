# Grundriss-Generator Wohnung W21b.2 (Haus 21b)
# Erzeugt zwei SVG-Skizzen:
#   skizze_bemasst.svg       – Räume mit Maßen und Flächen
#   einrichtung_entwurf2.svg – Einrichtungsplan Entwurf 2 (IKEA), alle Maße außen, innen keine Beschriftung
#
# Koordinaten in Metern: Ursprung = Innenecke oben links (Bad/Außenwand), x nach rechts (Richtung Terrasse),
# y nach unten (Richtung Küche). Alle Raummaße stehen im Block MASSE – nach dem Aufmaß hier eintragen.
# Möbelpositionen stehen weiter unten als absolute Koordinaten und müssen nach neuen Maßen ggf. nachgezogen werden.
#
# Aufruf:  python3 plan.py   (schreibt die SVGs in den Ordner dieser Datei)

import math, os

# ------------------------------------------------------------------ MASSE (vorläufig, aus Grundriss + Fotos)
MASSE = dict(
    T=0.30,            # Außenwandstärke (Zeichnung)
    W=6.27,            # Innenbreite gesamt: Wand Treppenhaus bis Terrassenwand
    links=2.03,        # Breite Bad / Flur
    innenwand=0.115,   # Wand Bad/Flur zu Schlafen/Wohnen
    schlafen_t=4.00,   # Tiefe Schlafzimmer (Außenwand bis Wand Wohnzimmer)
    wand_sw=0.13,      # Wand Schlafen/Wohnen
    wohnen_t=4.14,     # Tiefe Wohnzimmer
    vorwand=0.21,      # Vorwand Bad (WC/Dusche)
    bad_t=2.52,        # Bad: Vorderkante Vorwand bis Türwand
    wand_bad=0.08,     # Wand Bad/Flur
    flur_t=2.52,       # Flur: Badwand bis Abstellnische
    as_t=0.66,         # Abstellnische (AS-Fläche) Tiefe
    wand_as=0.13,      # Wand Abstellnische/Küche
    # Öffnungen
    eingang_y=3.45, eingang_b=1.00,      # Wohnungstür (Abstand von Nordwand, Breite), Bänder oben
    badtuer_x=1.10, badtuer_b=0.80,      # Badtür (Abstand von Westwand)
    schlaftuer_y=2.95, schlaftuer_b=0.85,
    wohntuer_y=4.30, wohntuer_b=0.85,
    terr=[(1.95, 1.10), (5.20, 1.07), (6.89, 1.17)],   # Terrassentüren an der Ostwand (Beginn, Breite)
    terrasse=(1.62, 2.00, 5.00),                         # Terrasse: Beginn y, Tiefe, Länge
)
M = MASSE
T, W = M['T'], M['W']
H = M['schlafen_t'] + M['wand_sw'] + M['wohnen_t']                       # Innentiefe gesamt
XR = M['links'] + M['innenwand']                                          # Beginn Schlafen/Wohnen
SW = W - XR                                                               # Breite Schlafen/Wohnen
Y_BAD0 = M['vorwand']; Y_BAD1 = Y_BAD0 + M['bad_t']
Y_FLUR0 = Y_BAD1 + M['wand_bad']; Y_AS0 = Y_FLUR0 + M['flur_t']; Y_AS1 = Y_AS0 + M['as_t']
Y_NISCHE = Y_AS1 + M['wand_as']; NISCHE_T = H - Y_NISCHE
Y_WOHN = M['schlafen_t'] + M['wand_sw']

S = 80; OX = 230; OY = 250
X = lambda m: OX + m * S
Y = lambda m: OY + m * S
GIVEN = '#000'; DER = '#1f5fbf'; FUR = '#2a7a3a'; WALL = '#d62020'
EL = '#7a3db8'; WA = '#1f8fd0'
HALO = 'stroke="#fff" stroke-width="4" paint-order="stroke"'

class SVG:
    def __init__(s): s.o = []
    def add(s, t): s.o.append(t)
    def rect(s, x, y, w, h, fill, stroke=None, sw=1.2, extra=''):
        st = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ''
        s.add(f'<rect x="{X(x):.1f}" y="{Y(y):.1f}" width="{w*S:.1f}" height="{h*S:.1f}" fill="{fill}"{st} {extra}/>')
    def line(s, x1, y1, x2, y2, c='#222', w=1, extra=''):
        s.add(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{w}" {extra}/>')
    def mline(s, x1, y1, x2, y2, **k): s.line(X(x1), Y(y1), X(x2), Y(y2), **k)
    def text(s, x, y, t, size=12, anchor='middle', weight='normal', fill='#222', rot=None, style=''):
        tr = f' transform="rotate({rot} {x:.1f} {y:.1f})"' if rot else ''
        s.add(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" font-weight="{weight}" fill="{fill}" font-family="Arial, Helvetica, sans-serif" {style}{tr}>{t}</text>')
    def circle(s, x, y, r, fill, stroke, sw=1.2, extra=''):
        s.add(f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="{r*S:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>')

def fmt(v):
    t = f'{v:.3f}'
    if t.endswith('0'): t = t[:-1]
    return t.replace('.', ',')

def hdim(g, segs, x0, ypos, colors, ext_to=None):
    xs = [x0]
    for s_ in segs: xs.append(xs[-1] + s_)
    g.line(X(xs[0]), ypos, X(xs[-1]), ypos)
    for xv in xs:
        g.line(X(xv), ypos - 6, X(xv), ypos + 6); g.line(X(xv) - 4, ypos + 4, X(xv) + 4, ypos - 4, w=1.6)
        if ext_to is not None: g.line(X(xv), ypos, X(xv), ext_to, c='#999', w=0.6, extra='stroke-dasharray="3,3"')
    for i, s_ in enumerate(segs):
        if s_ < 0.1: continue
        c = colors[i]
        g.text((X(xs[i]) + X(xs[i+1])) / 2, ypos - 6, ('≈ ' if c == DER else '') + fmt(s_), 12, fill=c, style=HALO)

def vdim(g, segs, y0, xpos, colors, side=-1):
    ys = [y0]
    for s_ in segs: ys.append(ys[-1] + s_)
    g.line(xpos, Y(ys[0]), xpos, Y(ys[-1]))
    for yv in ys:
        g.line(xpos - 6, Y(yv), xpos + 6, Y(yv)); g.line(xpos - 4, Y(yv) + 4, xpos + 4, Y(yv) - 4, w=1.6)
    for i, s_ in enumerate(segs):
        if s_ < 0.2 and len(segs) > 2: continue
        c = colors[i]
        g.text(xpos + (-7 if side < 0 else 18), (Y(ys[i]) + Y(ys[i+1])) / 2, ('≈ ' if c == DER else '') + fmt(s_), 12, fill=c, rot=-90, style=HALO)

def door(g, hx, hy, r, a_closed, a_open):
    P = lambda a: (X(hx) + r*S*math.cos(math.radians(a)), Y(hy) + r*S*math.sin(math.radians(a)))
    cx, cy = P(a_closed); ox, oy = P(a_open)
    sw = 1 if (a_open - a_closed) % 360 == 90 else 0
    g.add(f'<path d="M{cx:.1f},{cy:.1f} A{r*S:.1f},{r*S:.1f} 0 0 {sw} {ox:.1f},{oy:.1f}" fill="none" stroke="#666" stroke-width="1" stroke-dasharray="4,3"/>')
    g.add(f'<line x1="{X(hx):.1f}" y1="{Y(hy):.1f}" x2="{ox:.1f}" y2="{oy:.1f}" stroke="#333" stroke-width="2.2"/>')

def base(g):
    """Wände, Räume, Öffnungen, Türen, Terrasse."""
    g.rect(-T, -T, W + 2*T, H + 2*T, WALL)
    for r in [(0, Y_BAD0, M['links'], M['bad_t']),                 # Bad
              (0, Y_FLUR0, M['links'], M['flur_t'] + M['as_t']),   # Flur + Abstellnische
              (XR, 0, SW, M['schlafen_t']),                         # Schlafen
              (XR, Y_WOHN, SW, M['wohnen_t']),                      # Wohnen
              (0, Y_NISCHE, XR, NISCHE_T)]:                         # Küchennische
        g.rect(*r, '#fff')
    g.rect(0, 0, M['links'], M['vorwand'], '#bbb')                 # Vorwand Bad
    # Öffnungen
    for r in [(-T, M['eingang_y'], T, M['eingang_b']), (M['badtuer_x'], Y_BAD1, M['badtuer_b'], M['wand_bad']),
              (M['links'], M['schlaftuer_y'], M['innenwand'], M['schlaftuer_b']),
              (M['links'], M['wohntuer_y'], M['innenwand'], M['wohntuer_b'])] + [(W, a, T, b) for a, b in M['terr']]:
        g.rect(*r, '#fff')
    for a, b in M['terr']:
        g.mline(W + 0.10, a, W + 0.10, a + b, c='#444'); g.mline(W + 0.20, a, W + 0.20, a + b, c='#444')
    g.mline(0, Y_AS0, M['links'], Y_AS0, c='#666', extra='stroke-dasharray="5,4"')
    # Türanschläge (laut Grundriss und Fotos geprüft)
    door(g, 0, M['eingang_y'], M['eingang_b'] - 0.05, 90, 0)                                  # Wohnungstür, Bänder oben
    door(g, M['badtuer_x'], Y_FLUR0, M['badtuer_b'], 0, 90)                                   # Bad -> Flur
    door(g, XR, M['schlaftuer_y'] + M['schlaftuer_b'], M['schlaftuer_b'], 270, 0)             # Schlafen, öffnet ins Zimmer
    door(g, XR, M['wohntuer_y'], M['wohntuer_b'], 90, 0)                                      # Wohnen, öffnet ins Zimmer
    (a1, b1), (a2, b2), (a3, b3) = M['terr']
    door(g, W, a1 + b1, 0.95, 270, 180); door(g, W, a2, 0.95, 90, 180); door(g, W, a3 + b3, 0.95, 270, 180)
    ty, td, tl = M['terrasse']
    g.rect(W + T, ty, td, tl, '#f4efe6', '#555')

def outer_dims(g, furniture=True):
    rooms_v = [M['vorwand'], M['bad_t'], M['wand_bad'], M['flur_t'], M['as_t'], M['wand_as'], NISCHE_T]
    hdim(g, [M['links'], M['innenwand'], SW], 0, Y(-T) - 65, [DER]*3, ext_to=Y(-T))
    hdim(g, [W], 0, Y(-T) - 100, [DER])
    hdim(g, [XR, SW], 0, Y(H + T) + 65, [DER, DER], ext_to=Y(H + T))
    ty, td, tl = M['terrasse']
    hdim(g, [td], W + T, Y(H + T) + 65, [DER])
    vdim(g, [tl], ty, X(W + T + td) + 12, [DER], side=1)
    vdim(g, rooms_v, 0, X(-T) - 120 if furniture else X(-T) - 40, [DER]*7)
    (a1, b1), (a2, b2), (a3, b3) = M['terr']
    doors_v = [a1, b1, M['schlafen_t'] - a1 - b1, M['wand_sw'], a2 - Y_WOHN, b2, a3 - a2 - b2, b3, H - a3 - b3]
    xr = X(W + T + td)
    vdim(g, doors_v, 0, xr + 50, [DER]*9)
    vdim(g, [M['schlafen_t'], M['wand_sw'], M['wohnen_t']], 0, xr + (130 if furniture else 90), [DER]*3)
    vdim(g, [H], 0, xr + (165 if furniture else 125), [DER])

# ------------------------------------------------------------------ Skizze 1: bemaßt mit Raumnamen
def skizze_bemasst():
    g = SVG(); base(g); outer_dims(g, furniture=False)
    def label(cx, cy, name, area, sub=None):
        g.text(X(cx), Y(cy), name, 15, weight='bold'); g.text(X(cx), Y(cy) + 20, area, 14)
        if sub: g.text(X(cx), Y(cy) + 38, sub, 11, fill=DER)
    label(M['links']/2, Y_BAD0 + 0.6, 'BAD', '4,85 m²', f'≈ 1,93 × {fmt(M["bad_t"])}')
    label(M['links']/2, Y_FLUR0 + 0.5, 'FLUR', '5,22 m²', f'≈ {fmt(M["links"])} × {fmt(M["flur_t"])}')
    label(M['links']/2, Y_AS0 + 0.25, 'AS-Fläche', '1,05 m²')
    label(XR + SW/2, 2.0, 'SCHLAFEN', '16,50 m²', f'{fmt(SW)} × {fmt(M["schlafen_t"])}')
    label(XR + SW/2, Y_WOHN + 2.4, 'WOHNEN / KOCHEN', '21,46 m²', f'≈ {fmt(SW)} × {fmt(M["wohnen_t"])} + {fmt(XR)} × {fmt(NISCHE_T)}')
    ty, td, tl = M['terrasse']
    label(W + T + td/2, ty + tl/2, 'TERRASSE', '10,00 m²', 'anger. 2,50 m²')
    return finish(g, 'Haus 21b · Wohnung W21b.2 – Bemaßte Skizze',
                  ['Maße in Metern, Lichtmaße. Blau „≈“ = aus Grundriss/Fotos abgeleitet (±3 cm) – vor Ort nachmessen.',
                   'Flächen lt. Grundriss: Bad 4,85 · Flur 5,22 · AS 1,05 · Schlafen 16,50 · Wohnen/Kochen 21,46 · Terrasse 2,50 (anteilig) = 51,58 m²'])

# ------------------------------------------------------------------ Skizze 2: Einrichtung Entwurf 2
def einrichtung():
    g = SVG(); base(g)
    WD = ('#efe6d8', '#8b6b4a'); BED = ('#e6f0e6', FUR); SOF = ('#f5eddc', '#8a6d3b'); TAB = ('#fbeee0', '#b5651d')
    KIT = ('#eaf1f8', '#3a6f9f'); KX = ('#efeaf8', '#6a4fb3'); DEC = ('#f4efe4', '#b9a98a')
    F = lambda x, y, w, h, c, sw=1.2, extra='': g.rect(x, y, w, h, c[0], c[1], sw, extra)
    def rug(x, y, w, h): F(x, y, w, h, DEC, 1, 'stroke-dasharray="6,4"')
    def plant(x, y, r=0.17):
        g.circle(x, y, r, '#cfe5c8', '#4f8a43')
        for a in range(0, 360, 60):
            g.line(X(x), Y(y), X(x) + r*0.8*S*math.cos(math.radians(a)), Y(y) + r*0.8*S*math.sin(math.radians(a)), c='#4f8a43')
    def lamp(x, y, r=0.14):
        g.circle(x, y, r, '#fff8d6', '#c9a227', 1.4); g.add(f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="3" fill="#c9a227"/>')
    # Teppiche
    rug(3.85, 4.85, 2.40, 1.70); rug(2.70, 0.55, 0.50, 1.50); rug(0.75, 3.55, 1.10, 1.60)
    # Schlafzimmer
    bx = XR + 1.10
    F(bx, 0, 1.70, 2.24, BED); g.rect(bx, 0, 1.70, 0.10, FUR)
    g.rect(bx + 0.10, 0.18, 0.70, 0.40, '#fff', FUR, 1); g.rect(bx + 0.90, 0.18, 0.70, 0.40, '#fff', FUR, 1)
    g.mline(bx, 0.70, bx + 1.70, 0.70, c=FUR)
    kw, kh = 0.76, 1.45; kx = W - kw
    F(kx, 0, kw, kh, BED); g.rect(kx + 0.035, 0.03, 0.69, 1.39, '#fff', FUR, 0.8)
    yy = 0.10
    while yy < 1.40:
        g.mline(kx, yy, kx + 0.035, yy, c=FUR); g.mline(kx + kw - 0.035, yy, kx + kw, yy, c=FUR); yy += 0.09
    F(2.765, 0.02, 0.46, 0.35, WD); lamp(2.995, 0.19, 0.09)                       # HEMNES Ablagetisch
    F(XR, 0.45, 0.48, 1.60, WD); g.mline(XR, 1.25, XR + 0.48, 1.25, c=WD[1], w=0.8)  # MALM 160
    g.rect(XR + 0.025, 1.30, 0.43, 0.70, '#fff', WD[1], 0.8, 'rx="6"')            # Wickelauflage
    wx = 3.05                                                                     # PAX/HASVIK beginnt hinter der offenen Tür
    F(wx, 3.34, 2.00, 0.66, WD); g.mline(wx, 3.40, wx + 1, 3.40, c=WD[1], w=2); g.mline(wx + 1, 3.36, wx + 2, 3.36, c=WD[1], w=2)
    g.rect(5.17, 3.50, 1.05, 0.50, '#fff', WD[1])                                 # MICKE
    g.rect(5.30, 3.60, 0.32, 0.22, '#d9dde2', '#555', 1); g.rect(5.70, 3.86, 0.52, 0.05, '#2b2d30', '#2b2d30', 0.5)
    lamp(5.24, 3.90, 0.06)
    g.rect(5.465, 3.19, 0.46, 0.46, '#e9ecef', '#6c757d', 1.2, 'rx="8"'); g.rect(5.465, 3.12, 0.46, 0.07, '#6c757d')  # ÖRFJÄLL
    # Wohnzimmer
    sx = W - 1.98
    F(sx, Y_WOHN, 1.98, 0.99, SOF); g.rect(sx, Y_WOHN, 1.98, 0.22, '#eadcc0', SOF[1], 1)
    for i in (1, 2): g.mline(sx + i*0.66, Y_WOHN + 0.22, sx + i*0.66, Y_WOHN + 0.99, c=SOF[1])
    g.circle(4.95, 5.80, 0.35, WD[0], WD[1], 1.4)                                 # BORGEBY Ø70
    g.rect(3.25, Y_WOHN, 0.77, 0.39, '#fff', KX[1]); g.mline(3.635, Y_WOHN, 3.635, Y_WOHN + 0.39, c=KX[1])  # KALLAX 2x2
    lamp(4.155, 4.30); plant(6.05, 6.58, 0.15)
    # Essplatz
    tx, ty = 3.60, H - 0.74
    F(tx, ty, 0.74, 0.74, TAB)
    F(tx - 0.50, ty + 0.145, 0.45, 0.45, TAB, 1); g.rect(tx - 0.56, ty + 0.145, 0.06, 0.45, TAB[1])
    F(tx + 0.79, ty + 0.145, 0.45, 0.45, TAB, 1); g.rect(tx + 1.24, ty + 0.145, 0.06, 0.45, TAB[1])
    F(tx + 0.08, ty - 0.67, 0.58, 0.62, TAB, 1); g.rect(tx + 0.08, ty - 0.67, 0.58, 0.07, TAB[1])   # ANTILOP
    # Küche METOD
    D = 0.635; SY = H - D
    F(0, Y_NISCHE, D, 0.60, ('#fff', KIT[1])); g.circle(D/2, Y_NISCHE + 0.30, 0.20, 'none', KIT[1])  # Waschmaschine
    F(0, Y_NISCHE + 0.60, D, 0.60, KIT); g.rect(0.12, Y_NISCHE + 0.70, 0.40, 0.40, '#fff', KIT[1], 1, 'rx="6"')  # Spüle
    F(0, Y_NISCHE + 1.20, D, 0.20, KIT); F(0, Y_NISCHE + 1.40, D, SY - Y_NISCHE - 1.40, ('#dfe8f1', KIT[1]))
    F(0, SY, 1.28, D, KIT); g.rect(0, SY, D, D, 'url(#hatch)')                     # Eckschrank
    F(1.28, SY, 0.45, D, KIT); F(1.73, SY, 0.60, D, KIT)                         # Spülmaschine, Backofen
    for cx, cy, rr in [(1.88, SY + 0.20, 0.10), (2.18, SY + 0.20, 0.08), (1.88, SY + 0.45, 0.08), (2.18, SY + 0.45, 0.10)]:
        g.circle(cx, cy, rr, 'none', KIT[1], 1)
    F(2.33, SY, 0.40, D, KIT)
    g.rect(1.48, Y_NISCHE, 0.65, 0.60, '#fff', KIT[1], 1.6); g.mline(1.48, Y_NISCHE + 0.60, 2.13, Y_NISCHE + 0.60, c=KIT[1], w=3)  # Kühlschrank
    # Flur
    g.rect(0, 2.87, 0.60, 0.50, '#e3edf1', WD[1]); g.mline(0.60, 2.89, 0.60, 3.35, c='#7aa6b8', w=3)   # PAX/ÅHEIM
    door(g, 0.60, 3.37, 0.50, 270, 0)
    g.rect(0.02, Y_AS0 + 0.03, 0.83, 0.61, 'none', EL, 1.4, 'stroke-dasharray="6,4"')                    # Sicherungskasten frei
    g.rect(0.92, Y_AS1 - 0.34, 1.08, 0.34, '#fff', WD[1])                                                 # TJUSIG Bank
    g.mline(1.06, Y_AS1 - 0.04, 1.85, Y_AS1 - 0.04, c=WD[1], w=3, extra='stroke-dasharray="2,3"')
    # Bad
    g.rect(0.07, Y_BAD0, 1.20, 1.20, '#e8f3fb', WA, 1, 'stroke-dasharray="5,4"')
    g.add(f'<rect x="{X(0.67)-4:.1f}" y="{Y(0.81)-4:.1f}" width="8" height="8" fill="none" stroke="{WA}" stroke-width="1.5"/>')
    g.rect(1.42, Y_BAD0, 0.40, 0.58, '#fff', '#555', 1.2, 'rx="10"'); g.rect(0, 1.81, 0.47, 0.60, '#fff', '#555', 1.2, 'rx="5"')
    g.rect(1.93, 1.93, 0.10, 0.60, '#999'); F(1.64, 1.49, 0.39, 0.42, KX)
    # Terrasse
    F(W + T + 0.685, 3.725, 0.63, 0.75, WD); F(W + T + 0.72, 3.06, 0.56, 0.62, WD, 1); F(W + T + 0.72, 4.52, 0.56, 0.62, WD, 1)
    plant(6.85, 1.85, 0.2); plant(8.30, 6.35, 0.2)
    # Installationen (aus Fotos geschätzt, ±20 cm)
    def sock(x, y, n=1, horiz=True):
        for i in range(n):
            cx = X(x) + (i*11 if horiz else 0); cy = Y(y) + (0 if horiz else i*11)
            g.add(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="5" fill="#fff" stroke="{EL}" stroke-width="1.6"/><circle cx="{cx:.1f}" cy="{cy:.1f}" r="1.6" fill="{EL}"/>')
    def tv(x, y): g.add(f'<path d="M{X(x)-6:.1f},{Y(y)+5:.1f} L{X(x)+6:.1f},{Y(y)+5:.1f} L{X(x):.1f},{Y(y)-6:.1f} Z" fill="{EL}"/>')
    def sw_(x, y, n=1):
        for i in range(n): g.add(f'<rect x="{X(x)-4+i*9:.1f}" y="{Y(y)-4:.1f}" width="8" height="8" fill="{EL}"/>')
    def outlet(x, y, r=5):
        g.add(f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="{r}" fill="#fff" stroke="{EL}" stroke-width="1.6"/><path d="M{X(x)-r*0.7:.1f},{Y(y)-r*0.7:.1f} L{X(x)+r*0.7:.1f},{Y(y)+r*0.7:.1f} M{X(x)+r*0.7:.1f},{Y(y)-r*0.7:.1f} L{X(x)-r*0.7:.1f},{Y(y)+r*0.7:.1f}" stroke="{EL}" stroke-width="1.6"/>')
    def water(x, y): g.add(f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="5.5" fill="{WA}"/>')
    water(0.67, 0.27); sock(0.06, 2.52, 2, False); outlet(0.06, 2.11, 4); outlet(1.0, 1.6, 7)
    g.rect(-0.12, Y_AS0 + 0.07, 0.12, 0.55, EL, extra='opacity="0.75"')                       # Elektroverteiler
    tv(0.22, Y_AS1 - 0.06); sock(0.36, Y_AS1 - 0.06)
    g.add(f'<rect x="{X(1.97):.1f}" y="{Y(5.22):.1f}" width="6" height="12" fill="{EL}"/>'); sock(1.96, 5.42)  # Sprechanlage
    sw_(2.20, 2.80, 2); sock(2.21, 2.62); sw_(W - 0.06, 3.20); outlet(W - 0.06, 1.13, 4)
    tv(3.80, 3.93); sock(3.95, 3.93)
    sock(3.75, 4.20, 2); outlet(3.98, 4.20, 4); sock(W - 0.07, 4.32, 2, False)
    g.rect(W - 0.07, 4.25, 0.06, 0.50, '#bbb')
    sw_(W - 0.06, 6.45); sw_(W - 0.06, 6.60); sw_(W - 0.06, 8.16); outlet(6.10, H - 0.06, 4)
    sw_(2.21, 5.30, 2); sock(2.21, 5.55); outlet(4.6, 5.9, 8); outlet(0.9, 7.1, 8)
    water(0.06, 6.95); water(0.06, 7.08); sock(0.06, 7.45); sock(0.06, 6.29, 2, False)
    for xx in (0.55, 1.25, 1.95): sock(xx, H - 0.06, 2)
    # Maße außen
    outer_dims(g, furniture=True)
    hdim(g, [1.10, 1.70, W - kw - bx - 1.70, kw], XR, Y(-T) - 30, [FUR, FUR, DER, FUR], ext_to=Y(0))
    hdim(g, [2.73, tx - 2.73, 0.74, W - tx - 0.74], 0, Y(H + T) + 30, [FUR, DER, FUR, DER], ext_to=Y(H))
    vdim(g, [1.20, 0.40, 0.60, 0.32, Y_NISCHE - Y_BAD1, 0.60, 0.60, SY - Y_NISCHE - 1.20, D], Y_BAD0, X(-T) - 40,
         [DER, DER, DER, DER, DER, FUR, FUR, FUR, FUR])
    vdim(g, [0.58, 0.70, 0.42, 0.02, 0.60, 0.20], Y_BAD0, X(-T) - 80, [DER, DER, FUR, DER, DER, DER])
    xr = X(W + T + M['terrasse'][1])
    vdim(g, [2.24, 1.10, 0.66, M['wand_sw'], 0.99, ty - 0.67 - 5.12, 0.62, 0.05, 0.74], 0, xr + 90,
         [FUR, DER, FUR, DER, FUR, DER, FUR, DER, FUR])
    legend = [
        (BED, 'Schlafen: IDANÄS 170 × 224 · SUNDVIK Babybett 76 × 145 · PAX/HASVIK 200 × 66 (ab 0,90 hinter der Tür) · HEMNES Ablagetisch 46 × 35 · MALM 160 × 48 + SKÖTSAM'),
        (('#fff', WD[1]), 'Arbeitsecke: MICKE 105 × 50 · ÖRFJÄLL Drehstuhl · Notebook, Monitor, FORSÅ Leuchte'),
        (SOF, 'Wohnen: SÖDERHAMN 198 × 99 · BORGEBY Couchtisch Ø 70 · STOENSE Teppich 170 × 240 · KALLAX 2 × 2 · KINNAHULT Stehleuchte'),
        (TAB, 'Essen: NORDVIKEN 74 × 74 (104) · 2 × LISABO 46 × 51 · ANTILOP Hochstuhl 56 × 60 · RANARP Pendelleuchte'),
        (WD, 'Flur: PAX/ÅHEIM 50 × 60 Spiegeltür hinter der Wohnungstür · TJUSIG Bank 108 × 34 + Hutablage · lila gestrichelt: vor Sicherungskasten frei'),
        (KIT, 'Küche METOD: WM 60 (Ecke) · Spüle 60 · Auszug 20 | Eckschrank 128 · Spülm. 45 · Backofen + Kochfeld 60 · Schubl. 40 | Kühlschrank frei 65 × 60'),
        (KX, 'Bad: KALLAX 1 × 4 (41,5 × 39 × 147) · Dusche 1,20 × 1,20 · Terrasse: NÄMMARÖ Tisch 63 × 75 + 2 Armlehnstühle'),
    ]
    return finish(g, 'Haus 21b · Wohnung W21b.2 – Einrichtung Entwurf 2 (IKEA)',
                  ['Maße in Metern. Grün = Möbelmaße, Blau „≈“ = Raum-/Abstandsmaße aus Grundriss/Fotos (±3 cm), Installationen geschätzt (±20 cm).'],
                  legend)

def finish(g, title, notes, legend=()):
    LX = OX - 210
    ly = Y(H + T) + 110
    g.text(LX, 60, title, 22, 'start', 'bold'); g.text(LX, 86, notes[0], 12, 'start', fill='#555')
    for i, (c, t) in enumerate(legend):
        yy = ly + i*22
        g.add(f'<rect x="{LX}" y="{yy-11}" width="16" height="12" fill="{c[0]}" stroke="{c[1]}" stroke-width="1.4"/>')
        g.text(LX + 24, yy, t, 12, 'start')
    yy = ly + len(legend)*22 + (8 if legend else 0)
    for t in notes[1:]:
        g.text(LX, yy, t, 12, 'start'); yy += 20
    Wd = X(W + T + M['terrasse'][1]) + 200; Hd = yy + 20
    defs = '<defs><pattern id="hatch" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="6" stroke="#3a6f9f" stroke-width="1" opacity="0.5"/></pattern></defs>'
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{Wd:.0f}" height="{Hd:.0f}" viewBox="0 0 {Wd:.0f} {Hd:.0f}">'
            f'<rect width="100%" height="100%" fill="#fff"/>{defs}' + '\n'.join(g.o) + '</svg>')

if __name__ == '__main__':
    d = os.path.dirname(os.path.abspath(__file__))
    open(os.path.join(d, 'skizze_bemasst.svg'), 'w').write(skizze_bemasst())
    open(os.path.join(d, 'einrichtung_entwurf2.svg'), 'w').write(einrichtung())
    print('geschrieben:', d)

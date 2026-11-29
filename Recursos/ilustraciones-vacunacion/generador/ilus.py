"""Ilustraciones AviVet · Spray — estilo ilustrado (no esquemático).

Genera SVG autocontenidos: sin <use>, sin currentColor, sin fuentes externas.
Todas las escenas comparten personajes y paleta para verse como un set.
"""
import math, random, os, sys

OUT = sys.argv[1] if len(sys.argv) > 1 else "out"
os.makedirs(OUT, exist_ok=True)

# ── Paleta ────────────────────────────────────────────────────────────────
C = dict(
    blob="#eaf3e6", blob2="#f6f1e4", cielo="#e4f1fb", cerro="#cfe3c4", cerro2="#b9d6ab",
    pasto="#8fbf6f", tierra="#d9c3a0", cama="#e8d6b3",
    gal="#b4562c", gal_d="#7f3517", gal_l="#e9b38a", cresta="#d32f2f", pico="#f2a01f",
    piel="#f0c39b", piel_d="#d9a47a", ropa="#2e7d32", ropa_d="#1b5e20", gorro="#1b5e20",
    tanque="#8fa9b8", tanque_d="#607d8b", lanza="#37474f",
    niebla="#5aa9e6", madera="#b98b5e", madera_d="#8a6340", techo="#7d9a86", techo_d="#5d7a66",
    jaula="#a9b7ae", jaula_d="#7e8f85", comedero="#c9a46a", sol="#ffcf4a", tinta="#2f3b33",
)

def svg(w, h, body, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{title}">'
            f'<title>{title}</title>{body}</svg>')

def g(content, tx=0, ty=0, s=1, flip=False, rot=0):
    sx = -s if flip else s
    return f'<g transform="translate({tx:.1f} {ty:.1f}) rotate({rot}) scale({sx} {s})">{content}</g>'

# ── Fondo orgánico ────────────────────────────────────────────────────────
def blob(cx, cy, rx, ry, seed, fill, n=9, jit=0.13):
    r = random.Random(seed)
    pts = []
    for i in range(n):
        a = 2 * math.pi * i / n
        k = 1 + r.uniform(-jit, jit)
        pts.append((cx + rx * k * math.cos(a), cy + ry * k * math.sin(a)))
    # curva cerrada suave (Catmull-Rom → Bézier)
    d = f"M{pts[0][0]:.1f} {pts[0][1]:.1f}"
    for i in range(n):
        p0, p1, p2, p3 = pts[i - 1], pts[i], pts[(i + 1) % n], pts[(i + 2) % n]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f" C{c1[0]:.1f} {c1[1]:.1f} {c2[0]:.1f} {c2[1]:.1f} {p2[0]:.1f} {p2[1]:.1f}"
    if fill is None: return d + ' Z'
    return f'<path d="{d} Z" fill="{fill}"/>'

# ── Gallina (mira a la derecha; origen = punto entre las patas, en el suelo) ─
def gallina(pose="pie", col=None):
    b, d, l = (col or (C["gal"], C["gal_d"], C["gal_l"]))
    cola = (f'<path d="M-16 -26 C-26 -32 -30 -44 -24 -50 C-20 -42 -17 -39 -13 -37 C-17 -46 -13 -53 -6 -52 '
            f'C-9 -45 -8 -40 -5 -35 Z" fill="{d}"/>')
    cuerpo = (f'<path d="M-18 -24 C-19 -36 -8 -40 3 -36 C6 -44 10 -49 16 -48 C22 -47 25 -42 24 -36 '
              f'L30 -33.5 L24 -31 C23 -27 21 -24 19 -21 C15 -10 6 -6 -2 -6 C-12 -6 -18 -13 -18 -24 Z" fill="{b}"/>')
    pecho = f'<path d="M8 -30 C16 -28 20 -22 17 -15 C12 -9 4 -8 -1 -9 C8 -14 10 -22 8 -30 Z" fill="{l}" opacity=".55"/>'
    ala = f'<path d="M-12 -25 C-7 -32 5 -31 9 -24 C4 -17 -6 -16 -12 -25 Z" fill="{d}" opacity=".85"/>'
    ala2 = f'<path d="M-8 -22 C-3 -25 3 -24 6 -21" fill="none" stroke="{l}" stroke-width="1.2" stroke-linecap="round" opacity=".6"/>'
    cresta = (f'<path d="M12 -47 C11 -53 14 -55 16 -51 C16 -56 20 -57 21 -52 C23 -55 26 -53 24 -48 Z" fill="{C["cresta"]}"/>')
    pico = f'<path d="M24 -37 L31 -34 L24 -31.5 Z" fill="{C["pico"]}"/>'
    barba = f'<path d="M22 -30 C24.5 -28 24 -24 21.5 -24 C20.5 -26 20.5 -28.5 22 -30 Z" fill="{C["cresta"]}"/>'
    ojo = f'<circle cx="18.5" cy="-40.5" r="1.9" fill="{C["tinta"]}"/><circle cx="19.1" cy="-41.1" r=".6" fill="#fff"/>'
    patas = ""
    if pose == "pie":
        patas = (f'<g stroke="{C["pico"]}" stroke-width="2.2" stroke-linecap="round" fill="none">'
                 f'<path d="M-2 -7 L-3 0 M-3 0 L-8 1 M-3 0 L1 1"/><path d="M6 -7 L7 0 M7 0 L2 1 M7 0 L11 1"/></g>')
    elif pose == "percha":
        patas = (f'<g stroke="{C["pico"]}" stroke-width="2" stroke-linecap="round" fill="none">'
                 f'<path d="M-1 -7 L-1 -1 M6 -7 L6 -1"/></g>')
    sombra = f'<ellipse cx="2" cy="1" rx="17" ry="2.6" fill="#000" opacity=".08"/>' if pose == "pie" else ""
    return sombra + patas + cola + cuerpo + pecho + ala + ala2 + cresta + barba + pico + ojo

def cabeza(col=None):
    """Cabeza y cuello asomando (jaula). Origen = base del cuello."""
    b, d, l = (col or (C["gal"], C["gal_d"], C["gal_l"]))
    return (f'<path d="M-6 0 C-6 -10 -2 -16 5 -17 C11 -18 15 -13 14 -8 L19 -6 L14 -4 C13 -1 10 0 6 2 C2 3 -6 3 -6 0 Z" fill="{b}"/>'
            f'<path d="M1 -17 C0 -22 3 -23 4.5 -20 C5 -24 8.5 -24 9 -20 C11 -22 13 -20 11.5 -16.5 Z" fill="{C["cresta"]}"/>'
            f'<path d="M14 -8.5 L19.5 -6 L14 -4 Z" fill="{C["pico"]}"/>'
            f'<path d="M11.5 -3.5 C13.5 -2 13 1 11 1 C10 -0.5 10 -2.5 11.5 -3.5 Z" fill="{C["cresta"]}"/>'
            f'<circle cx="8.8" cy="-10.5" r="1.5" fill="{C["tinta"]}"/>')

# ── Operario con EPP y mochila pulverizadora (mira a la derecha; origen = suelo) ─
def operario(brazo=-18, lanza=True, mochila=True, paso=1.0, manual=False):
    s = ""
    # piernas (paso)
    s += (f'<g stroke="{C["ropa_d"]}" stroke-width="11" stroke-linecap="round">'
          f'<path d="M-4 -58 L{-9*paso:.1f} -8"/><path d="M6 -58 L{12*paso:.1f} -8"/></g>')
    s += (f'<path d="M{-16*paso:.1f} -9 C{-16*paso:.1f} -14 {-4*paso:.1f} -14 {-2*paso:.1f} -9 L{-2*paso:.1f} -2 L{-17*paso:.1f} -2 Z" fill="{C["tinta"]}"/>'
          f'<path d="M{6*paso:.1f} -9 C{6*paso:.1f} -14 {18*paso:.1f} -14 {20*paso:.1f} -9 L{20*paso:.1f} -2 L{5*paso:.1f} -2 Z" fill="{C["tinta"]}"/>')
    # mochila
    if mochila:
        s += (f'<path d="M-26 -100 C-26 -110 -12 -110 -12 -100 L-12 -62 C-12 -56 -26 -56 -26 -62 Z" fill="{C["tanque"]}"/>'
              f'<path d="M-23 -100 L-23 -64" stroke="#fff" stroke-width="2.5" stroke-linecap="round" opacity=".45"/>'
              f'<rect x="-22" y="-114" width="6" height="6" rx="2" fill="{C["tanque_d"]}"/>')
    # torso
    s += (f'<path d="M-14 -96 C-14 -108 -6 -112 2 -112 C12 -112 18 -106 18 -96 L17 -56 C8 -52 -6 -52 -14 -56 Z" fill="{C["ropa"]}"/>'
          f'<path d="M-9 -92 L-9 -60" stroke="{C["ropa_d"]}" stroke-width="2" opacity=".5"/>')
    # manguera
    if mochila and lanza:
        s += f'<path d="M-16 -60 C-10 -40 20 -48 24 {-88-brazo*0.3:.1f}" fill="none" stroke="{C["tinta"]}" stroke-width="2.4" opacity=".75"/>'
    # cabeza
    s += (f'<rect x="-2" y="-120" width="9" height="10" rx="3" fill="{C["piel_d"]}"/>'
          f'<circle cx="3" cy="-130" r="13" fill="{C["piel"]}"/>'
          f'<path d="M-11 -131 C-11 -148 17 -148 17 -131 Z" fill="{C["gorro"]}"/>'
          f'<path d="M14 -133 C20 -133 25 -132 27 -130" stroke="{C["gorro"]}" stroke-width="4" stroke-linecap="round" fill="none"/>'
          f'<path d="M1 -131 L17 -131 C18 -126 16 -124 13 -124 L5 -124 C2 -124 0 -126 1 -131 Z" fill="#7cc6ef" stroke="{C["tinta"]}" stroke-width="1.4"/>'
          f'<path d="M-9 -129 L2 -129" stroke="{C["tinta"]}" stroke-width="2"/>'
          f'<path d="M4 -121 C8 -112 17 -114 17 -121 Z" fill="#fff" stroke="#cfd8dc" stroke-width="1"/>')
    # brazo + lanza
    ang = math.radians(brazo)
    hx, hy = 8 + 30 * math.cos(ang), -100 + 30 * math.sin(ang)
    s += f'<path d="M8 -100 L{hx:.1f} {hy:.1f}" stroke="{C["ropa"]}" stroke-width="10" stroke-linecap="round"/>'
    s += f'<circle cx="{hx:.1f}" cy="{hy:.1f}" r="5" fill="#90caf9"/>'  # guante
    tip = (hx, hy)
    if lanza:
        L = 42
        tx, ty = hx + L * math.cos(ang), hy + L * math.sin(ang)
        if manual:
            s += (f'<path d="M{hx-11:.1f} {hy+2:.1f} C{hx-12:.1f} {hy-8:.1f} {hx+10:.1f} {hy-8:.1f} {hx+9:.1f} {hy+2:.1f} L{hx+8:.1f} {hy+30:.1f} C{hx+6:.1f} {hy+36:.1f} {hx-8:.1f} {hy+36:.1f} {hx-10:.1f} {hy+30:.1f} Z" fill="{C["tanque"]}"/>'
                  f'<path d="M{hx-6:.1f} {hy+4:.1f} V{hy+28:.1f}" stroke="#fff" stroke-width="2.2" stroke-linecap="round" opacity=".5"/>'
                  f'<path d="M{hx-1:.1f} {hy-4:.1f} L{hx-1:.1f} {hy-14:.1f} M{hx-6:.1f} {hy-14:.1f} L{hx+4:.1f} {hy-14:.1f}" stroke="{C["tinta"]}" stroke-width="2.4" stroke-linecap="round"/>')
        s += f'<path d="M{hx:.1f} {hy:.1f} L{tx:.1f} {ty:.1f}" stroke="{C["lanza"]}" stroke-width="3.6" stroke-linecap="round"/>'
        s += f'<circle cx="{tx:.1f}" cy="{ty:.1f}" r="3" fill="{C["lanza"]}"/>'
        tip = (tx, ty)
    return s, tip

def persona_arreo():
    """Segunda persona con brazos abiertos (mira a la derecha)."""
    s = (f'<g stroke="{C["ropa_d"]}" stroke-width="11" stroke-linecap="round"><path d="M-4 -58 L-8 -8"/><path d="M6 -58 L10 -8"/></g>'
         f'<path d="M-15 -9 C-15 -14 -4 -14 -2 -9 L-2 -2 L-16 -2 Z" fill="{C["tinta"]}"/><path d="M4 -9 C4 -14 15 -14 17 -9 L17 -2 L3 -2 Z" fill="{C["tinta"]}"/>'
         f'<path d="M-14 -96 C-14 -108 -6 -112 2 -112 C12 -112 18 -106 18 -96 L17 -56 C8 -52 -6 -52 -14 -56 Z" fill="#558b2f"/>'
         f'<path d="M-10 -102 L-34 -84" stroke="#558b2f" stroke-width="10" stroke-linecap="round"/><circle cx="-35" cy="-83" r="5" fill="#90caf9"/>'
         f'<path d="M14 -102 L40 -86" stroke="#558b2f" stroke-width="10" stroke-linecap="round"/><circle cx="41" cy="-85" r="5" fill="#90caf9"/>'
         f'<rect x="-2" y="-120" width="9" height="10" rx="3" fill="{C["piel_d"]}"/><circle cx="3" cy="-130" r="13" fill="{C["piel"]}"/>'
         f'<path d="M-11 -131 C-11 -148 17 -148 17 -131 Z" fill="#33691e"/>'
         f'<path d="M1 -131 L17 -131 C18 -126 16 -124 13 -124 L5 -124 C2 -124 0 -126 1 -131 Z" fill="#7cc6ef" stroke="{C["tinta"]}" stroke-width="1.4"/>'
         f'<path d="M4 -121 C8 -112 17 -114 17 -121 Z" fill="#fff" stroke="#cfd8dc" stroke-width="1"/>')
    return s

# ── Niebla de vacuna ──────────────────────────────────────────────────────
def niebla(x, y, ang, largo, ancho, seed, n=38):
    r = random.Random(seed)
    a = math.radians(ang)
    s = ""
    # halo suave
    cx, cy = x + math.cos(a) * largo * 0.55, y + math.sin(a) * largo * 0.55
    s += f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{largo*0.55:.1f}" ry="{ancho*0.5:.1f}" transform="rotate({ang} {cx:.1f} {cy:.1f})" fill="{C["niebla"]}" opacity=".07"/>'
    for i in range(n):
        t = r.uniform(0.08, 1.0)
        spread = ancho * 0.5 * t
        off = r.uniform(-spread, spread)
        px = x + math.cos(a) * largo * t - math.sin(a) * off
        py = y + math.sin(a) * largo * t + math.cos(a) * off
        rad = r.uniform(1.2, 3.4) * (0.7 + t * 0.6)
        s += f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{rad:.1f}" fill="{C["niebla"]}" opacity="{r.uniform(.35,.8):.2f}"/>'
    return s

def reloj(x, y, r=17, txt="10'"):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="#ef6c00" stroke-width="3"/>'
            f'<path d="M{x} {y-r+5} v{r-5} l{r*0.4:.1f} {r*0.25:.1f}" stroke="#ef6c00" stroke-width="2.4" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<text x="{x}" y="{y+r+15}" font-family="Segoe UI, Arial, sans-serif" font-size="14" font-weight="800" fill="#ef6c00" text-anchor="middle">{txt}</text>')

# ════════════════════════════════════════════════════════════════════════
ESCENAS = {}

def escena(nombre, titulo):
    def deco(fn):
        ESCENAS[nombre] = (titulo, fn)
        return fn
    return deco


def suelo(y, x0, x1, fill):
    return f'<path d="M{x0} {y} C{x0+40} {y-8} {x1-40} {y-8} {x1} {y} C{x1-30} {y+14} {x0+30} {y+14} {x0} {y} Z" fill="{fill}"/>'

def cerros(w, y):
    return (f'<path d="M0 {y} C{w*.2:.0f} {y-40} {w*.4:.0f} {y-30} {w*.55:.0f} {y-12} C{w*.7:.0f} {y-44} {w*.9:.0f} {y-36} {w} {y-10} L{w} {y+60} L0 {y+60} Z" fill="{C["cerro"]}"/>'
            f'<path d="M0 {y+14} C{w*.3:.0f} {y-6} {w*.6:.0f} {y+2} {w} {y+6} L{w} {y+60} L0 {y+60} Z" fill="{C["cerro2"]}"/>')

def mata(x, y, s=1):
    return g(f'<path d="M0 0 C-2 -8 -6 -10 -8 -12 C-3 -11 -1 -8 0 -5 C0 -10 1 -14 3 -16 C3 -11 2 -6 2 -2 C4 -7 7 -9 10 -10 C7 -6 5 -3 4 0 Z" fill="{C["pasto"]}"/>', x, y, s)

def jaula_torre(x, y, pisos=4, alto=40, ancho=118, frente_der=True, seed=1):
    """Columna de jaulas vista de lado; el frente (con aves) hacia la derecha."""
    r = random.Random(seed); s = ""
    fx = x + ancho if frente_der else x
    for k in range(pisos):
        ty = y + k * (alto + 6)
        s += f'<rect x="{x}" y="{ty}" width="{ancho}" height="{alto}" rx="14" fill="#eef4ef" stroke="{C["jaula_d"]}" stroke-width="2"/>'
        for wx in range(x + 14, x + ancho - 8, 9):
            s += f'<path d="M{wx} {ty+4} V{ty+alto-4}" stroke="{C["jaula"]}" stroke-width="1.1"/>'
        # piso inclinado de la jaula
        s += f'<path d="M{x+4} {ty+alto-6} L{x+ancho-4} {ty+alto-2}" stroke="{C["jaula_d"]}" stroke-width="1.4" opacity=".6"/>'
        # comedero al frente
        cx = fx + (4 if frente_der else -4)
        s += f'<path d="M{cx-2 if frente_der else cx-14} {ty+alto-12} q8 14 16 0 z" fill="{C["comedero"]}" stroke="#9c7b45" stroke-width="1.2"/>'
        # aves: cuerpo dentro + cabeza asomando sobre el comedero
        for n in range(2):
            bx = x + ancho * (0.35 + 0.33 * n) + r.uniform(-4, 4)
            s += g(gallina("percha"), bx, ty + alto - 4, 0.62, flip=not frente_der)
        s += g(cabeza(), fx + (2 if frente_der else -2), ty + alto - 12, 0.95, flip=not frente_der)
    # parante
    px = fx + (2 if frente_der else -2)
    s += f'<path d="M{px} {y-6} V{y + pisos*(alto+6)+6}" stroke="{C["jaula_d"]}" stroke-width="4" stroke-linecap="round"/>'
    return s

@escena("s02-jaula-todos-los-niveles", "Spray en jaula: la nube tiene que llegar a todos los niveles")
def _():
    W, H = 360, 260
    s = blob(185, 132, 172, 122, 11, C["blob"])
    s += suelo(236, 10, 350, C["tierra"])
    s += jaula_torre(22, 34, pisos=4, alto=40, ancho=112, seed=4)
    s += f'<rect x="28" y="40" width="7" height="22" rx="1.5" fill="#fdd835" stroke="#b39500" stroke-width="1"/>'
    op, tip = operario(brazo=-24, paso=0.8)
    ox, oy = 292, 238
    s += niebla(ox - tip[0], oy + tip[1], 198, 150, 190, 7, n=70)
    s += g(op, ox, oy, 1.0, flip=True)
    return W, H, s

def pasillo():
    VP = (180, 100); k = 0.26; s = ""
    def fy(y): return VP[1] + (y - VP[1]) * k
    def banda(xn, xf, y0, y1, fill):
        return f'<path d="M{xn} {y0} L{xf} {fy(y0):.1f} L{xf} {fy(y1):.1f} L{xn} {y1} Z" fill="{fill}"/>'
    ys = [22, 70, 118, 166, 208]
    # piso
    s += f'<path d="M40 250 L{VP[0]-26} {fy(208)+4:.1f} L{VP[0]+26} {fy(208)+4:.1f} L320 250 Z" fill="{C["tierra"]}"/>'
    for side, xn, xf in (("L", 0, VP[0]-30), ("R", 360, VP[0]+30)):
        for i in range(4):
            s += banda(xn, xf, ys[i], ys[i+1]-6, "#eef4ef" if i % 2 == 0 else "#e6eee7")
            # comedero
            s += f'<path d="M{xn} {ys[i+1]-12} L{xf} {fy(ys[i+1]-12):.1f} L{xf} {fy(ys[i+1]-6):.1f} L{xn} {ys[i+1]-4} Z" fill="{C["comedero"]}"/>'
            # alambres con perspectiva
            for t in [0, .18, .34, .48, .6, .7, .79, .86, .92]:
                xx = xn + (xf - xn) * t
                yy0 = ys[i] + (fy(ys[i]) - ys[i]) * t; yy1 = (ys[i+1]-6) + (fy(ys[i+1]-6) - (ys[i+1]-6)) * t
                s += f'<path d="M{xx:.1f} {yy0:.1f} V{yy1:.1f}" stroke="{C["jaula"]}" stroke-width="{1.4*(1-t)+.4:.2f}"/>'
            # cabezas asomando
            for t in [.08, .3, .5, .66]:
                xx = xn + (xf - xn) * t
                yb = (ys[i+1]-12) + (fy(ys[i+1]-12) - (ys[i+1]-12)) * t
                sc = 0.9 * (1 - t * 0.8)
                s += g(cabeza(), xx + (6 if side == "L" else -6) * (1-t), yb, sc, flip=(side == "R"))
    return s

def operario_espalda(s_=1.0):
    s = (f'<g stroke="{C["ropa_d"]}" stroke-width="11" stroke-linecap="round"><path d="M-6 -58 L-9 -8"/><path d="M6 -58 L9 -10"/></g>'
         f'<path d="M-16 -9 C-16 -14 -4 -14 -3 -9 L-3 -2 L-16 -2 Z" fill="{C["tinta"]}"/><path d="M3 -11 C3 -16 15 -16 16 -11 L16 -4 L3 -4 Z" fill="{C["tinta"]}"/>'
         f'<path d="M-17 -96 C-17 -108 -8 -112 0 -112 C8 -112 17 -108 17 -96 L16 -56 C6 -52 -6 -52 -16 -56 Z" fill="{C["ropa"]}"/>'
         f'<path d="M-15 -100 L-24 -70" stroke="{C["ropa"]}" stroke-width="9" stroke-linecap="round"/>'
         f'<path d="M14 -100 L26 -112" stroke="{C["ropa"]}" stroke-width="9" stroke-linecap="round"/>'
         f'<path d="M-11 -104 C-11 -112 11 -112 11 -104 L11 -62 C11 -56 -11 -56 -11 -62 Z" fill="{C["tanque"]}"/>'
         f'<path d="M-6 -102 V-64" stroke="#fff" stroke-width="2.5" stroke-linecap="round" opacity=".45"/>'
         f'<circle cx="0" cy="-128" r="13" fill="{C["piel_d"]}"/><path d="M-13 -129 C-13 -146 13 -146 13 -129 Z" fill="{C["gorro"]}"/>'
         f'<path d="M-13 -127 L13 -127" stroke="{C["tinta"]}" stroke-width="2"/>')
    return s

@escena("s03-jaula-cada-pasillo", "Spray en jaula: cada pasillo es un recorrido")
def _():
    W, H = 360, 260
    s = f'<defs><clipPath id="cp3"><path d="M20 30 C60 4 300 4 340 30 C364 90 364 190 336 238 C290 262 70 262 24 238 C-4 190 -4 90 20 30 Z"/></clipPath></defs>'
    s += f'<g clip-path="url(#cp3)"><rect x="0" y="0" width="360" height="260" fill="#f4f7f2"/>{pasillo()}'
    s += niebla(180, 150, -90, 70, 150, 12, n=40)
    s += g(operario_espalda(), 184, 246, 0.92)
    s += '</g>'
    return W, H, s

def galpon(abierto=False, cortina=True, x=70, y=92, w=220, h=112):
    s = f'<ellipse cx="{x+w/2}" cy="{y+h+3}" rx="{w*0.58:.0f}" ry="9" fill="#000" opacity=".07"/>'
    s += f'<path d="M{x} {y+h} L{x} {y+14} C{x} {y+6} {x+6} {y} {x+14} {y} L{x+w-14} {y} C{x+w-6} {y} {x+w} {y+6} {x+w} {y+14} L{x+w} {y+h} Z" fill="#f7efe0"/>'
    for k in range(1, 9):
        s += f'<path d="M{x + k*w/9:.0f} {y+8} V{y+h}" stroke="#e6d6b8" stroke-width="1.5"/>'
    s += f'<path d="M{x-14} {y+8} C{x+30} {y-44} {x+w-30} {y-44} {x+w+14} {y+8} C{x+w-20} {y-4} {x+20} {y-4} {x-14} {y+8} Z" fill="{C["techo"]}"/>'
    s += f'<path d="M{x-14} {y+8} C{x+30} {y-44} {x+w-30} {y-44} {x+w+14} {y+8}" fill="none" stroke="{C["techo_d"]}" stroke-width="3" stroke-linecap="round"/>'
    # ventana larga con cortina
    wx0, wx1, wy = x + 18, x + w - 18, y + 22
    if cortina:
        d = f"M{wx0} {wy}"
        for i in range(12):
            xa = wx0 + (wx1 - wx0) * (i + .5) / 12; xb = wx0 + (wx1 - wx0) * (i + 1) / 12
            d += f" Q{xa:.0f} {wy+22} {xb:.0f} {wy}"
        s += f'<path d="M{wx0} {wy} H{wx1} V{wy+26} H{wx0} Z" fill="#dfe9ee"/>'
        s += f'<path d="M{wx0} {wy} H{wx1} V{wy+26} Q{(wx0+wx1)/2} {wy+32} {wx0} {wy+26} Z" fill="#c9d6c0"/>'
        s += f'<path d="{d}" fill="none" stroke="#a9baa0" stroke-width="1.4"/>'
    else:
        s += f'<path d="M{wx0} {wy} H{wx1} V{wy+26} H{wx0} Z" fill="#dfe9ee"/>'
        s += f'<path d="M{wx0} {wy} H{wx1} V{wy+6} Q{(wx0+wx1)/2} {wy+10} {wx0} {wy+6} Z" fill="#c9d6c0"/>'
    # trampilla
    tx, ty = x + w - 58, y + h - 30
    if abierto:
        s += f'<path d="M{tx} {y+h} V{ty+8} Q{tx} {ty} {tx+8} {ty} H{tx+22} Q{tx+30} {ty} {tx+30} {ty+8} V{y+h} Z" fill="#3e2f25"/>'
        s += f'<path d="M{tx} {y+h} L{tx+44} {y+h+22} L{tx+62} {y+h+22} L{tx+30} {y+h} Z" fill="{C["madera"]}"/>'
    else:
        s += f'<path d="M{tx} {y+h} V{ty+8} Q{tx} {ty} {tx+8} {ty} H{tx+22} Q{tx+30} {ty} {tx+30} {ty+8} V{y+h} Z" fill="{C["madera"]}" stroke="{C["madera_d"]}" stroke-width="1.6"/>'
        s += f'<path d="M{tx+8} {ty+8} V{y+h-4} M{tx+15} {ty+6} V{y+h-4} M{tx+22} {ty+8} V{y+h-4}" stroke="{C["madera_d"]}" stroke-width="1" opacity=".6"/>'
        s += f'<path d="M{tx+36} {y+h-2} L{tx+62} {y+h+20}" stroke="{C["madera"]}" stroke-width="6" stroke-linecap="round" opacity=".7"/>'
    return s

@escena("s04-freerange-antes-de-abrir", "Free-range: vacunar temprano, antes de abrir las trampillas")
def _():
    W, H = 360, 250
    d = blob(180, 125, 172, 118, 21, None)
    s = f'<defs><clipPath id="cp4"><path d="{d}"/></clipPath></defs><path d="{d}" fill="{C["cielo"]}"/>'
    s += f'<g clip-path="url(#cp4)"><circle cx="62" cy="168" r="30" fill="{C["sol"]}"/><circle cx="62" cy="168" r="44" fill="{C["sol"]}" opacity=".25"/>'
    s += cerros(360, 188) + '</g>'
    s += galpon(abierto=False, cortina=True)
    for x in (40, 300, 322, 30): s += mata(x, 222)
    return W, H, s

@escena("s05-freerange-aplicar-y-arrear", "Free-range: aplicar con todo cerrado mientras otra persona arrea")
def _():
    W, H = 360, 250
    s = blob(180, 125, 174, 118, 31, C["blob2"])
    s += suelo(214, 16, 344, C["cama"])
    s += f'<path d="M78 46 Q180 38 282 46 Q276 64 282 80 Q230 90 180 80 Q130 90 78 80 Q84 64 78 46 Z" fill="#c9d6c0" opacity=".85"/>'
    s += f'<path d="M100 50 Q104 66 100 82 M140 48 Q144 66 140 84 M180 46 Q184 64 180 80 M220 48 Q224 66 220 84 M260 50 Q264 66 260 82" stroke="#aebfa4" stroke-width="1.6" fill="none"/>'
    op, tip = operario(brazo=-10, paso=0.9)
    ox, oy = 70, 226
    s += niebla(ox + tip[0], oy + tip[1], 8, 170, 90, 5, n=70)
    s += g(op, ox, oy, 0.95)
    r = random.Random(3)
    for (hx, hy, sc, fl) in [(170, 214, .95, True), (206, 222, 1.0, True), (240, 212, .9, True), (196, 200, .8, False), (228, 232, 1.05, True)]:
        s += g(gallina("pie"), hx, hy, sc, flip=fl)
    s += g(persona_arreo(), 300, 228, 0.9, flip=True)
    return W, H, s

@escena("s06-freerange-abrir-despues", "Free-range: abrir cortinas y trampillas 10 minutos después")
def _():
    W, H = 360, 250
    d = blob(180, 125, 172, 118, 41, None)
    s = f'<defs><clipPath id="cp6"><path d="{d}"/></clipPath></defs><path d="{d}" fill="{C["cielo"]}"/>'
    s += f'<g clip-path="url(#cp6)"><circle cx="64" cy="60" r="22" fill="{C["sol"]}"/><circle cx="64" cy="60" r="34" fill="{C["sol"]}" opacity=".25"/>'
    s += cerros(360, 188) + '</g>'
    s += galpon(abierto=True, cortina=False)
    s += g(gallina("pie"), 268, 226, 0.8)
    s += g(gallina("pie"), 300, 236, 0.85)
    s += g(gallina("pie"), 330, 226, 0.8)
    s += reloj(300, 44)
    for x in (40, 30, 70): s += mata(x, 224)
    return W, H, s

@escena("s07-traspatio-gallinero-cerrado", "Traspatio: spray dentro del gallinero cerrado, con las aves en la percha")
def _():
    W, H = 360, 250
    s = blob(180, 125, 172, 118, 51, C["blob2"])
    # interior del gallinero: forma de arco de madera
    s += f'<path d="M34 222 L34 96 C34 40 326 40 326 96 L326 222 Z" fill="#f3e3c7"/>'
    for k in range(1, 12):
        xx = 34 + k * 292 / 12
        s += f'<path d="M{xx:.0f} {70 if 3<k<9 else 86} V222" stroke="#e5cfa8" stroke-width="1.6"/>'
    s += f'<path d="M34 222 L34 96 C34 40 326 40 326 96 L326 222" fill="none" stroke="{C["madera_d"]}" stroke-width="6" stroke-linejoin="round"/>'
    # ventana con luna (atardecer)
    s += f'<circle cx="270" cy="84" r="22" fill="#3d4f7a"/><circle cx="276" cy="80" r="8" fill="#fff4c2"/><circle cx="280" cy="77" r="7" fill="#3d4f7a"/>'
    s += f'<circle cx="270" cy="84" r="22" fill="none" stroke="{C["madera_d"]}" stroke-width="4"/>'
    # percha y aves
    s += f'<path d="M172 152 C220 146 280 148 326 146" stroke="{C["madera_d"]}" stroke-width="7" stroke-linecap="round" fill="none"/>'
    s += f'<path d="M318 150 L326 140" stroke="{C["madera_d"]}" stroke-width="5" stroke-linecap="round"/>'
    for hx in (196, 240, 284): s += g(gallina("percha"), hx, 150, 0.95)
    # nido
    s += f'<path d="M226 222 Q226 196 256 196 Q286 196 286 222 Z" fill="{C["madera"]}"/><path d="M232 204 Q256 192 280 204" stroke="#e8c77e" stroke-width="5" fill="none" stroke-linecap="round"/>'
    s += suelo(224, 34, 326, C["cama"])
    op, tip = operario(brazo=-26, mochila=False, paso=0.7, manual=True)
    ox, oy = 92, 226
    s += niebla(ox + tip[0], oy + tip[1], -8, 130, 80, 9, n=55)
    s += g(op, ox, oy, 0.9)
    return W, H, s

@escena("s08-traspatio-gota-ocular", "Traspatio: alternativa de gota ocular, ave por ave")
def _():
    W, H = 360, 250
    s = blob(180, 128, 168, 116, 61, C["blob"])
    s += g(gallina("percha"), 150, 206, 3.2)
    # manos (guantes) sosteniendo
    s += f'<path d="M92 196 C80 200 80 222 100 224 L200 222 C214 221 216 204 202 200 C172 194 124 190 92 196 Z" fill="#90caf9"/>'
    s += f'<path d="M110 206 C140 202 170 203 196 208" fill="none" stroke="#64a8e0" stroke-width="2.4" stroke-linecap="round" opacity=".7"/>'
    s += f'<path d="M96 96 C104 82 150 80 170 90 C180 96 176 108 164 108 C150 110 126 116 110 118 C96 120 90 106 96 96 Z" fill="#90caf9"/>'
    s += f'<path d="M118 100 C130 97 146 96 158 98 M114 108 C128 105 144 104 156 105" stroke="#64a8e0" stroke-width="2.4" stroke-linecap="round" fill="none" opacity=".7"/>'
    # ojo de la gallina: 150 + 18.5*3.2 , 206 - 40.5*3.2
    ex, ey = 150 + 18.5 * 3.2, 206 - 40.5 * 3.2
    s += g(f'<path d="M-3 -14 h6 l-3 14 z" fill="{C["tinta"]}"/><rect x="-6" y="-66" width="12" height="52" rx="3" fill="#fff" stroke="{C["tinta"]}" stroke-width="2.2"/>'
           f'<path d="M-2 -60 V-22" stroke="#bbdefb" stroke-width="3" stroke-linecap="round"/>'
           f'<rect x="-10" y="-92" width="20" height="30" rx="10" fill="#ef6c00"/>', ex + 4, ey - 10, 0.78, rot=22)
    s += f'<path d="M{ex+3:.1f} {ey-13:.1f} C{ex+1:.1f} {ey-9:.1f} {ex+1:.1f} {ey-6:.1f} {ex+3:.1f} {ey-5.5:.1f} C{ex+5:.1f} {ey-6:.1f} {ex+5:.1f} {ey-9:.1f} {ex+3:.1f} {ey-13:.1f} Z" fill="#1e88e5"/>'
    return W, H, s

# ── Íconos de la línea de tiempo (64×64, estilo sticker) ─────────────────
def icono(seed, fill, cuerpo):
    return 64, 64, blob(32, 32, 29, 28, seed, fill, n=7, jit=.1) + cuerpo

@escena("i1-preparar", "Día anterior: agua al refrigerador")
def _():
    return icono(1, "#e3f1fb", f'<rect x="18" y="10" width="28" height="44" rx="6" fill="#fff" stroke="{C["tinta"]}" stroke-width="2.4"/>'
        f'<path d="M18 24 H46" stroke="{C["tinta"]}" stroke-width="2.4"/><path d="M41 15 v5 M41 29 v6" stroke="{C["tinta"]}" stroke-width="2.4" stroke-linecap="round"/>'
        f'<rect x="23" y="33" width="8" height="16" rx="3" fill="#64b5f6"/><rect x="33" y="33" width="8" height="16" rx="3" fill="#64b5f6"/>')

@escena("i2-mezclar", "Hora 0: estabilizador con colorante y vacuna")
def _():
    return icono(2, "#f3e9f7", f'<path d="M16 26 C16 22 19 20 23 20 H37 L44 27 V48 C44 52 41 54 37 54 H23 C19 54 16 52 16 48 Z" fill="#fff" stroke="{C["tinta"]}" stroke-width="2.4" stroke-linejoin="round"/>'
        f'<path d="M16 36 C24 33 34 39 44 36 V48 C44 52 41 54 37 54 H23 C19 54 16 52 16 48 Z" fill="#9c5fc2" opacity=".7"/>'
        f'<rect x="40" y="6" width="10" height="14" rx="3" fill="#fff" stroke="{C["tinta"]}" stroke-width="2.2"/><circle cx="45" cy="25" r="2.4" fill="#9c5fc2"/>')

@escena("i3-aplicar", "Antes de 1 hora: aplicar")
def _():
    return icono(3, "#e8f3e4", f'<path d="M8 44 L28 32" stroke="{C["lanza"]}" stroke-width="4" stroke-linecap="round"/><circle cx="29" cy="31" r="3.4" fill="{C["lanza"]}"/>'
        + niebla(30, 30, -20, 28, 26, 3, n=16))

@escena("i4-reposo", "10 minutos de reposo")
def _():
    return icono(4, "#fdf0dc", f'<circle cx="32" cy="32" r="20" fill="#fff" stroke="#ef6c00" stroke-width="3"/>'
        f'<path d="M32 18 V32 L42 38" stroke="#ef6c00" stroke-width="3" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
        f'<path d="M32 32 m0 0" /><circle cx="32" cy="32" r="2.6" fill="#ef6c00"/>')

@escena("i5-registrar", "Registrar y limpiar")
def _():
    return icono(5, "#e8f3e4", f'<rect x="17" y="12" width="30" height="42" rx="5" fill="#fff" stroke="{C["tinta"]}" stroke-width="2.4"/>'
        f'<rect x="25" y="8" width="14" height="8" rx="3" fill="{C["ropa"]}"/>'
        f'<path d="M23 26 H41 M23 33 H41 M23 40 H32" stroke="{C["tinta"]}" stroke-width="2.2" stroke-linecap="round" opacity=".45"/>'
        f'<path d="M33 43 L37 47 L45 37" stroke="{C["ropa"]}" stroke-width="3.4" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')

@escena("i6-validar", "Validar en laboratorio")
def _():
    return icono(6, "#e3f1fb", f'<path d="M26 8 H38 M28 8 V42 C28 50 36 50 36 42 V8" fill="#fff" stroke="{C["tinta"]}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>'
        f'<path d="M28 28 H36 V42 C36 50 28 50 28 42 Z" fill="#1e88e5" opacity=".7"/>'
        f'<circle cx="44" cy="20" r="3" fill="#64b5f6"/><circle cx="20" cy="30" r="2.2" fill="#64b5f6"/>')


if __name__ == "__main__":
    for nombre, (titulo, fn) in ESCENAS.items():
        w, h, body = fn()
        open(os.path.join(OUT, nombre + ".svg"), "w", encoding="utf-8").write(svg(w, h, body, titulo))
    print("ok", len(ESCENAS))

"""Prueba de estilo isométrico — escena jaula, todos los niveles."""
import math, random, sys

S = 11.0                      # px por unidad
OX, OY = 262, 112             # origen en pantalla
C30, S30 = math.cos(math.radians(30)), 0.5

def P(x, y, z=0):
    return (OX + (x - y) * C30 * S, OY + (x + y) * S30 * S - z * S)

def poly(pts, fill, stroke=None, sw=1, op=1):
    d = "M" + " L".join(f"{a:.1f} {b:.1f}" for a, b in pts) + " Z"
    st = f' stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"' if stroke else ""
    o = f' opacity="{op}"' if op < 1 else ""
    return f'<path d="{d}" fill="{fill}"{st}{o}/>'

def line(a, b, col, sw=1, op=1, cap="round"):
    return f'<path d="M{a[0]:.1f} {a[1]:.1f} L{b[0]:.1f} {b[1]:.1f}" stroke="{col}" stroke-width="{sw}" stroke-linecap="{cap}" opacity="{op}"/>'

def caja(x0, x1, y0, y1, z0, z1, top, izq, der, stroke=None):
    """Caja isométrica: caras visibles = arriba, +y (izquierda-frente), +x (derecha-frente)."""
    s = ""
    s += poly([P(x0, y1, z0), P(x1, y1, z0), P(x1, y1, z1), P(x0, y1, z1)], izq, stroke)   # cara +y
    s += poly([P(x1, y0, z0), P(x1, y1, z0), P(x1, y1, z1), P(x1, y0, z1)], der, stroke)   # cara +x
    s += poly([P(x0, y0, z1), P(x1, y0, z1), P(x1, y1, z1), P(x0, y1, z1)], top, stroke)   # tapa
    return s

# ── Gallina (perfil, reutilizada en escala chica) ──────────────────────────
GAL, GAL_D, GAL_L, CRESTA, PICO, TINTA = "#b4562c", "#7f3517", "#e9b38a", "#d32f2f", "#f2a01f", "#2f3b33"
def cabeza(x, y, s=1, flip=True):
    sx = -s if flip else s
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({sx} {s})">'
            f'<path d="M-6 2 C-7 -9 -2 -16 5 -17 C11 -18 15 -13 14 -8 L19 -6 L14 -4 C13 -1 10 1 6 3 C1 5 -6 6 -6 2 Z" fill="{GAL}"/>'
            f'<path d="M-6 2 C-2 -2 2 -1 5 3" stroke="{GAL_D}" stroke-width="1.4" fill="none" opacity=".5"/>'
            f'<path d="M1 -17 C0 -22 3 -23 4.5 -20 C5 -24 8.5 -24 9 -20 C11 -22 13 -20 11.5 -16.5 Z" fill="{CRESTA}"/>'
            f'<path d="M14 -8.5 L19.5 -6 L14 -4 Z" fill="{PICO}"/>'
            f'<path d="M11.5 -3.5 C13.5 -2 13 1 11 1 C10 -0.5 10 -2.5 11.5 -3.5 Z" fill="{CRESTA}"/>'
            f'<circle cx="8.8" cy="-10.5" r="1.5" fill="{TINTA}"/></g>')

# ── Operario isométrico (mira hacia -y = arriba-derecha en pantalla) ──────
def operario(x, y):
    fx, fy = P(x, y, 0)
    k = 0.92
    def q(dx, dy): return (fx + dx * k, fy + dy * k)
    s = f'<ellipse cx="{fx:.1f}" cy="{fy+2:.1f}" rx="{16*k:.1f}" ry="{7*k:.1f}" fill="#000" opacity=".12"/>'
    # piernas
    for dx, top_dx in ((-5, -4), (6, 4)):
        a, b = q(top_dx, -54), q(dx, -4)
        s += line(a, b, "#1b5e20", 10 * k)
        s += f'<ellipse cx="{b[0]:.1f}" cy="{b[1]+1:.1f}" rx="{7*k:.1f}" ry="{4*k:.1f}" fill="{TINTA}"/>'
    # mochila (detrás, abajo-izquierda en pantalla)
    s += f'<rect x="{q(-24,0)[0]:.1f}" y="{q(0,-104)[1]:.1f}" width="{17*k:.1f}" height="{44*k:.1f}" rx="{8*k:.1f}" fill="#8fa9b8"/>'
    s += line(q(-19, -98), q(-19, -66), "#fff", 3 * k, .5)
    # torso
    t = [q(-14, -100), q(14, -104), q(17, -52), q(-13, -50)]
    s += f'<path d="M{t[0][0]:.1f} {t[0][1]:.1f} C{q(-12,-112)[0]:.1f} {q(-12,-112)[1]:.1f} {q(12,-114)[0]:.1f} {q(12,-114)[1]:.1f} {t[1][0]:.1f} {t[1][1]:.1f} L{t[2][0]:.1f} {t[2][1]:.1f} C{q(8,-47)[0]:.1f} {q(8,-47)[1]:.1f} {q(-6,-46)[0]:.1f} {q(-6,-46)[1]:.1f} {t[3][0]:.1f} {t[3][1]:.1f} Z" fill="#2e7d32"/>'
    s += line(q(2, -104), q(3, -54), "#1b5e20", 2 * k, .45)
    # cabeza (3/4 de espalda, mirando arriba-derecha)
    h = q(2, -126)
    s += f'<circle cx="{h[0]:.1f}" cy="{h[1]:.1f}" r="{13*k:.1f}" fill="#f0c39b"/>'
    s += f'<path d="M{q(-11,-127)[0]:.1f} {q(-11,-127)[1]:.1f} C{q(-11,-145)[0]:.1f} {q(-11,-145)[1]:.1f} {q(15,-145)[0]:.1f} {q(15,-145)[1]:.1f} {q(15,-127)[0]:.1f} {q(15,-127)[1]:.1f} Z" fill="#1b5e20"/>'
    s += line(q(12, -133), q(24, -136), "#1b5e20", 4 * k)
    s += f'<path d="M{q(6,-129)[0]:.1f} {q(6,-129)[1]:.1f} L{q(16,-131)[0]:.1f} {q(16,-131)[1]:.1f} L{q(16,-124)[0]:.1f} {q(16,-124)[1]:.1f} L{q(7,-122)[0]:.1f} {q(7,-122)[1]:.1f} Z" fill="#7cc6ef" stroke="{TINTA}" stroke-width="1.2"/>'
    s += line(q(-10, -126), q(6, -128), TINTA, 1.8)
    # brazo + lanza hacia la batería (arriba-derecha)
    hand = q(30, -100)
    s += line(q(10, -98), hand, "#2e7d32", 9 * k)
    s += f'<circle cx="{hand[0]:.1f}" cy="{hand[1]:.1f}" r="{5*k:.1f}" fill="#90caf9"/>'
    tip = q(62, -118)
    s += line(hand, tip, "#37474f", 3.4)
    s += f'<circle cx="{tip[0]:.1f}" cy="{tip[1]:.1f}" r="3" fill="#37474f"/>'
    s += f'<path d="M{q(-16,-60)[0]:.1f} {q(-16,-60)[1]:.1f} C{q(-8,-30)[0]:.1f} {q(-8,-30)[1]:.1f} {q(26,-60)[0]:.1f} {q(26,-60)[1]:.1f} {hand[0]:.1f} {hand[1]:.1f}" fill="none" stroke="{TINTA}" stroke-width="2.2" opacity=".7"/>'
    return s, tip

def escena():
    s = ""
    # losa del galpón (flotando, con espesor)
    s += f'<ellipse cx="{P(15,11)[0]:.1f}" cy="{P(15,11)[1]+26:.1f}" rx="230" ry="46" fill="#000" opacity=".06"/>'
    s += caja(0, 30, 0, 22, -1.2, 0, "#efe6d2", "#d9c9a8", "#cbb893")
    # textura de viruta en el piso
    r = random.Random(4)
    for _ in range(160):
        x, y = r.uniform(.5, 29.5), r.uniform(8, 21.5)
        a = P(x, y); b = P(x + r.uniform(.2, .5), y + r.uniform(-.1, .1))
        s += line(a, b, "#dccda9", 1.3, .8)
    # batería de jaulas
    X0, X1, Y0, Y1 = 3, 27, 1.5, 6.5
    niveles, H = 4, 2.6
    top_z = niveles * H + .6
    # patas
    for x in (X0 + .3, X1 - .3):
        s += line(P(x, Y1, 0), P(x, Y1, .6), "#7e8f85", 3)
    for k in range(niveles):
        z0 = .6 + k * H
        s += caja(X0, X1, Y0, Y1, z0, z0 + H - .25, "#e9efe9", "#eef4ef", "#d5dfd7", "#9aa89a")
    # alambres en la cara del pasillo (+y) y aves asomando sobre el comedero
    for k in range(niveles):
        z0 = .6 + k * H; z1 = z0 + H - .25
        x = X0 + .6
        while x < X1 - .3:
            s += line(P(x, Y1, z0 + .1), P(x, Y1, z1 - .1), "#a9b7ae", 1.1)
            x += .55
        # comedero (canaleta) sobresaliendo hacia el pasillo
        s += caja(X0, X1, Y1, Y1 + .7, z0 + .05, z0 + .45, "#d8b77e", "#c9a46a", "#b8935a")
    for k in range(niveles):
        z0 = .6 + k * H
        for i, x in enumerate([5, 8.2, 11.4, 14.6, 17.8, 21, 24.2]):
            if (k + i) % 3 == 2: continue
            px, py = P(x + (k % 2) * .5, Y1 + .35, z0 + .55)
            s += cabeza(px, py, .78)
    # operario en el pasillo + gota gruesa hacia todos los niveles
    op, tip = operario(16.5, 13.5)
    r = random.Random(9)
    drops = ""
    for _ in range(90):
        # destino: un punto aleatorio en la cara +y de la batería
        tx, tz = r.uniform(8, 24), r.uniform(.8, top_z - .2)
        dest = P(tx, Y1 + .9, tz)
        t = r.uniform(.25, 1.0)
        bx = tip[0] + (dest[0] - tip[0]) * t + r.uniform(-6, 6)
        by = tip[1] + (dest[1] - tip[1]) * t + r.uniform(-6, 6)
        rad = r.uniform(2.2, 4.6)
        drops += (f'<circle cx="{bx:.1f}" cy="{by:.1f}" r="{rad:.1f}" fill="#5aa9e6" opacity="{r.uniform(.45,.85):.2f}"/>'
                  f'<circle cx="{bx-rad*.3:.1f}" cy="{by-rad*.3:.1f}" r="{rad*.3:.1f}" fill="#fff" opacity=".6"/>')
    s += drops + op
    return s

W, H_ = 580, 428
body = escena()
out = sys.argv[1] if len(sys.argv) > 1 else "iso-jaula.svg"
open(out, "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H_}" role="img" aria-label="Jaula: la nube debe llegar a todos los niveles">{body}</svg>')
print("ok")

"""Prueba estilo 'figura científica' (tipo BioRender): sujeto central, degradés suaves,
sin contornos, lupas con detalle ampliado y líneas punteadas."""
import random, sys

FONT = "font-family=\"Helvetica Neue, Arial, sans-serif\""

DEFS = """
<defs>
  <radialGradient id="gCuerpo" cx="42%" cy="38%" r="70%">
    <stop offset="0" stop-color="#e8955c"/><stop offset=".55" stop-color="#c2622f"/><stop offset="1" stop-color="#8f3f19"/>
  </radialGradient>
  <linearGradient id="gAla" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#b3552a"/><stop offset="1" stop-color="#7a3314"/>
  </linearGradient>
  <linearGradient id="gCola" x1="1" y1="1" x2="0" y2="0">
    <stop offset="0" stop-color="#8a3a17"/><stop offset="1" stop-color="#4f1f0b"/>
  </linearGradient>
  <radialGradient id="gCresta" cx="40%" cy="35%" r="75%">
    <stop offset="0" stop-color="#ff6b5e"/><stop offset="1" stop-color="#c62828"/>
  </radialGradient>
  <linearGradient id="gPico" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#ffc85a"/><stop offset="1" stop-color="#e08a12"/>
  </linearGradient>
  <linearGradient id="gPata" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#f5a623"/><stop offset="1" stop-color="#d98310"/>
  </linearGradient>
  <linearGradient id="gMetal" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#b8c4cc"/><stop offset=".5" stop-color="#eef2f4"/><stop offset="1" stop-color="#8d9ba4"/>
  </linearGradient>
  <radialGradient id="gGota" cx="35%" cy="30%" r="70%">
    <stop offset="0" stop-color="#d6ecff"/><stop offset=".45" stop-color="#6fb3ec"/><stop offset="1" stop-color="#2f7fc4"/>
  </radialGradient>
  <radialGradient id="gLupa" cx="50%" cy="45%" r="60%">
    <stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#eef6fb"/>
  </radialGradient>
  <filter id="fSombra" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="6"/></filter>
  <filter id="fSuave" x="-10%" y="-10%" width="120%" height="120%"><feDropShadow dx="0" dy="3" stdDeviation="4" flood-color="#000" flood-opacity=".12"/></filter>
</defs>"""

def gallina():
    """Gallina ponedora marrón, mirando a la derecha. Origen ≈ entre las patas, en el suelo. Alto ≈ 230."""
    s = '<ellipse cx="0" cy="4" rx="78" ry="10" fill="#000" opacity=".18" filter="url(#fSombra)"/>'
    # patas
    for x in (-18, 14):
        s += (f'<path d="M{x-4} -52 L{x-5} -8 Q{x-5} -2 {x-12} 0 L{x-22} 3 Q{x-6} 4 {x} 1 L{x+14} 4 Q{x+4} -1 {x+2} -6 L{x+4} -52 Z" fill="url(#gPata)"/>')
    # cola
    s += '<path d="M-70 -110 C-110 -130 -122 -175 -104 -205 C-92 -178 -82 -162 -66 -152 C-80 -186 -70 -214 -44 -222 C-50 -192 -44 -166 -30 -150 Z" fill="url(#gCola)"/>'
    s += '<path d="M-96 -196 C-92 -176 -84 -162 -70 -150 M-52 -210 C-54 -186 -48 -166 -36 -152" stroke="#a3502a" stroke-width="3" fill="none" opacity=".45" stroke-linecap="round"/>'
    # cuerpo
    s += ('<path d="M-84 -104 C-92 -150 -50 -170 -2 -156 C12 -196 36 -214 62 -210 C90 -206 102 -180 98 -154 '
          'C96 -134 90 -118 84 -104 C70 -62 34 -44 -6 -44 C-54 -44 -80 -66 -84 -104 Z" fill="url(#gCuerpo)"/>')
    # pecho claro
    s += '<path d="M40 -140 C74 -130 88 -104 76 -80 C62 -58 30 -50 6 -52 C40 -70 50 -104 40 -140 Z" fill="#f4c49c" opacity=".45"/>'
    # ala con plumas
    s += '<path d="M-64 -112 C-44 -142 8 -144 28 -112 C12 -80 -40 -72 -64 -112 Z" fill="url(#gAla)"/>'
    for i, (a, b) in enumerate([(-50, -96), (-30, -90), (-10, -88), (8, -92)]):
        s += f'<path d="M{a} {b} C{a+6} {b-10} {a+14} {b-12} {a+20} {b-8}" stroke="#e39a68" stroke-width="2.4" fill="none" opacity=".5" stroke-linecap="round"/>'
    # plumas del cuello (textura suave)
    r = random.Random(3)
    for _ in range(18):
        x, y = r.uniform(20, 80), r.uniform(-170, -120)
        s += f'<path d="M{x:.0f} {y:.0f} q5 7 10 0" stroke="#f0a877" stroke-width="2" fill="none" opacity=".35" stroke-linecap="round"/>'
    # cresta
    s += ('<path d="M44 -206 C40 -226 52 -234 58 -220 C58 -240 74 -244 76 -224 C82 -238 98 -232 92 -214 '
          'C100 -216 104 -206 96 -200 L52 -200 Z" fill="url(#gCresta)"/>')
    # pico
    s += '<path d="M96 -176 C108 -174 120 -168 126 -162 C118 -158 106 -156 96 -158 Z" fill="url(#gPico)"/>'
    s += '<path d="M97 -166 C106 -165 116 -163 124 -161" stroke="#c77a0e" stroke-width="1.4" fill="none" opacity=".7"/>'
    # narina
    s += '<ellipse cx="103" cy="-171" rx="2.4" ry="1.3" fill="#8a5a10"/>'
    # barbilla
    s += '<path d="M92 -154 C104 -150 104 -130 94 -128 C86 -132 84 -148 92 -154 Z" fill="url(#gCresta)"/>'
    # lóbulo auricular
    s += '<ellipse cx="62" cy="-158" rx="7" ry="9" fill="#f3d6c4" opacity=".9"/>'
    # ojo
    s += '<circle cx="78" cy="-178" r="8" fill="#f2a53a"/><circle cx="79" cy="-178" r="5.2" fill="#1d1d1d"/><circle cx="81" cy="-180.5" r="1.8" fill="#fff"/>'
    return s

def gota(x, y, r, op=1):
    return (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="url(#gGota)" opacity="{op:.2f}"/>')

def lanza(x, y, ang):
    """Boquilla del pulverizador; (x,y) = punta."""
    return (f'<g transform="translate({x} {y}) rotate({ang})">'
            f'<rect x="-150" y="-5" width="120" height="10" rx="5" fill="url(#gMetal)"/>'
            f'<path d="M-34 -10 L-4 -7 L-4 7 L-34 10 Z" fill="url(#gMetal)"/>'
            f'<rect x="-40" y="-11" width="8" height="22" rx="3" fill="#37474f"/>'
            f'<rect x="-190" y="-9" width="44" height="18" rx="8" fill="#2e7d32"/>'
            f'</g>')

def etiqueta(x, y, txt, anchor="middle", size=14, bold=True):
    lines = txt.split("\n")
    w = "700" if bold else "400"
    return "".join(f'<text x="{x}" y="{y + i*size*1.2:.0f}" {FONT} font-size="{size}" font-weight="{w}" fill="#263238" text-anchor="{anchor}">{l}</text>' for i, l in enumerate(lines))

def figura():
    W, H = 720, 460
    s = DEFS
    GX, GY = 380, 420   # posición de la gallina
    s += f'<g transform="translate({GX} {GY})">{gallina()}</g>'
    # boquilla a la izquierda-arriba apuntando a la cabeza; gota gruesa
    tip = (225, 190)
    s += lanza(*tip, 12)
    r = random.Random(7)
    head = (GX + 90, GY - 172)
    for _ in range(46):
        t = r.uniform(.05, 1)
        x = tip[0] + (head[0] - 12 - tip[0]) * t + r.uniform(-14, 14) * t
        y = tip[1] + (head[1] - tip[1]) * t + r.uniform(-16, 16) * t
        s += gota(x, y, r.uniform(3.4, 6.8), r.uniform(.75, 1))
    s += etiqueta(150, 70, "Gota gruesa\n> 100 µm")
    s += etiqueta(150, 110, "cae sobre ojos, narinas y plumas", size=12, bold=False)
    # lupa: detalle del ojo y la narina con gotas depositadas
    LX, LY, LR = 590, 150, 92
    ex, ey = GX + 88, GY - 172         # centro del detalle
    Z = 2.6
    s += f'<path d="M{ex} {ey-14} L{LX-LR*0.82:.0f} {LY-LR*0.57:.0f} M{ex+8} {ey+12} L{LX-LR*0.55:.0f} {LY+LR*0.83:.0f}" stroke="#455a64" stroke-width="1.6" stroke-dasharray="4 4" fill="none"/>'
    s += f'<circle cx="{ex}" cy="{ey}" r="{LR/Z:.0f}" fill="none" stroke="#455a64" stroke-width="1.6" stroke-dasharray="4 4"/>'
    s += f'<defs><clipPath id="cLupa"><circle cx="{LX}" cy="{LY}" r="{LR}"/></clipPath></defs>'
    s += f'<g filter="url(#fSuave)"><circle cx="{LX}" cy="{LY}" r="{LR+5}" fill="#fff"/></g>'
    s += f'<g clip-path="url(#cLupa)"><circle cx="{LX}" cy="{LY}" r="{LR}" fill="url(#gLupa)"/>'
    s += f'<g transform="translate({LX} {LY}) scale({Z}) translate({-ex} {-ey}) translate({GX} {GY})">{gallina()}</g>'
    for (dx, dy, rr) in [(-40, -18, 11), (-8, 30, 9), (22, -48, 8), (-58, 40, 10), (30, 36, 7), (-26, -58, 7)]:
        s += gota(LX + dx, LY + dy, rr)
    s += '</g>'
    s += f'<circle cx="{LX}" cy="{LY}" r="{LR}" fill="none" stroke="#b0bec5" stroke-width="2"/>'
    s += etiqueta(LX, LY + LR + 28, "Ojo y narinas:")
    s += etiqueta(LX, LY + LR + 46, "tracto respiratorio alto", size=12, bold=False)
    return W, H, s

W, H, body = figura()
out = sys.argv[1] if len(sys.argv) > 1 else "bio.svg"
open(out, "w", encoding="utf-8").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="Gota gruesa sobre ojos y narinas"><rect width="{W}" height="{H}" fill="#fff"/>{body}</svg>')
print("ok")

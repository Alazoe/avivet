"""Lámina de prueba estilo 'guía técnica' (línea fina gris + un acento):
íconos Tabler (MIT) + gallina e ilustración de preparación dibujadas con el mismo trazo."""
import re, sys, os

T = os.path.join(os.path.dirname(__file__), "package/icons/outline/")
GRIS, ACENTO, AZUL, FONDO = "#546e7a", "#2e7d32", "#1e88e5", "#eef2f3"
SW = 1.6

def tabler(nombre, x, y, size=44, color=GRIS):
    t = open(T + nombre + ".svg").read()
    inner = re.search(r"<svg[^>]*>(.*)</svg>", t, re.S).group(1)
    inner = re.sub(r'<path stroke="none" d="M0 0h24v24H0z" fill="none"\s*/>', "", inner)
    k = size / 24
    return (f'<g transform="translate({x} {y}) scale({k})" fill="none" stroke="{color}" stroke-width="{SW/k*1.25:.2f}" '
            f'stroke-linecap="round" stroke-linejoin="round">{inner}</g>')

def gallina_icono(x, y, size=44, color=GRIS):
    """Gallina en línea, 24×24, mismo trazo que Tabler."""
    k = size / 24
    return (f'<g transform="translate({x} {y}) scale({k})" fill="none" stroke="{color}" stroke-width="{SW/k*1.25:.2f}" stroke-linecap="round" stroke-linejoin="round">'
            '<path d="M4 9c-1.5-2-1-4.5.5-5 .5 1.5 1.3 2.3 2.5 2.6"/>'
            '<path d="M4.3 9.5c-.8 5 2.2 9 7.2 9s7.7-3.2 7.7-6.5c0-1.6-.5-2.8-.5-4.2 0-1.8 1-3 2.3-3.3l-1.3-1.2c-.4-1-1.3-1.6-2.4-1.6-1.6 0-2.8 1.3-2.8 3.1v1.6c-2.8-.8-6-.4-8.4 1.1"/>'
            '<path d="M8 12.5c1.8 1.6 4.4 1.8 6.4.4"/><path d="M10 18.5l-.5 3M14 18.2l.5 3.3"/>'
            '<path d="M14.8 2.3c.3-.8 1.2-1 1.6-.2.5-.6 1.4-.4 1.4.4"/><path d="M20.2 6.4l1.8.5-1.6.9"/>'
            '</g>')

def texto(x, y, t, size=11.5, color="#37474f", w=600, anchor="middle"):
    return "".join(f'<text x="{x}" y="{y+i*size*1.25:.0f}" font-family="Helvetica Neue, Arial, sans-serif" font-size="{size}" font-weight="{w}" fill="{color}" text-anchor="{anchor}">{l}</text>' for i, l in enumerate(t.split("\n")))

def fila_iconos(y0):
    items = [
        ("fridge", "Vacuna\n2–8 °C", GRIS), ("temperature-snow", "Agua destilada\nbajo 20 °C", GRIS),
        ("bucket-droplet", "Estabilizador\ncon colorante", GRIS), ("stopwatch", "Usar antes\nde 1 hora", ACENTO),
        ("eyeglass", "Antiparras,\nmascarilla, guantes", GRIS), ("bulb-off", "Luz\nbaja", GRIS),
        ("wind-off", "Sin ventilación\n+ 10 min", ACENTO), ("fence", "Aves\nen corral", GRIS),
        ("clipboard-check", "Registrar", GRIS), ("test-pipe", "PCR 5–7 d\nELISA 3 sem", GRIS),
    ]
    s = ""
    for i, (ic, lab, col) in enumerate(items):
        cx = 50 + i * 86
        s += f'<circle cx="{cx}" cy="{y0+26}" r="30" fill="{FONDO if col==GRIS else "#e8f5e9"}"/>'
        s += tabler(ic, cx - 20, y0 + 6, 40, col)
        s += texto(cx, y0 + 76, lab, 10.5)
    return s

def preparacion(ox, oy):
    """Frasco + jeringa inyectando estabilizador con colorante → bidón con la mezcla. Línea fina."""
    L = f'fill="none" stroke="{GRIS}" stroke-width="{SW}" stroke-linecap="round" stroke-linejoin="round"'
    s = f'<g transform="translate({ox} {oy})">'
    # sombra de apoyo
    s += f'<ellipse cx="250" cy="228" rx="230" ry="10" fill="{FONDO}"/>'
    # frasco de vacuna (vial) con pastilla liofilizada
    s += f'<path d="M70 118 h36 v10 q10 8 10 22 v62 q0 10 -10 10 h-36 q-10 0 -10 -10 v-62 q0 -14 10 -22 z" fill="#fff" {L}/>'
    s += f'<rect x="66" y="104" width="44" height="16" rx="3" fill="{FONDO}" {L}/>'
    s += f'<path d="M72 104 v-8 h32 v8" {L}/>'
    s += f'<rect x="64" y="162" width="48" height="26" fill="{FONDO}" stroke="none"/><path d="M64 162 h48 M64 188 h48" {L}/>'
    s += f'<path d="M70 210 q18 -10 36 0 v4 q0 6 -6 6 h-24 q-6 0 -6 -6 z" fill="#f7efe0" {L}/>'
    # jeringa atravesando el tapón, con solución azul
    s += f'<g transform="translate(88 100) rotate(-35)">'
    s += f'<path d="M0 0 v-18" {L}/>'
    s += f'<rect x="-9" y="-104" width="18" height="86" rx="3" fill="#fff" {L}/>'
    s += f'<rect x="-8" y="-60" width="16" height="41" fill="{AZUL}" opacity=".35" stroke="none"/>'
    for yy in range(-96, -24, 12): s += f'<path d="M-9 {yy} h6" {L}/>'
    s += f'<path d="M-15 -104 h30 M0 -104 v-26 M-10 -130 h20" {L}/>'
    s += '</g>'
    # flecha hacia el bidón
    s += f'<path d="M160 150 C200 120 240 120 272 138" fill="none" stroke="{ACENTO}" stroke-width="{SW+.4}" stroke-dasharray="5 5" stroke-linecap="round"/>'
    s += f'<path d="M262 128 l12 11 -15 4" fill="none" stroke="{ACENTO}" stroke-width="{SW+.4}" stroke-linecap="round" stroke-linejoin="round"/>'
    # bidón (agua destilada fría + estabilizador azul + vacuna)
    s += f'<path d="M300 96 h110 q16 0 16 16 v96 q0 16 -16 16 h-122 q-16 0 -16 -16 v-84 z" fill="#fff" {L}/>'
    s += f'<path d="M288 150 h138 v58 q0 16 -16 16 h-122 q-16 0 -16 -16 z" fill="{AZUL}" opacity=".22" stroke="none"/>'
    s += f'<path d="M288 150 q17 -6 34 0 t34 0 t34 0 t36 0" {L}/>'
    s += f'<path d="M340 96 v-14 q0 -8 8 -8 h34 q8 0 8 8 v14" {L}/>'
    s += f'<path d="M352 96 v-8 h26 v8" {L}/>'
    s += f'<rect x="296" y="72" width="22" height="16" rx="3" fill="{FONDO}" {L}/><path d="M307 88 v8" {L}/>'
    s += f'<path d="M304 114 v26 M312 114 v26" stroke="#fff" stroke-width="4" stroke-linecap="round"/>'
    # copos: agua fría
    s += tabler("snowflake", 432, 70, 26, AZUL)
    s += texto(90, 256, "Reconstituir con jeringa", 11.5)
    s += texto(357, 256, "Agua destilada fría + estabilizador,\nluego la vacuna", 11.5)
    s += '</g>'
    return s

W, H = 900, 560
body = f'<rect width="{W}" height="{H}" fill="#fff"/>'
body += gallina_icono(24, 18, 34, ACENTO) + texto(68, 42, "Vacunación por spray · íconos clave", 16, "#263238", 700, "start")
body += fila_iconos(70)
body += f'<path d="M24 196 H876" stroke="#e0e6e8"/>'
body += texto(24, 226, "Ilustración de paso clave · preparación de la vacuna", 13, "#263238", 700, "start")
body += preparacion(180, 262)
open(sys.argv[1] if len(sys.argv) > 1 else "lamina.svg", "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">{body}</svg>')
print("ok")

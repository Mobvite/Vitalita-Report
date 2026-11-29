"""Compone los wireflows de 4.4.2 a partir de los wireframes de 4.4.1.

Uso (desde la raíz del repositorio): python3 assets/diagrams/wireflow.py
Requiere Pillow. Las pantallas sin wireframe se dibujan como cajas punteadas.
"""
import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
FIGURES = ROOT / "assets/images/figures"
OUT = ROOT / "assets/images/ux"
W, H, GAP_X, GAP_Y, M = 760, 565, 330, 170, 40
INK, MUTED, PAPER = (31, 41, 55), (107, 114, 128), (243, 244, 246)


def font(size, bold=False):
    name = "Arial Bold.ttf" if bold else "Arial.ttf"
    return ImageFont.truetype(f"/System/Library/Fonts/Supplemental/{name}", size)


def centered(draw, xy, text, f, fill=INK, background=None):
    box = draw.multiline_textbbox(xy, text, font=f, anchor="mm", align="center", spacing=6)
    if background:
        draw.rectangle((box[0] - 8, box[1] - 6, box[2] + 8, box[3] + 6), fill=background)
    draw.multiline_text(xy, text, font=f, fill=fill, anchor="mm", align="center", spacing=6)


def dashed(draw, a, b, step=18):
    length = math.dist(a, b)
    for i in range(0, int(length), step * 2):
        t0, t1 = i / length, min(i + step, length) / length
        draw.line([(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t) for t in (t0, t1)], fill=MUTED, width=3)


def screen(canvas, draw, cell, source, title):
    x = M + cell[0] * (W + GAP_X)
    y = M + cell[1] * (H + GAP_Y)
    if source:
        image = Image.open(FIGURES / source).convert("RGB")
        image.thumbnail((W, H), Image.LANCZOS)
        canvas.paste(image, (x + (W - image.width) // 2, y + (H - image.height) // 2))
        draw.rectangle((x, y, x + W, y + H), outline=INK, width=2)
    else:
        draw.rectangle((x, y, x + W, y + H), fill=PAPER)
        corners = [(x, y), (x + W, y), (x + W, y + H), (x, y + H), (x, y)]
        for a, b in zip(corners, corners[1:]):
            dashed(draw, a, b)
        centered(draw, (x + W / 2, y + H / 2 - 40), title, font(38, True))
        centered(draw, (x + W / 2, y + H / 2 + 50), "Sin wireframe en 4.4.1", font(28), MUTED)
    return x, y


def arrow(draw, points, label, at=None):
    draw.line(points, fill=INK, width=5, joint="curve")
    (x0, y0), (x1, y1) = points[-2], points[-1]
    angle = math.atan2(y1 - y0, x1 - x0)
    head = [(x1, y1)] + [(x1 - 24 * math.cos(angle + d), y1 - 24 * math.sin(angle + d)) for d in (0.45, -0.45)]
    draw.polygon(head, fill=INK)
    if at is None:
        at = ((points[0][0] + points[-1][0]) / 2, (points[0][1] + points[-1][1]) / 2)
    centered(draw, at, label, font(28, True), background="white")


def flow(name, rows, screens, links):
    canvas = Image.new("RGB", (2 * M + 2 * W + GAP_X, 2 * M + rows * H + (rows - 1) * GAP_Y), "white")
    draw = ImageDraw.Draw(canvas)
    boxes = {key: screen(canvas, draw, cell, source, title) for key, cell, source, title in screens}

    def side(key, where):
        x, y = boxes[key]
        return {"left": (x, y + H / 2), "right": (x + W, y + H / 2),
                "top": (x + W / 2, y), "bottom": (x + W / 2, y + H)}[where]

    for origin, origin_side, target, target_side, label in links:
        arrow(draw, [side(origin, origin_side), side(target, target_side)], label)
    canvas.save(OUT / f"{name}.png", optimize=True)
    print(name, canvas.size)


flow("wireflow-caregiver", 3, [
    (1, (0, 0), "Wireframe1-prototipo.png", ""),
    (2, (1, 0), None, "Registro de cuidadora"),
    (3, (1, 1), None, "Registro del adulto mayor"),
    (4, (0, 1), "Wireframe2-prototipo.png", ""),
    (5, (0, 2), "Wireframe3-prototipo.png", ""),
], [
    (1, "right", 2, "left", "Pide crear\nuna cuenta"),
    (2, "bottom", 3, "top", "Envía sus datos"),
    (3, "left", 4, "right", "Guarda el\nadulto mayor"),
    (4, "bottom", 5, "top", "Revisa signos vitales y\nabre «Notas del paciente»"),
])

flow("wireflow-family", 2, [
    (1, (0, 0), "Wireframe2-prototipo.png", ""),
    (2, (1, 0), None, "Familiares e invitación"),
    (3, (1, 1), None, "Registro con código"),
    (4, (0, 1), None, "Panel familiar\nde solo lectura"),
], [
    (1, "right", 2, "left", "La cuidadora elige\n«Familiares»"),
    (2, "bottom", 3, "top", "El familiar recibe y abre\nel código de invitación"),
    (3, "left", 4, "right", "Completa\nsu registro"),
])

flow("wireflow-subscription", 3, [
    (1, (0, 0), None, "Planes"),
    (2, (0, 1), None, "Checkout"),
    (3, (1, 1), None, "Confirmación\ndel pago"),
    (4, (0, 2), None, "Rechazo del pago"),
], [
    (1, "bottom", 2, "top", "Elige un plan"),
    (2, "right", 3, "left", "Paga y se\naprueba"),
    (2, "bottom", 4, "top", "Paga y la pasarela\nrechaza el cobro"),
])

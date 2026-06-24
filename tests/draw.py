import math
import guify
from guify import draw, layout, container, widgets
from guify.types import Color, Size

# ─── State ────────────────────────────────────────────────────────────────────

_angle      = 0.0
_hue        = 0.0
_wave_phase = 0.0


# ─── Line ─────────────────────────────────────────────────────────────────────

@guify.testing.test
def test_line():
    layout.gap(Size(1.0, 0.3))
    draw.line(Size(0.0, 0.15), Size(1.0, 0.15), Color.White, thickness=0.002)
    draw.line(Size(0.0, 0.20), Size(1.0, 0.20), Color.Red,   thickness=0.004)
    draw.line(Size(0.0, 0.25), Size(1.0, 0.25), Color.Green, thickness=0.008)
    draw.line(Size(0.1, 0.05), Size(0.9, 0.28), Color.Blue,  thickness=0.006)
    widgets.text("Lignes : blanc (1px), rouge (2px), vert (4px), bleu diagonal")


# ─── Rect ─────────────────────────────────────────────────────────────────────

@guify.testing.test
def test_rect():
    layout.gap(Size(1.0, 0.35))
    draw.rect(Size(0.2, 0.15), Size(0.25, 0.2),  Color.White)
    draw.rect(Size(0.5, 0.15), Size(0.25, 0.2),  Color.Blue, thickness=0.05)
    draw.rect(Size(0.8, 0.15), Size(0.25, 0.2),  Color(255, 180, 0, 255), rounding=0.3, thickness=1.0)
    draw.rect(Size(0.35, 0.28), Size(0.5, 0.1),  Color(100, 200, 100, 180), thickness=1.0)
    widgets.text("Rects : filled · outline · arrondi · semi-transparent")


# ─── Rect Gradient ────────────────────────────────────────────────────────────

@guify.testing.test
def test_rect_gradient():
    layout.gap(Size(1.0, 0.35))
    draw.rect_gradient(
        Size(0.5, 0.175), Size(0.8, 0.3),
        Color(20,  20,  200, 255), Color(200, 20,  20,  255),
        Color(20,  200, 20,  255), Color(200, 200, 20,  255),
    )
    widgets.text("Gradient 4 coins : bleu / rouge / vert / jaune")


# ─── Circle ───────────────────────────────────────────────────────────────────

@guify.testing.test
def test_circle():
    layout.gap(Size(1.0, 0.35))
    draw.circle(Size(0.2, 0.175), 0.08, Color.White)
    draw.circle(Size(0.5, 0.175), 0.08, Color.Red,  thickness=0.05)
    draw.circle(Size(0.8, 0.175), 0.08, Color.Blue, thickness=0.15)
    widgets.text("Cercles : filled · outline fin · outline épais")


# ─── Ellipse ──────────────────────────────────────────────────────────────────

@guify.testing.test
def test_ellipse():
    layout.gap(Size(1.0, 0.35))
    draw.ellipse(Size(0.3, 0.175), Size(0.2, 0.1),  Color(180, 100, 255, 255))
    draw.ellipse(Size(0.7, 0.175), Size(0.15, 0.08), Color.Green, thickness=0.05)
    widgets.text("Ellipses : filled · outline")


# ─── Triangle ─────────────────────────────────────────────────────────────────

@guify.testing.test
def test_triangle():
    layout.gap(Size(1.0, 0.35))
    draw.triangle(Size(0.2, 0.05), Size(0.1, 0.3), Size(0.3, 0.3),  Color.White)
    draw.triangle(Size(0.5, 0.05), Size(0.4, 0.3), Size(0.6, 0.3),  Color.Red,  thickness=0.005)
    draw.triangle(Size(0.8, 0.05), Size(0.7, 0.3), Size(0.9, 0.3),  Color(255, 200, 0, 255))
    widgets.text("Triangles : filled blanc · outline rouge · filled jaune")


# ─── Ngon ─────────────────────────────────────────────────────────────────────

@guify.testing.test
def test_ngon():
    layout.gap(Size(1.0, 0.35))
    draw.ngon(Size(0.15, 0.175), 0.06, Color.White,          3)
    draw.ngon(Size(0.35, 0.175), 0.06, Color.Blue,           5)
    draw.ngon(Size(0.55, 0.175), 0.06, Color.Green,          6)
    draw.ngon(Size(0.75, 0.175), 0.06, Color(255, 100, 0, 255), 8)
    draw.ngon(Size(0.90, 0.175), 0.06, Color.Red,            12, thickness=0.05)
    widgets.text("Ngons : triangle · pentagone · hexagone · octogone · dodécagone outline")


# ─── Polyline / Polygon ───────────────────────────────────────────────────────

@guify.testing.test
def test_polyline():
    layout.gap(Size(1.0, 0.35))
    pts_open   = [Size(0.05, 0.1), Size(0.2, 0.3), Size(0.35, 0.08), Size(0.5, 0.28)]
    pts_closed = [Size(0.55, 0.05), Size(0.7, 0.05), Size(0.9, 0.2), Size(0.8, 0.32), Size(0.6, 0.3)]
    draw.polyline(pts_open,   Color.White,             closed=False, thickness=0.004)
    draw.polyline(pts_closed, Color(255, 150, 0, 255), closed=True,  thickness=0.004)
    draw.polygon([Size(0.55, 0.05), Size(0.7, 0.05), Size(0.9, 0.2),
                  Size(0.8, 0.32), Size(0.6, 0.3)],  Color(255, 150, 0, 80))
    widgets.text("Polyline ouverte · polyline fermée + polygon filled semi-transparent")


# ─── Bezier ───────────────────────────────────────────────────────────────────

@guify.testing.test
def test_bezier():
    layout.gap(Size(1.0, 0.35))
    draw.bezier_cubic(
        Size(0.05, 0.3), Size(0.2, 0.0), Size(0.5, 0.35), Size(0.7, 0.05),
        Color.White, thickness=0.004,
    )
    draw.bezier_quadratic(
        Size(0.1, 0.15), Size(0.5, 0.0), Size(0.9, 0.15),
        Color.Red, thickness=0.004,
    )
    widgets.text("Bézier cubique (blanc) · quadratique (rouge)")


# ─── Text ─────────────────────────────────────────────────────────────────────

@guify.testing.test
def test_draw_text():
    layout.gap(Size(1.0, 0.3))
    draw.text(Size(0.0, 0.0),  "Coin haut-gauche",  Color.White)
    draw.text(Size(0.0, 0.08), "Rouge",              Color.Red)
    draw.text(Size(0.0, 0.16), "Vert",               Color.Green)
    draw.text(Size(0.0, 0.24), "Bleu",               Color.Blue)
    widgets.text("draw.text positionné par Size relative")


# ─── Clip rect ────────────────────────────────────────────────────────────────

@guify.testing.test
def test_clip():
    layout.gap(Size(1.0, 0.35))
    draw.rect(Size(0.5, 0.175), Size(0.6, 0.3), Color(60, 60, 60, 255), thickness=0.02)
    with draw.clip(Size(0.5, 0.175), Size(0.6, 0.3)):
        draw.line(Size(0.0, 0.08),  Size(1.0, 0.27), Color.Red,   thickness=0.006)
        draw.line(Size(0.0, 0.15),  Size(1.0, 0.02), Color.Green, thickness=0.006)
        draw.circle(Size(0.5, 0.175), 0.25, Color.Blue)
    widgets.text("Clip rect : les primitives dépassant le cadre sont clippées")


# ─── Animation : cercle rotatif ───────────────────────────────────────────────

@guify.testing.test
def test_animated_circle():
    global _angle
    _angle += 0.02
    layout.gap(Size(1.0, 0.4))

    draw.circle(Size(0.5, 0.2), 0.15, Color(40, 40, 40, 255))

    ox = 0.5 + 0.12 * math.cos(_angle)
    oy = 0.2  + 0.12 * math.sin(_angle) * 0.6
    ox = max(0.0, min(1.0, ox))
    oy = max(0.0, min(1.0, oy))
    draw.circle(Size(ox, oy), 0.03, Color(255, 200, 50, 255))

    draw.line(Size(0.5, 0.2), Size(ox, oy), Color.White, thickness=0.003)
    widgets.text("Aiguille animée — cercle pivot avec orbiteur")


# ─── Animation : onde sinusoïdale ────────────────────────────────────────────

@guify.testing.test
def test_animated_wave():
    global _wave_phase
    _wave_phase += 0.05
    layout.gap(Size(1.0, 0.4))

    steps = 60
    pts = []
    for i in range(steps + 1):
        x = i / steps
        y = 0.2 + 0.12 * math.sin(_wave_phase + x * math.pi * 4)
        y = max(0.0, min(1.0, y))
        pts.append(Size(x, y))

    draw.polyline(pts, Color(100, 220, 255, 255), thickness=2.0)
    widgets.text("Onde sinusoïdale animée")


# ─── Interface complète ───────────────────────────────────────────────────────

@guify.testing.test
def test_draw_dashboard():
    global _hue, _angle
    _hue   = (_hue + 0.003) % 1.0
    _angle += 0.015

    h = _hue
    r = int((0.5 + 0.5 * math.sin(h * math.pi * 2 + 0.0)) * 255)
    g = int((0.5 + 0.5 * math.sin(h * math.pi * 2 + 2.094)) * 255)
    b = int((0.5 + 0.5 * math.sin(h * math.pi * 2 + 4.189)) * 255)
    cycle_color = Color(r, g, b, 255)

    layout.separator_text("Draw dashboard")

    with container.panel("##draw_dash", Size(1.0, 0.82)):
        layout.gap(Size(1.0, 0.95))

        draw.rect_gradient(
            Size(0.5, 0.5), Size(1.0, 1.0),
            Color(15, 15, 35, 255), Color(35, 15, 15, 255),
            Color(15, 35, 15, 255), Color(15, 15, 15, 255),
        )

        draw.polyline(
            [Size(0.05, 0.75), Size(0.2, 0.5), Size(0.4, 0.65),
             Size(0.6, 0.4), Size(0.8, 0.6), Size(0.95, 0.35)],
            Color(100, 220, 255, 200), closed=False, thickness=0.004,
        )

        draw.bezier_cubic(
            Size(0.05, 0.9), Size(0.3, 0.5),
            Size(0.7, 0.9), Size(0.95, 0.5),
            Color(255, 180, 50, 180), thickness=0.004,
        )

        for i in range(6):
            t = i / 6
            cx = 0.1 + t * 0.8
            draw.circle(Size(cx, 0.2), 0.035, Color(
                int(255 * (1 - t)), int(255 * t), 180, 220
            ))

        draw.ngon(Size(0.5, 0.55), 0.12, cycle_color, 6)
        draw.ngon(Size(0.5, 0.55), 0.10, Color(0, 0, 0, 200), 6)

        ox = 0.5 + 0.09 * math.cos(_angle)
        oy = 0.55 + 0.09 * math.sin(_angle) * 0.5
        ox = max(0.0, min(1.0, ox))
        oy = max(0.0, min(1.0, oy))
        draw.circle(Size(ox, oy), 0.016, Color.White)
        draw.line(Size(0.5, 0.55), Size(ox, oy), Color.White, thickness=0.002)

        draw.rect(Size(0.5, 0.5), Size(0.96, 0.92), Color(255, 255, 255, 20), thickness=0.005)

        draw.text(Size(0.02, 0.02), "Guify · draw dashboard", cycle_color)

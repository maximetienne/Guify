from imgui_bundle import imgui
from contextlib import contextmanager
from .types import Vec2, Size, Color, Image, Em

from .layout import vec2
from .input import Window

def _canvas():
    return imgui.get_window_draw_list()

def _col(color: Color) -> int:
    return imgui.color_convert_float4_to_u32(color.value)

def _pos(s: Size) -> Vec2:
    o = Window.content_origin()
    win = Window.position()
    p = vec2(s)
    return Vec2(win.x + o.x + p.x, win.y + o.y + p.y)

def _half(s: Size) -> Vec2:
    v = vec2(s)
    return Vec2(v.x * 0.5, v.y * 0.5)

def _thickness(t: float, s: Size) -> float:
    v = vec2(s)
    return max(1.0, min(v.x, v.y) * 0.5 * t)

def _tpx(t: float) -> float:
    avail = imgui.get_content_region_avail()
    return max(1.0, avail.x * t)


def line(p1: Size, p2: Size, color: Color, thickness: float = 0.002) -> None:
    _canvas().add_line(_pos(p1), _pos(p2), _col(color), _tpx(thickness))

def rect(position: Size, size: Size, color: Color, rounding: float = 0.0, thickness: float = 0.0) -> None:
    p = _pos(position)
    h = _half(size)
    p1, p2 = Vec2(p.x - h.x, p.y - h.y), Vec2(p.x + h.x, p.y + h.y)
    r = Em(rounding)
    if thickness >= 1.0:
        _canvas().add_rect_filled(p1, p2, _col(color), r)
    elif thickness > 0.0:
        _canvas().add_rect(p1, p2, _col(color), r, _thickness(thickness, size))
    else:
        _canvas().add_rect(p1, p2, _col(color), r, 1.0)

def rect_gradient(position: Size, size: Size,
                  top_left: Color, top_right: Color,
                  bot_left: Color, bot_right: Color) -> None:
    p = _pos(position)
    h = _half(size)
    p1, p2 = Vec2(p.x - h.x, p.y - h.y), Vec2(p.x + h.x, p.y + h.y)
    _canvas().add_rect_filled_multi_color(p1, p2, _col(top_left), _col(top_right), _col(bot_right), _col(bot_left))

def circle(position: Size, radius: float, color: Color, thickness: float = 0.0, segments: int = 0) -> None:
    p = _pos(position)
    r = vec2(Size(radius, 0)).x
    if thickness:
        _canvas().add_circle(p, r, _col(color), segments, r * thickness)
    else:
        _canvas().add_circle_filled(p, r, _col(color), segments)

def ellipse(position: Size, radius: Size, color: Color, angle: float = 0.0,
            thickness: float = 0.0, segments: int = 0) -> None:
    p = _pos(position)
    r = vec2(radius)
    if thickness:
        _canvas().add_ellipse(p, r, _col(color), angle, segments, min(r.x, r.y) * thickness)
    else:
        _canvas().add_ellipse_filled(p, r, _col(color), angle, segments)

def triangle(p1: Size, p2: Size, p3: Size, color: Color, thickness: float = 0.0) -> None:
    a, b, c = _pos(p1), _pos(p2), _pos(p3)
    if thickness:
        _canvas().add_triangle(a, b, c, _col(color), _tpx(thickness))
    else:
        _canvas().add_triangle_filled(a, b, c, _col(color))

def ngon(position: Size, radius: float, color: Color, sides: int, thickness: float = 0.0) -> None:
    p = _pos(position)
    r = vec2(Size(radius, 0)).x
    if thickness:
        _canvas().add_ngon(p, r, _col(color), sides, r * thickness)
    else:
        _canvas().add_ngon_filled(p, r, _col(color), sides)

def polyline(points: list[Size], color: Color, closed: bool = False, thickness: float = 0.002) -> None:
    flags = imgui.ImDrawFlags_.closed if closed else imgui.ImDrawFlags_.none
    _canvas().add_polyline([_pos(p) for p in points], _col(color), _tpx(thickness), flags)

def polygon(points: list[Size], color: Color) -> None:
    _canvas().add_convex_poly_filled([_pos(p) for p in points], _col(color))

def bezier_cubic(p1: Size, p2: Size, p3: Size, p4: Size, color: Color,
                 thickness: float = 0.002, segments: int = 0) -> None:
    _canvas().add_bezier_cubic(_pos(p1), _pos(p2), _pos(p3), _pos(p4), _col(color), _tpx(thickness), segments)

def bezier_quadratic(p1: Size, p2: Size, p3: Size, color: Color,
                     thickness: float = 0.002, segments: int = 0) -> None:
    _canvas().add_bezier_quadratic(_pos(p1), _pos(p2), _pos(p3), _col(color), _tpx(thickness), segments)

def text(position: Size, label: str, color: Color) -> None:
    _canvas().add_text(_pos(position), _col(color), label)

@contextmanager
def clip(position: Size, size: Size):
    p = _pos(position)
    h = _half(size)
    _canvas().push_clip_rect(Vec2(p.x - h.x, p.y - h.y), Vec2(p.x + h.x, p.y + h.y))
    try:
        yield
    finally:
        _canvas().pop_clip_rect()

def image(position: Size, size: Size, img: Image, color: Color = Color(255)):
    p = _pos(position)
    h = _half(size)
    _canvas().add_image(img.textureID, Vec2(p.x - h.x, p.y - h.y), Vec2(p.x + h.x, p.y + h.y), color)

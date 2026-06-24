from imgui_bundle import imgui
from contextlib import contextmanager
from . import theme
from .input import Window, Mouse
from .types import Size, Anchor, Vec2
from .application import App

def apply_anchor(anchor: float):
	id = App.create_id()
	last_w  = App.widgets.get(id, Vec2(0, 0)).x
	avail = Window.available().x
	if anchor != Anchor.Left:
		Mouse.set_positionx(anchor * avail - last_w * anchor)
	return id

def get_available_size() -> Size:
    avail  = Window.available()
    region = App.get_container_region()
    return Size(avail.x / region.x, avail.y / region.y)

def vec2(size: Size) -> Vec2:
	region = App.get_container_region()
	return Vec2(region.x * size.w, region.y * size.h)

@contextmanager
def push(
	padding       : Size = None,
	margin        : Size = None,
	window_margin : Size = None,
	item_padding  : Size = None,
	cell_padding  : Size = None,
	anchor        : float = Anchor.Left,
):
	a      = Window.available()
	pushed = 0

	def _push(var, s):
		nonlocal pushed
		p = Size._coerce(s)
		imgui.push_style_var(var, Vec2(a.x * p._w, a.y * p._h))
		pushed += 1

	if padding       is not None: _push(theme.Geometry.Frame.Padding,   padding)
	if margin        is not None: _push(theme.Geometry.Item.Margin,      margin)
	if window_margin is not None: _push(theme.Geometry.Window.Padding,   window_margin)
	if item_padding  is not None: _push(theme.Geometry.Item.Padding,     item_padding)
	if cell_padding  is not None: _push(theme.Geometry.Cell.Padding,     cell_padding)

	App.anchor = anchor
	try:
		yield
	finally:
		imgui.pop_style_var(pushed)
		App.anchor = Anchor.Left

# ─── Positionning ─────────────────────────────────────────────────────────────────────

def spacing() -> None:
	imgui.spacing()

def gap(size : Size = Size()) -> None:
	imgui.dummy(vec2(size))

def separator() -> None:
	imgui.separator()

def separator_text(text : str) -> None:
	imgui.separator_text(text)

def new_line() -> None:
	imgui.new_line()

def same_line(offset : float = 0.0, margin : float = 0.0) -> None:
	imgui.same_line(vec2(Size(offset, 0.0)).x, vec2(Size(margin, 0.0)).x)

def indent(offset : float = 0.0) -> None:
	imgui.indent(vec2(Size(offset, 0.0)).x)

def unindent(offset : float = 0.0) -> None:
	imgui.unindent(vec2(Size(offset, 0.0)).x)

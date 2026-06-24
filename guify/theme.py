from contextlib import contextmanager
from imgui_bundle import imgui, hello_imgui
from .types import Color, Vec2, Em, Em2

# ─── Geometry (StyleVar) ──────────────────────────────────────────────────────

class Geometry:
	"""Enum — imgui.StyleVar_ wrappers for push_style_var"""
	Alpha         = imgui.StyleVar_.alpha
	DisabledAlpha = imgui.StyleVar_.disabled_alpha
	LayoutAlign   = imgui.StyleVar_.layout_align

	class Window:
		"""Enum"""
		Padding    = imgui.StyleVar_.window_padding
		Rounding   = imgui.StyleVar_.window_rounding
		Border     = imgui.StyleVar_.window_border_size
		MinSize    = imgui.StyleVar_.window_min_size
		TitleAlign = imgui.StyleVar_.window_title_align

	class Child:
		"""Enum"""
		Rounding = imgui.StyleVar_.child_rounding
		Border   = imgui.StyleVar_.child_border_size

	class Popup:
		"""Enum"""
		Rounding = imgui.StyleVar_.popup_rounding
		Border   = imgui.StyleVar_.popup_border_size

	class Frame:
		"""Enum"""
		Padding  = imgui.StyleVar_.frame_padding
		Rounding = imgui.StyleVar_.frame_rounding
		Border   = imgui.StyleVar_.frame_border_size

	class Item:
		"""Enum"""
		Margin  = imgui.StyleVar_.item_spacing
		Padding = imgui.StyleVar_.item_inner_spacing

	class Cell:
		"""Enum"""
		Padding = imgui.StyleVar_.cell_padding

	class Scrollbar:
		"""Enum"""
		Size     = imgui.StyleVar_.scrollbar_size
		Rounding = imgui.StyleVar_.scrollbar_rounding
		Padding  = imgui.StyleVar_.scrollbar_padding

	class Grab:
		"""Enum"""
		MinSize  = imgui.StyleVar_.grab_min_size
		Rounding = imgui.StyleVar_.grab_rounding

	class Tab:
		"""Enum"""
		Rounding       = imgui.StyleVar_.tab_rounding
		Border         = imgui.StyleVar_.tab_border_size
		MinWidthBase   = imgui.StyleVar_.tab_min_width_base
		MinWidthShrink = imgui.StyleVar_.tab_min_width_shrink

	class TabBar:
		"""Enum"""
		Border       = imgui.StyleVar_.tab_bar_border_size
		OverlineSize = imgui.StyleVar_.tab_bar_overline_size

	class Table:
		"""Enum"""
		AngledHeadersAngle     = imgui.StyleVar_.table_angled_headers_angle
		AngledHeadersTextAlign = imgui.StyleVar_.table_angled_headers_text_align

	class Tree:
		"""Enum"""
		LinesSize     = imgui.StyleVar_.tree_lines_size
		LinesRounding = imgui.StyleVar_.tree_lines_rounding

	class Separator:
		"""Enum"""
		Size        = imgui.StyleVar_.separator_size
		TextBorder  = imgui.StyleVar_.separator_text_border_size
		TextAlign   = imgui.StyleVar_.separator_text_align
		TextPadding = imgui.StyleVar_.separator_text_padding

	class Image:
		"""Enum"""
		Rounding = imgui.StyleVar_.image_rounding
		Border   = imgui.StyleVar_.image_border_size

	class DragDrop:
		"""Enum"""
		TargetRounding = imgui.StyleVar_.drag_drop_target_rounding

	class Button:
		"""Enum"""
		TextAlign = imgui.StyleVar_.button_text_align

	class Selectable:
		"""Enum"""
		TextAlign = imgui.StyleVar_.selectable_text_align

	Indent           = imgui.StyleVar_.indent_spacing
	DockingSeparator = imgui.StyleVar_.docking_separator_size


# ─── Colors (Col) ─────────────────────────────────────────────────────────────

class Colors:
	"""Enum — imgui.Col_ wrappers for push_style_color"""
	CheckMark             = imgui.Col_.check_mark
	CheckboxBackground    = imgui.Col_.checkbox_selected_bg
	InputTextCursor       = imgui.Col_.input_text_cursor
	MenuBar               = imgui.Col_.menu_bar_bg
	DockingPreview        = imgui.Col_.docking_preview
	UnsavedMarker         = imgui.Col_.unsaved_marker
	NavCursor             = imgui.Col_.nav_cursor
	NavWindowingHighlight = imgui.Col_.nav_windowing_highlight

	class Text:
		"""Enum"""
		Default  = imgui.Col_.text
		Disabled = imgui.Col_.text_disabled
		Link     = imgui.Col_.text_link
		Selected = imgui.Col_.text_selected_bg

	class Window:
		"""Enum"""
		Background = imgui.Col_.window_bg

	class Child:
		"""Enum"""
		Background = imgui.Col_.child_bg

	class Popup:
		"""Enum"""
		Background = imgui.Col_.popup_bg

	class Border:
		"""Enum"""
		Default = imgui.Col_.border
		Shadow  = imgui.Col_.border_shadow

	class Frame:
		"""Enum"""
		Background        = imgui.Col_.frame_bg
		BackgroundHovered = imgui.Col_.frame_bg_hovered
		BackgroundActive  = imgui.Col_.frame_bg_active

	class Title:
		"""Enum"""
		Background          = imgui.Col_.title_bg
		BackgroundActive    = imgui.Col_.title_bg_active
		BackgroundCollapsed = imgui.Col_.title_bg_collapsed

	class Scrollbar:
		"""Enum"""
		Background   = imgui.Col_.scrollbar_bg
		Grab         = imgui.Col_.scrollbar_grab
		GrabHovered  = imgui.Col_.scrollbar_grab_hovered
		GrabActive   = imgui.Col_.scrollbar_grab_active

	class Slider:
		"""Enum"""
		Grab       = imgui.Col_.slider_grab
		GrabActive = imgui.Col_.slider_grab_active

	class Button:
		"""Enum"""
		Background = imgui.Col_.button
		Hovered    = imgui.Col_.button_hovered
		Active     = imgui.Col_.button_active

	class Header:
		"""Enum"""
		Background = imgui.Col_.header
		Hovered    = imgui.Col_.header_hovered
		Active     = imgui.Col_.header_active

	class Separator:
		"""Enum"""
		Default = imgui.Col_.separator
		Hovered = imgui.Col_.separator_hovered
		Active  = imgui.Col_.separator_active

	class ResizeGrip:
		"""Enum"""
		Default = imgui.Col_.resize_grip
		Hovered = imgui.Col_.resize_grip_hovered
		Active  = imgui.Col_.resize_grip_active

	class Tab:
		"""Enum"""
		Default          = imgui.Col_.tab
		Hovered          = imgui.Col_.tab_hovered
		Selected         = imgui.Col_.tab_selected
		SelectedOverline = imgui.Col_.tab_selected_overline
		Dimmed           = imgui.Col_.tab_dimmed
		DimmedSelected   = imgui.Col_.tab_dimmed_selected

	class Plot:
		"""Enum"""
		Lines            = imgui.Col_.plot_lines
		LinesHovered     = imgui.Col_.plot_lines_hovered
		Histogram        = imgui.Col_.plot_histogram
		HistogramHovered = imgui.Col_.plot_histogram_hovered

	class Table:
		"""Enum"""
		HeaderBackground = imgui.Col_.table_header_bg
		BorderStrong     = imgui.Col_.table_border_strong
		BorderLight      = imgui.Col_.table_border_light
		RowBackground    = imgui.Col_.table_row_bg
		RowBackgroundAlt = imgui.Col_.table_row_bg_alt

	class Tree:
		"""Enum"""
		Lines = imgui.Col_.tree_lines

	class DragDrop:
		"""Enum"""
		Target           = imgui.Col_.drag_drop_target
		TargetBackground = imgui.Col_.drag_drop_target_bg


# ─── Style defaults ───────────────────────────────────────────────────────────

class Style:
	"""Struct — default values in Em units"""
	_old_gui_scale: float = 1.0
	gui_scale:  float = 1.0
	font_scale: float = 1.0
	indent : float = 1.6

	class Window:
		"""Struct"""
		padding  : Vec2 = Vec2(0.77, 0.77)
		rounding : float        = 0.77
		border   : float        = 0

	class Frame:
		"""Struct"""
		padding  : Vec2 = Vec2(0.62, 0.31)
		rounding : float        = 0.46
		border   : float        = 0

	class Item:
		"""Struct"""
		spacing       : Vec2 = Vec2(0.62, 0.46)
		inner_spacing : Vec2 = Vec2(0.31, 0.31)

	class Scrollbar:
		"""Struct"""
		size     : float        = 0.92
		rounding : float        = 0.46
		padding  : float        = 0.15

	class Grab:
		"""Struct"""
		min_size : float = 0.77
		rounding : float = 0.46

	class Tab:
		"""Struct"""
		rounding : float = 0.46

	class Child:
		"""Struct"""
		rounding : float = 0.46
		border   : float = 0

	class Popup:
		"""Struct"""
		rounding : float = 0.62
		border   : float = 0


# ─── Color defaults ───────────────────────────────────────────────────────────

class Palette:
	"""Struct — default colors, edit freely"""
	primary   : Color = Color(0.08, 0.08, 0.10, 1.0)
	secondary : Color = Color(0.12, 0.12, 0.15, 1.0)
	popup     : Color = Color(0.10, 0.10, 0.13, 1.0)
	border    : Color = Color(0.25, 0.25, 0.30, 1.0)
	title     : Color = Color(0.06, 0.06, 0.08, 1.0)
	menu      : Color = Color(0.10, 0.10, 0.13, 1.0)
	separator : Color = Color(0.25, 0.25, 0.30, 0.6)

	class Widgets:
		"""Struct"""
		primary : Color = Color(0.18, 0.18, 0.22, 1.0)
		hovered : Color = Color(0.26, 0.26, 0.32, 1.0)
		clicked : Color = Color(0.34, 0.34, 0.42, 1.0)

	class Scrollbar:
		"""Struct"""
		primary : Color = Color(0.08, 0.08, 0.10, 1.0)
		grabbed : Color = Color(0.30, 0.30, 0.38, 1.0)
		hovered : Color = Color(0.38, 0.38, 0.46, 1.0)
		active  : Color = Color(0.46, 0.46, 0.54, 1.0)

	class Tab:
		"""Struct"""
		primary  : Color = Color(0.12, 0.12, 0.15, 1.0)
		hovered  : Color = Color(0.20, 0.20, 0.25, 1.0)
		selected : Color = Color(0.18, 0.18, 0.22, 1.0)


# ─── Apply ────────────────────────────────────────────────────────────────────
def apply():
	"""Apply Style and Palette to imgui. Call once per frame at most — never twice in the same frame."""
	style = imgui.get_style()

	style.font_scale_main = Style.font_scale

	scale = Style.gui_scale

	style.window_padding     = Em2(Style.Window.padding) * scale
	style.window_rounding    = Em(Style.Window.rounding)
	style.window_border_size = Style.Window.border

	style.frame_padding     = Em2(Style.Frame.padding) * scale
	style.frame_rounding    = Em(Style.Frame.rounding)
	style.frame_border_size = Style.Frame.border

	style.item_spacing       = Em2(Style.Item.spacing) * scale
	style.item_inner_spacing = Em2(Style.Item.inner_spacing) * scale

	style.scrollbar_size     = Em(Style.Scrollbar.size) * scale
	style.scrollbar_rounding = Em(Style.Scrollbar.rounding)
	style.scrollbar_padding  = Em(Style.Scrollbar.padding) * scale

	style.grab_min_size  = Em(Style.Grab.min_size) * scale
	style.grab_rounding  = Em(Style.Grab.rounding)

	style.tab_rounding = Em(Style.Tab.rounding)

	style.child_rounding    = Em(Style.Child.rounding)
	style.child_border_size = Style.Child.border

	style.popup_rounding    = Em(Style.Popup.rounding)
	style.popup_border_size = Style.Popup.border

	style.indent_spacing = Em(Style.indent) * scale

	def c(color: Color) -> imgui.ImVec4:
		return color.value

	style.set_color_(Colors.Window.Background,      c(Palette.primary))
	style.set_color_(Colors.Child.Background,       c(Palette.secondary))
	style.set_color_(Colors.Popup.Background,       c(Palette.popup))
	style.set_color_(Colors.Border.Default,         c(Palette.border))
	style.set_color_(Colors.Title.Background,       c(Palette.title))
	style.set_color_(Colors.Title.BackgroundActive, c(Palette.title))
	style.set_color_(Colors.MenuBar,                c(Palette.menu))
	style.set_color_(Colors.Separator.Default,      c(Palette.separator))

	style.set_color_(Colors.Frame.Background,        c(Palette.Widgets.primary))
	style.set_color_(Colors.Frame.BackgroundHovered, c(Palette.Widgets.hovered))
	style.set_color_(Colors.Frame.BackgroundActive,  c(Palette.Widgets.clicked))
	style.set_color_(Colors.Button.Background,       c(Palette.Widgets.primary))
	style.set_color_(Colors.Button.Hovered,          c(Palette.Widgets.hovered))
	style.set_color_(Colors.Button.Active,           c(Palette.Widgets.clicked))
	style.set_color_(Colors.Header.Background,       c(Palette.Widgets.primary))
	style.set_color_(Colors.Header.Hovered,          c(Palette.Widgets.hovered))
	style.set_color_(Colors.Header.Active,           c(Palette.Widgets.clicked))

	style.set_color_(Colors.Scrollbar.Background,  c(Palette.Scrollbar.primary))
	style.set_color_(Colors.Scrollbar.Grab,        c(Palette.Scrollbar.grabbed))
	style.set_color_(Colors.Scrollbar.GrabHovered, c(Palette.Scrollbar.hovered))
	style.set_color_(Colors.Scrollbar.GrabActive,  c(Palette.Scrollbar.active))

	style.set_color_(Colors.Tab.Default,  c(Palette.Tab.primary))
	style.set_color_(Colors.Tab.Hovered,  c(Palette.Tab.hovered))
	style.set_color_(Colors.Tab.Selected, c(Palette.Tab.selected))

# ─── Default themes ───────────────────────────────────────────────────────────

class Default:
	"""Enum — hello_imgui preset themes"""
	Dark          = hello_imgui.ImGuiTheme_.imgui_colors_dark
	Light         = hello_imgui.ImGuiTheme_.imgui_colors_light
	Classic       = hello_imgui.ImGuiTheme_.imgui_colors_classic
	Darcula       = hello_imgui.ImGuiTheme_.darcula
	DarculaDarker = hello_imgui.ImGuiTheme_.darcula_darker
	Gray          = hello_imgui.ImGuiTheme_.gray_variations
	GrayDarker    = hello_imgui.ImGuiTheme_.gray_variations_darker
	Microsoft     = hello_imgui.ImGuiTheme_.microsoft_style
	Cherry        = hello_imgui.ImGuiTheme_.cherry
	LightRounded  = hello_imgui.ImGuiTheme_.light_rounded
	SoDarkBlue    = hello_imgui.ImGuiTheme_.so_dark_accent_blue
	SoDarkYellow  = hello_imgui.ImGuiTheme_.so_dark_accent_yellow
	SoDarkRed     = hello_imgui.ImGuiTheme_.so_dark_accent_red
	BlackIsBlack  = hello_imgui.ImGuiTheme_.black_is_black
	WhiteIsWhite  = hello_imgui.ImGuiTheme_.white_is_white

def apply_default(theme: Default = Default.Darcula):
	hello_imgui.apply_theme(theme)


# ─── Temporary style context manager ─────────────────────────────────────────
@contextmanager
def push(*overrides: tuple[Colors | Geometry, object]):
	"""Context manager — auto push/pop style vars and colors"""
	n_vars   = 0
	n_colors = 0
	for key, val in overrides:
		if isinstance(key, imgui.StyleVar_):
			imgui.push_style_var(key, val)
			n_vars += 1
		else:
			imgui.push_style_color(key, val.value if isinstance(val, imgui.ImColor) else val)
			n_colors += 1
	try:
		yield
	finally:
		imgui.pop_style_var(n_vars)
		imgui.pop_style_color(n_colors)

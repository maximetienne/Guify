import math
from typing import Callable
from imgui_bundle import imgui
from . import theme
from . import layout
from .application import App
from .types import Color, Vec2, Vec4, Vec3, IVec2, IVec3, IVec4

def widget(func):
    def wrapper(*args, **kwargs):
        key = layout.apply_anchor(App.anchor)
        imgui.push_id(key)
        try:
            result = func(*args, **kwargs)
        finally:
            imgui.pop_id()
        App.push_widget_size(key)
        return result
    return wrapper


# ─── Flags ────────────────────────────────────────────────────────────────────

class Flags:
    class Input:
        Password       = imgui.InputTextFlags_.password
        ReadOnly       = imgui.InputTextFlags_.read_only
        AutoSelect     = imgui.InputTextFlags_.auto_select_all
        EnterReturns   = imgui.InputTextFlags_.enter_returns_true
        CharsDecimal   = imgui.InputTextFlags_.chars_decimal
        CharsHex       = imgui.InputTextFlags_.chars_hexadecimal
        CharsUppercase = imgui.InputTextFlags_.chars_uppercase
        NoHorizontal   = imgui.InputTextFlags_.no_horizontal_scroll

    class Slider:
        Logarithmic  = imgui.SliderFlags_.logarithmic
        NoRoundValue = imgui.SliderFlags_.no_round_to_format
        ClampOnInput = imgui.SliderFlags_.always_clamp

    class Selectable:
        AllowDoubleClick = imgui.SelectableFlags_.allow_double_click
        Disabled         = imgui.SelectableFlags_.disabled
        Highlight        = imgui.SelectableFlags_.highlight

    class TreeNode:
        Selected            = imgui.TreeNodeFlags_.selected
        Framed              = imgui.TreeNodeFlags_.framed
        DefaultOpen         = imgui.TreeNodeFlags_.default_open
        LabelSpanAllColumns = imgui.TreeNodeFlags_.label_span_all_columns
        DrawLinesNone       = imgui.TreeNodeFlags_.draw_lines_none

    class ColorEdit:
        NoAlpha      = imgui.ColorEditFlags_.no_alpha
        NoPicker     = imgui.ColorEditFlags_.no_picker
        NoInputs     = imgui.ColorEditFlags_.no_inputs
        NoLabel      = imgui.ColorEditFlags_.no_label
        Float        = imgui.ColorEditFlags_.float
        DisplayRGB   = imgui.ColorEditFlags_.display_rgb
        DisplayHSV   = imgui.ColorEditFlags_.display_hsv
        DisplayHex   = imgui.ColorEditFlags_.display_hex
        PickerHueBar = imgui.ColorEditFlags_.picker_hue_bar


# ─── Helpers ──────────────────────────────────────────────────────────────────

def _clamp(value, lo, hi):
    if math.isnan(value): return lo if lo is not None else 0.0
    if lo is not None: value = max(lo, value)
    if hi is not None: value = min(hi, value)
    return value

def _clamp_v(values, lo, hi):
    return tuple(_clamp(v, lo, hi) for v in values)

def _vec2(v) -> Vec2: return Vec2(v[0], v[1])
def _vec4(v) -> Vec4: return Vec4(v[0], v[1], v[2], v[3])


# ─── Text ─────────────────────────────────────────────────────────────────────

@widget
def text(label: str) -> None:
    imgui.text(label)

@widget
def text_colored(label: str, color: Color) -> None:
    imgui.text_colored(color.value, label)

@widget
def text_disabled(label: str) -> None:
    imgui.text_disabled(label)

@widget
def text_wrapped(label: str) -> None:
    imgui.text_wrapped(label)

@widget
def text_bullet(label: str) -> None:
    imgui.bullet_text(label)

@widget
def text_label(label: str, value: str) -> None:
    imgui.label_text(label, value)

# ─── Button ───────────────────────────────────────────────────────────────────

@widget
def button(label: str) -> bool:
    return imgui.button(label)

@widget
def button_small(label: str) -> bool:
    return imgui.small_button(label)

@widget
def button_arrow(label: str, direction: imgui.Dir = imgui.Dir_.right) -> bool:
    return imgui.arrow_button(label, direction)

@widget
def button_invisible(label: str, size: Vec2 = Vec2(0, 0)) -> bool:
    return imgui.invisible_button(label, size)

# ─── Checkbox ─────────────────────────────────────────────────────────────────

@widget
def checkbox(label: str, value: bool) -> bool:
    _, value = imgui.checkbox(label, value)
    return value

@widget
def radio(label: str, active: bool) -> bool:
    return imgui.radio_button(label, active)


# ─── Selectable ───────────────────────────────────────────────────────────────

@widget
def selectable(label: str, selected: bool = False, flags: int = 0) -> bool:
    _, selected = imgui.selectable(label, selected, flags)
    return selected


# ─── Input Text ───────────────────────────────────────────────────────────────

@widget
def input_text(label: str, value: str, flags: int = 0) -> str:
    _, value = imgui.input_text(label, value, flags)
    return value

@widget
def input_text_multiline(label: str, value: str, flags: int = 0) -> str:
    _, value = imgui.input_text_multiline(label, value, flags=flags)
    return value

@widget
def input_text_hint(label: str, hint: str, value: str, flags: int = 0) -> str:
    _, value = imgui.input_text_with_hint(label, hint, value, flags)
    return value


# ─── Input Numeric ────────────────────────────────────────────────────────────

@widget
def input_float(label: str, value: float, step: float = 0.0, step_fast: float = 0.0,
                format: str = "%.3f", min: float = None, max: float = None,
                flags: int = 0) -> float:
    _, value = imgui.input_float(label, value, step, step_fast, format, flags)
    return _clamp(value, min, max)

@widget
def input_float2(label: str, value: Vec2, min: float = None, max: float = None,
                 flags: int = 0) -> Vec2:
    _, value = imgui.input_float2(label, [*value], flags=flags)
    return _vec2(_clamp_v(value, min, max))

@widget
def input_float3(label: str, value: Vec3, min: float = None, max: float = None,
                 flags: int = 0) -> Vec3:
    _, value = imgui.input_float3(label, [*value], flags=flags)
    return _clamp_v(value, min, max)

@widget
def input_float4(label: str, value: Vec4, min: float = None, max: float = None,
                 flags: int = 0) -> Vec4:
    _, value = imgui.input_float4(label, [*value], flags=flags)
    return _vec4(_clamp_v(value, min, max))

@widget
def input_int(label: str, value: int, step: int = 1, step_fast: int = 100,
              min: int = None, max: int = None, flags: int = 0) -> int:
    _, value = imgui.input_int(label, value, step, step_fast, flags)
    return _clamp(value, min, max)

@widget
def input_int2(label: str, value: IVec2, min: int = None, max: int = None,
               flags: int = 0) -> IVec2:
    _, value = imgui.input_int2(label, [*value], flags)
    return _clamp_v(value, min, max)

@widget
def input_int3(label: str, value: IVec3, min: int = None, max: int = None,
               flags: int = 0) -> IVec3:
    _, value = imgui.input_int3(label, [*value], flags)
    return _clamp_v(value, min, max)

@widget
def input_int4(label: str, value: IVec4, min: int = None, max: int = None,
               flags: int = 0) -> IVec4:
    _, value = imgui.input_int4(label, [*value], flags)
    return _clamp_v(value, min, max)


# ─── Slider ───────────────────────────────────────────────────────────────────

@widget
def slider_float(label: str, value: float, min: float, max: float,
                 format: str = "%.3f", flags: int = 0) -> float:
    _, value = imgui.slider_float(label, value, min, max, format, flags)
    return value

@widget
def slider_float2(label: str, value: Vec2, min: float, max: float,
                  flags: int = 0) -> Vec2:
    _, value = imgui.slider_float2(label, [*value], min, max, flags=flags)
    return _vec2(value)

@widget
def slider_float3(label: str, value: Vec3, min: float, max: float,
                  flags: int = 0) -> Vec3:
    _, value = imgui.slider_float3(label, [*value], min, max, flags=flags)
    return tuple(value)

@widget
def slider_float4(label: str, value: Vec4, min: float, max: float,
                  flags: int = 0) -> Vec4:
    _, value = imgui.slider_float4(label, [*value], min, max, flags=flags)
    return _vec4(value)

@widget
def slider_int(label: str, value: int, min: int, max: int,
               flags: int = 0) -> int:
    _, value = imgui.slider_int(label, value, min, max, flags=flags)
    return value

@widget
def slider_int2(label: str, value: IVec2, min: int, max: int,
                flags: int = 0) -> IVec2:
    _, value = imgui.slider_int2(label, [*value], min, max, flags=flags)
    return tuple(value)

@widget
def slider_int3(label: str, value: IVec3, min: int, max: int,
                flags: int = 0) -> IVec3:
    _, value = imgui.slider_int3(label, [*value], min, max, flags=flags)
    return tuple(value)

@widget
def slider_int4(label: str, value: IVec4, min: int, max: int,
                flags: int = 0) -> IVec4:
    _, value = imgui.slider_int4(label, [*value], min, max, flags=flags)
    return tuple(value)

@widget
def slider_angle(label: str, value: float, min: float, max: float,
                 flags: int = 0) -> float:
    _, value = imgui.slider_angle(label, value, min, max, flags=flags)
    return value


# ─── Drag ─────────────────────────────────────────────────────────────────────

@widget
def drag_float(label: str, value: float, speed: float = 1.0,
               min: float = None, max: float = None,
               format: str = "%.3f", flags: int = 0) -> float:
    _, value = imgui.drag_float(label, value, speed,
                                min if min is not None else -math.inf,
                                max if max is not None else  math.inf, format, flags)
    return _clamp(value, min, max)

@widget
def drag_float2(label: str, value: Vec2, speed: float = 1.0,
                min: float = None, max: float = None, flags: int = 0) -> Vec2:
    _, value = imgui.drag_float2(label, [*value], speed,
                                 min if min is not None else -math.inf,
                                 max if max is not None else  math.inf, flags=flags)
    return _vec2(_clamp_v(value, min, max))

@widget
def drag_float3(label: str, value: Vec3, speed: float = 1.0,
                min: float = None, max: float = None, flags: int = 0) -> Vec3:
    _, value = imgui.drag_float3(label, [*value], speed,
                                 min if min is not None else -math.inf,
                                 max if max is not None else  math.inf, flags=flags)
    return _clamp_v(value, min, max)

@widget
def drag_float4(label: str, value: Vec4, speed: float = 1.0,
                min: float = None, max: float = None, flags: int = 0) -> Vec4:
    _, value = imgui.drag_float4(label, [*value], speed,
                                 min if min is not None else -math.inf,
                                 max if max is not None else  math.inf, flags=flags)
    return _vec4(_clamp_v(value, min, max))

@widget
def drag_int(label: str, value: int, speed: float = 1.0,
             min: int = None, max: int = None, flags: int = 0) -> int:
    _, value = imgui.drag_int(label, value, speed,
                              min if min is not None else -0x7fffffff,
                              max if max is not None else  0x7fffffff, flags=flags)
    return _clamp(value, min, max)

@widget
def drag_int2(label: str, value: IVec2, speed: float = 1.0,
              min: int = None, max: int = None, flags: int = 0) -> IVec2:
    _, value = imgui.drag_int2(label, [*value], speed,
                               min if min is not None else 0,
                               max if max is not None else 0, flags=flags)
    return _clamp_v(value, min, max)

@widget
def drag_int3(label: str, value: IVec3, speed: float = 1.0,
              min: int = None, max: int = None, flags: int = 0) -> IVec3:
    _, value = imgui.drag_int3(label, [*value], speed,
                               min if min is not None else 0,
                               max if max is not None else 0, flags=flags)
    return _clamp_v(value, min, max)

@widget
def drag_int4(label: str, value: IVec4, speed: float = 1.0,
              min: int = None, max: int = None, flags: int = 0) -> IVec4:
    _, value = imgui.drag_int4(label, [*value], speed,
                               min if min is not None else 0,
                               max if max is not None else 0, flags=flags)
    return _clamp_v(value, min, max)


# ─── Color ────────────────────────────────────────────────────────────────────

def _to_color(c: Color) -> list:
    return [c.value.x, c.value.y, c.value.z, c.value.w]

@widget
def color_edit3(label: str, value: Color, flags: int = 0) -> Color:
    _, v = imgui.color_edit3(label, _to_color(value)[:3], flags)
    return Color(v[0], v[1], v[2], 1.0)

@widget
def color_edit4(label: str, value: Color, flags: int = 0) -> Color:
    _, v = imgui.color_edit4(label, _to_color(value), flags)
    return Color(v[0], v[1], v[2], v[3])

@widget
def color_picker3(label: str, value: Color, flags: int = 0) -> Color:
    _, v = imgui.color_picker3(label, _to_color(value)[:3], flags)
    return Color(v[0], v[1], v[2], 1.0)

@widget
def color_picker4(label: str, value: Color, flags: int = 0) -> Color:
    _, v = imgui.color_picker4(label, _to_color(value), flags)
    return Color(v[0], v[1], v[2], v[3])

# ─── Combo ─────────────────────────────────────────────────────────────────────
@widget
def combo(label: str, selected: int, items: list, height: int = -1) -> int:
    if isinstance(items, list):
        _, selected = imgui.combo(label, selected, [str(i) for i in items], height)
        return selected
    else:
        raise TypeError("Not Supported for combo !")

@widget
def combo_map(label: str, selected: str, items: dict, height: int = -1) -> int:
    if isinstance(items, dict):
        keys = list(items.keys())
        idx = keys.index(selected) if selected in keys else 0
        _, idx = imgui.combo(label, idx, keys, height)
        return keys[idx]
    else:
        raise TypeError("Not Supported for combo !")

@widget
def boxlist(label: str, selected: int, items: list, height: int = -1) -> int:
    _, selected = imgui.list_box(label, selected, [str(i) for i in items], height)
    return selected

@widget
def combo_custom(label: str, selected: int, items: list, func: Callable[[int], None], flags: int = 0) -> int:
    if imgui.begin_combo(label, str(items[selected]), flags):
        for i in range(len(items)):
            is_selected = (i == selected)
            if imgui.selectable(f"##{i}", is_selected)[0]:
                selected = i
            if is_selected:
                imgui.set_item_default_focus()
            imgui.same_line()
            func(i)
        imgui.end_combo()
    return selected

@widget
def header(label: str, closable: bool = False, flags: Flags.TreeNode = 0):
    if closable:
        open, _ = imgui.collapsing_header(label, True, flags)
        return open
    return imgui.collapsing_header(label, flags)

# ─── Misc ─────────────────────────────────────────────────────────────────────

@widget
def progress_bar(fraction: float, label: str = "") -> None:
    imgui.progress_bar(fraction, overlay=label)
    
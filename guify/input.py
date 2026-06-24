from imgui_bundle import imgui
from .types import Vec2, ItemID

class Button:
    Left   = imgui.MouseButton_.left
    Right  = imgui.MouseButton_.right
    Middle = imgui.MouseButton_.middle

class Cursor:
    Arrow      = imgui.MouseCursor_.arrow
    TextInput  = imgui.MouseCursor_.text_input
    ResizeAll  = imgui.MouseCursor_.resize_all
    ResizeNS   = imgui.MouseCursor_.resize_ns
    ResizeEW   = imgui.MouseCursor_.resize_ew
    ResizeNESW = imgui.MouseCursor_.resize_nesw
    ResizeNWSE = imgui.MouseCursor_.resize_nwse
    Hand       = imgui.MouseCursor_.hand
    NotAllowed = imgui.MouseCursor_.not_allowed

    @staticmethod
    def set(cursor: int) -> None:
        imgui.set_mouse_cursor(cursor)

class Mouse:

    @staticmethod
    def position() -> Vec2:
        return imgui.get_mouse_pos()

    @staticmethod
    def set_position(position: Vec2) -> None:
        imgui.set_cursor_pos(position)
    
    @staticmethod
    def set_positionx(position: float) -> None:
        imgui.set_cursor_pos_x(position)
    
    @staticmethod
    def set_positiony(position: float) -> None:
        imgui.set_cursor_pos_y(position)
    
    @staticmethod
    def down(button: int = Button.Left) -> bool:
        return imgui.is_mouse_down(button)

    @staticmethod
    def clicked(button: int = Button.Left, repeat: bool = False) -> bool:
        return imgui.is_mouse_clicked(button, repeat)

    @staticmethod
    def double_clicked(button: int = Button.Left) -> bool:
        return imgui.is_mouse_double_clicked(button)

    @staticmethod
    def released(button: int = Button.Left) -> bool:
        return imgui.is_mouse_released(button)

    @staticmethod
    def released_delayed(button: int = Button.Left, delay: float = 0.0) -> bool:
        return imgui.is_mouse_released_with_delay(button, delay)

    @staticmethod
    def dragging(button: int = Button.Left, threshold: float = -1.0) -> bool:
        return imgui.is_mouse_dragging(button, threshold)

    @staticmethod
    def drag_delta(button: int = Button.Left, threshold: float = -1.0) -> Vec2:
        return imgui.get_mouse_drag_delta(button, threshold)

    @staticmethod
    def reset_drag_delta(button: int = Button.Left) -> None:
        imgui.reset_mouse_drag_delta(button)

    @staticmethod
    def hovering_rect(r_min: Vec2, r_max: Vec2, clip: bool = True) -> bool:
        return imgui.is_mouse_hovering_rect(r_min, r_max, clip)

    @staticmethod
    def pos_valid() -> bool:
        return imgui.is_mouse_pos_valid()

    @staticmethod
    def any_down() -> bool:
        return imgui.is_any_mouse_down()


class Key:
    # Navigation
    Tab          = imgui.Key.tab
    Left         = imgui.Key.left_arrow
    Right        = imgui.Key.right_arrow
    Up           = imgui.Key.up_arrow
    Down         = imgui.Key.down_arrow
    PageUp       = imgui.Key.page_up
    PageDown     = imgui.Key.page_down
    Home         = imgui.Key.home
    End          = imgui.Key.end
    Insert       = imgui.Key.insert
    Delete       = imgui.Key.delete
    Backspace    = imgui.Key.backspace
    Space        = imgui.Key.space
    Enter        = imgui.Key.enter
    Escape       = imgui.Key.escape
    # Modifiers
    LeftCtrl     = imgui.Key.left_ctrl
    LeftShift    = imgui.Key.left_shift
    LeftAlt      = imgui.Key.left_alt
    LeftSuper    = imgui.Key.left_super
    RightCtrl    = imgui.Key.right_ctrl
    RightShift   = imgui.Key.right_shift
    RightAlt     = imgui.Key.right_alt
    RightSuper   = imgui.Key.right_super
    ModCtrl      = imgui.Key.mod_ctrl
    ModShift     = imgui.Key.mod_shift
    ModAlt       = imgui.Key.mod_alt
    ModSuper     = imgui.Key.mod_super
    # Letters
    A = imgui.Key.a
    B = imgui.Key.b
    C = imgui.Key.c
    D = imgui.Key.d
    E = imgui.Key.e
    F = imgui.Key.f
    G = imgui.Key.g
    H = imgui.Key.h
    I = imgui.Key.i
    J = imgui.Key.j
    K = imgui.Key.k
    L = imgui.Key.l
    M = imgui.Key.m
    N = imgui.Key.n
    O = imgui.Key.o
    P = imgui.Key.p
    Q = imgui.Key.q
    R = imgui.Key.r
    S = imgui.Key.s
    T = imgui.Key.t
    U = imgui.Key.u
    V = imgui.Key.v
    W = imgui.Key.w
    X = imgui.Key.x
    Y = imgui.Key.y
    Z = imgui.Key.z
    # F-keys
    F1  = imgui.Key.f1
    F2  = imgui.Key.f2
    F3  = imgui.Key.f3
    F4  = imgui.Key.f4
    F5  = imgui.Key.f5
    F6  = imgui.Key.f6
    F7  = imgui.Key.f7
    F8  = imgui.Key.f8
    F9  = imgui.Key.f9
    F10 = imgui.Key.f10
    F11 = imgui.Key.f11
    F12 = imgui.Key.f12
    F13 = imgui.Key.f13
    F14 = imgui.Key.f14
    F15 = imgui.Key.f15
    F16 = imgui.Key.f16
    F17 = imgui.Key.f17
    F18 = imgui.Key.f18
    F19 = imgui.Key.f19
    F20 = imgui.Key.f20
    F21 = imgui.Key.f21
    F22 = imgui.Key.f22
    F23 = imgui.Key.f23
    F24 = imgui.Key.f24
    # Symbols
    Apostrophe   = imgui.Key.apostrophe
    Backslash    = imgui.Key.backslash
    Comma        = imgui.Key.comma
    Equal        = imgui.Key.equal
    GraveAccent  = imgui.Key.grave_accent
    LeftBracket  = imgui.Key.left_bracket
    Minus        = imgui.Key.minus
    Period       = imgui.Key.period
    RightBracket = imgui.Key.right_bracket
    Semicolon    = imgui.Key.semicolon
    Slash        = imgui.Key.slash
    Oem102       = imgui.Key.oem102
    # System
    CapsLock    = imgui.Key.caps_lock
    ScrollLock  = imgui.Key.scroll_lock
    NumLock     = imgui.Key.num_lock
    PrintScreen = imgui.Key.print_screen
    Pause       = imgui.Key.pause
    Menu        = imgui.Key.menu
    AppBack     = imgui.Key.app_back
    AppForward  = imgui.Key.app_forward
    # Keypad
    Keypad0        = imgui.Key.keypad0
    Keypad1        = imgui.Key.keypad1
    Keypad2        = imgui.Key.keypad2
    Keypad3        = imgui.Key.keypad3
    Keypad4        = imgui.Key.keypad4
    Keypad5        = imgui.Key.keypad5
    Keypad6        = imgui.Key.keypad6
    Keypad7        = imgui.Key.keypad7
    Keypad8        = imgui.Key.keypad8
    Keypad9        = imgui.Key.keypad9
    KeypadAdd      = imgui.Key.keypad_add
    KeypadSubtract = imgui.Key.keypad_subtract
    KeypadMultiply = imgui.Key.keypad_multiply
    KeypadDivide   = imgui.Key.keypad_divide
    KeypadDecimal  = imgui.Key.keypad_decimal
    KeypadEnter    = imgui.Key.keypad_enter
    KeypadEqual    = imgui.Key.keypad_equal
    # Gamepad
    GamepadStart       = imgui.Key.gamepad_start
    GamepadBack        = imgui.Key.gamepad_back
    GamepadFaceUp      = imgui.Key.gamepad_face_up
    GamepadFaceDown    = imgui.Key.gamepad_face_down
    GamepadFaceLeft    = imgui.Key.gamepad_face_left
    GamepadFaceRight   = imgui.Key.gamepad_face_right
    GamepadDpadUp      = imgui.Key.gamepad_dpad_up
    GamepadDpadDown    = imgui.Key.gamepad_dpad_down
    GamepadDpadLeft    = imgui.Key.gamepad_dpad_left
    GamepadDpadRight   = imgui.Key.gamepad_dpad_right
    GamepadL1          = imgui.Key.gamepad_l1
    GamepadR1          = imgui.Key.gamepad_r1
    GamepadL2          = imgui.Key.gamepad_l2
    GamepadR2          = imgui.Key.gamepad_r2
    GamepadL3          = imgui.Key.gamepad_l3
    GamepadR3          = imgui.Key.gamepad_r3
    GamepadLStickUp    = imgui.Key.gamepad_l_stick_up
    GamepadLStickDown  = imgui.Key.gamepad_l_stick_down
    GamepadLStickLeft  = imgui.Key.gamepad_l_stick_left
    GamepadLStickRight = imgui.Key.gamepad_l_stick_right
    GamepadRStickUp    = imgui.Key.gamepad_r_stick_up
    GamepadRStickDown  = imgui.Key.gamepad_r_stick_down
    GamepadRStickLeft  = imgui.Key.gamepad_r_stick_left
    GamepadRStickRight = imgui.Key.gamepad_r_stick_right


class Keyboard:
    @staticmethod
    def down(key: imgui.Key) -> bool:
        return imgui.is_key_down(key)

    @staticmethod
    def pressed(key: imgui.Key, repeat: bool = True) -> bool:
        return imgui.is_key_pressed(key, repeat)

    @staticmethod
    def released(key: imgui.Key) -> bool:
        return imgui.is_key_released(key)

    @staticmethod
    def chord_pressed(key_chord: int) -> bool:
        return imgui.is_key_chord_pressed(key_chord)


class Item:
    @staticmethod
    def hovered(flags: int = 0) -> bool:
        return imgui.is_item_hovered(flags)

    @staticmethod
    def active() -> bool:
        return imgui.is_item_active()

    @staticmethod
    def clicked(button: int = Button.Left) -> bool:
        return imgui.is_item_clicked(button)

    @staticmethod
    def focused() -> bool:
        return imgui.is_item_focused()

    @staticmethod
    def visible() -> bool:
        return imgui.is_item_visible()

    @staticmethod
    def edited() -> bool:
        return imgui.is_item_edited()

    @staticmethod
    def activated() -> bool:
        return imgui.is_item_activated()

    @staticmethod
    def deactivated() -> bool:
        return imgui.is_item_deactivated()

    @staticmethod
    def deactivated_after_edit() -> bool:
        return imgui.is_item_deactivated_after_edit()

    @staticmethod
    def toggled_open() -> bool:
        return imgui.is_item_toggled_open()

    @staticmethod
    def toggled_selection() -> bool:
        return imgui.is_item_toggled_selection()

    @staticmethod
    def any_hovered() -> bool:
        return imgui.is_any_item_hovered()

    @staticmethod
    def any_active() -> bool:
        return imgui.is_any_item_active()

    @staticmethod
    def any_focused() -> bool:
        return imgui.is_any_item_focused()

    @staticmethod
    def rect_visible(size: Vec2) -> bool:
        return imgui.is_rect_visible(size)

    @staticmethod
    def size() -> Vec2:
        return imgui.get_item_rect_size()

    @staticmethod
    def id() -> ItemID:
        return imgui.get_item_id()

class Window:

    class Flags:
        AnyWindow      = imgui.FocusedFlags_.any_window
        ChildWindows   = imgui.FocusedFlags_.child_windows
        RootWindow     = imgui.FocusedFlags_.root_window
        NoPopupHierarchy = imgui.FocusedFlags_.no_popup_hierarchy

    @staticmethod
    def position() -> Vec2:
        return imgui.get_window_pos()

    @staticmethod
    def size() -> Vec2:
        return imgui.get_window_size()

    @staticmethod
    def focused(flags: int = 0) -> bool:
        return imgui.is_window_focused(flags)

    @staticmethod
    def hovered(flags: int = 0) -> bool:
        return imgui.is_window_hovered(flags)

    @staticmethod
    def appearing() -> bool:
        return imgui.is_window_appearing()

    @staticmethod
    def collapsed() -> bool:
        return imgui.is_window_collapsed()

    @staticmethod
    def docked() -> bool:
        return imgui.is_window_docked()

    @staticmethod
    def available() -> Vec2:
        return imgui.get_content_region_avail()

    @staticmethod
    def content_origin() -> Vec2:
        return imgui.get_cursor_start_pos()


class Popup:
    @staticmethod
    def open(id: str, flags: int = 0) -> bool:
        return imgui.is_popup_open(id, flags)

from contextlib import contextmanager
from imgui_bundle import imgui
from . import layout
from .application import App

# ─── Flags ────────────────────────────────────────────────────────────────────

class Flags:
    """Enum — all container flags"""

    class Window:
        """Enum"""
        NoTitleBar       = imgui.WindowFlags_.no_title_bar
        NoResize         = imgui.WindowFlags_.no_resize
        NoMove           = imgui.WindowFlags_.no_move
        NoSavedSettings  = imgui.WindowFlags_.no_saved_settings
        NoMouseInputs    = imgui.WindowFlags_.no_mouse_inputs
        NoNavInputs      = imgui.WindowFlags_.no_nav_inputs
        NoDocking        = imgui.WindowFlags_.no_docking
        NoNav            = imgui.WindowFlags_.no_nav
        NoInputs         = imgui.WindowFlags_.no_inputs
        AlwaysAutoResize = imgui.WindowFlags_.always_auto_resize
        MenuBar          = imgui.WindowFlags_.menu_bar

    class Child:
        """Enum"""
        ResizeY = imgui.ChildFlags_.resize_y

    class Popup:
        """Enum"""
        AnyPopupId = imgui.PopupFlags_.any_popup_id
        AnyPopup   = imgui.PopupFlags_.any_popup

    class TabBar:
        """Enum"""
        AutoSelectNewTabs    = imgui.TabBarFlags_.auto_select_new_tabs
        TabListPopupButton   = imgui.TabBarFlags_.tab_list_popup_button
        NoTooltip            = imgui.TabBarFlags_.no_tooltip
        DrawSelectedOverline = imgui.TabBarFlags_.draw_selected_overline

        class Fitting:
            """Enum"""
            Shrink = imgui.TabBarFlags_.fitting_policy_shrink
            Scroll = imgui.TabBarFlags_.fitting_policy_scroll

    class TabItem:
        """Enum"""
        NoTooltip = imgui.TabItemFlags_.no_tooltip
        NoReorder = imgui.TabItemFlags_.no_reorder

    class TreeNode:
        """Enum"""
        Selected            = imgui.TreeNodeFlags_.selected
        Framed              = imgui.TreeNodeFlags_.framed
        DefaultOpen         = imgui.TreeNodeFlags_.default_open
        LabelSpanAllColumns = imgui.TreeNodeFlags_.label_span_all_columns
        DrawLinesNone       = imgui.TreeNodeFlags_.draw_lines_none

    class Selectable:
        """Enum"""
        AllowDoubleClick = imgui.SelectableFlags_.allow_double_click
        Disabled         = imgui.SelectableFlags_.disabled
        Highlight        = imgui.SelectableFlags_.highlight

    class Dock:
        """Enum"""
        NoDockingSplit = imgui.DockNodeFlags_.no_docking_split
        NoUndocking    = imgui.DockNodeFlags_.no_undocking

    class Table:
        """Enum"""
        Resizable = imgui.TableFlags_.resizable
        Hideable  = imgui.TableFlags_.hideable

        class Borders:
            """Enum"""
            InnerH = imgui.TableFlags_.borders_inner_h
            OuterH = imgui.TableFlags_.borders_outer_h
            InnerV = imgui.TableFlags_.borders_inner_v
            OuterV = imgui.TableFlags_.borders_outer_v
            H      = imgui.TableFlags_.borders_h
            V      = imgui.TableFlags_.borders_v
            Inner  = imgui.TableFlags_.borders_inner
            Outer  = imgui.TableFlags_.borders_outer
            All    = imgui.TableFlags_.borders

    class TableColumn:
        """Enum"""
        DefaultHide   = imgui.TableColumnFlags_.default_hide
        DefaultSort   = imgui.TableColumnFlags_.default_sort
        NoResize      = imgui.TableColumnFlags_.no_resize
        NoHide        = imgui.TableColumnFlags_.no_hide
        NoHeaderWidth = imgui.TableColumnFlags_.no_header_width
        IndentEnable  = imgui.TableColumnFlags_.indent_enable

        class Sort:
            """Enum"""
            NoAscending  = imgui.TableColumnFlags_.no_sort_ascending
            NoDescending = imgui.TableColumnFlags_.no_sort_descending

        class Status:
            """Enum — read-only, query column state"""
            IsVisible = imgui.TableColumnFlags_.is_visible
            IsSorted  = imgui.TableColumnFlags_.is_sorted
            IsHovered = imgui.TableColumnFlags_.is_hovered


# ─── Containers ───────────────────────────────────────────────────────────────

@contextmanager
def window(label: str, flags: Flags.Window = imgui.WindowFlags_.none):
    opened = imgui.begin(label, flags=flags)
    App.push_container_region()
    try:
        yield opened
    finally:
        imgui.end()
        App.pop_container_region()

@contextmanager
def panel(id: str, size: layout.Size = layout.Size(1.0, 0.0), child_flags: Flags.Child = 0, window_flags: Flags.Window = 0):
    visible = imgui.begin_child(id, layout.vec2(size), child_flags=child_flags, window_flags=window_flags)
    App.push_container_region()
    try:
        yield visible
    finally:
        imgui.end_child()
        App.pop_container_region()

def open_popup(id: str) -> None:
    imgui.open_popup(id)

def close_popup() -> None:
    imgui.close_current_popup()

@contextmanager
def popup(id: str, flags: Flags.Popup = 0):
    opened = imgui.begin_popup(id, flags)
    try:
        yield opened
    finally:
        if opened:
            imgui.end_popup()

@contextmanager
def popup_modal(label: str, open: bool = None, flags: Flags.Window = 0):
    if open is not None:
        opened, open = imgui.begin_popup_modal(label, open, flags)
    else:
        opened, open = imgui.begin_popup_modal(label, flags=flags)
    try:
        yield opened, open
    finally:
        if opened:
            imgui.end_popup()

@contextmanager
def main_menu_bar():
    opened = imgui.begin_main_menu_bar()
    try:
        yield opened
    finally:
        if opened:
            imgui.end_main_menu_bar()

@contextmanager
def menu_bar():
    opened = imgui.begin_menu_bar()
    try:
        yield opened
    finally:
        if opened:
            imgui.end_menu_bar()

@contextmanager
def menu(label: str, enabled: bool = True):
    opened = imgui.begin_menu(label, enabled)
    try:
        yield opened
    finally:
        if opened:
            imgui.end_menu()

@contextmanager
def tab_bar(id: str, flags: Flags.TabBar = 0):
    opened = imgui.begin_tab_bar(id, flags)
    try:
        yield opened
    finally:
        if opened:
            imgui.end_tab_bar()

@contextmanager
def tab_item(label: str, open: bool = None, flags: Flags.TabItem = 0):
    if open is not None:
        selected, open = imgui.begin_tab_item(label, open, flags)
    else:
        selected, open = imgui.begin_tab_item(label, flags=flags)
    try:
        yield selected, open
    finally:
        if selected:
            imgui.end_tab_item()

@contextmanager
def table(id: str, columns: int, flags: Flags.Table = 0,
          outer_size: layout.Size = layout.Size(), inner_width: float = 0.0):
    opened = imgui.begin_table(id, columns, flags, layout.vec2(outer_size), inner_width)
    if opened:
        App.push_container_region()
    try:
        yield opened
    finally:
        if opened:
            imgui.end_table()
            App.pop_container_region()

@contextmanager
def group():
    imgui.begin_group()
    try:
        yield
    finally:
        imgui.end_group()

@contextmanager
def tree(label: str, flags: Flags.TreeNode = 0):
    opened = imgui.tree_node_ex(label, flags)
    try:
        yield opened
    finally:
        if opened:
            imgui.tree_pop()

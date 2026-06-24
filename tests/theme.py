import guify
from guify import widgets, layout, container, theme, font, application
from guify.types import Color, Size
from guify.layout import Anchor

# ─── State ────────────────────────────────────────────────────────────────────

_preset_idx = 0
_presets = [
    ("Dark",         theme.Default.Dark),
    ("Light",        theme.Default.Light),
    ("Darcula",      theme.Default.Darcula),
    ("DarculaDarker",theme.Default.DarculaDarker),
    ("Gray",         theme.Default.Gray),
    ("Microsoft",    theme.Default.Microsoft),
    ("Cherry",       theme.Default.Cherry),
    ("SoDarkBlue",   theme.Default.SoDarkBlue),
    ("BlackIsBlack", theme.Default.BlackIsBlack),
    ("WhiteIsWhite", theme.Default.WhiteIsWhite),
]
_font_key = "FiraCode-Regular"

@application.load_fonts
def load_fonts():
    font.load("res/fonts/Fira_Code/FiraCode-Regular.ttf")
    font.load("res/fonts/Geist_Mono/GeistMono-Regular.ttf")
    font.load("res/fonts/Inter/Inter_18pt-Regular.ttf")
    font.load("res/fonts/JetBrains_Mono/JetBrainsMono-Regular.ttf")
    font.load("res/fonts/Lato/Lato-Regular.ttf")
    font.load("res/fonts/Open_Sans/OpenSans-Regular.ttf")
    font.load("res/fonts/Roboto/Roboto-Regular.ttf")
    font.load("res/fonts/Source_Code_Pro/SourceCodePro-Regular.ttf")

# ─── Style — géométrie et échelle ─────────────────────────────────────────────

@guify.testing.test
def test_style_geometry():
    global _font_key
    layout.separator_text("Échelle globale")
    theme.Style.gui_scale  = widgets.slider_float("gui_scale", theme.Style.gui_scale, 0.5, 5.0)
    theme.Style.font_scale = widgets.slider_float("font_scale", theme.Style.font_scale, 0.5, 5.0)
    theme.Style.indent     = widgets.slider_float("indent",     theme.Style.indent,     0.5, 5.0)

    layout.separator_text("Fonts")
    _font_key = widgets.combo_map("Font", _font_key, application.App.fonts)
    font.set(application.App.fonts[_font_key])

    layout.spacing()
    layout.separator_text("Window")
    wx = widgets.slider_float("Window.padding x", theme.Style.Window.padding.x, 0.0, 3.0)
    wy = widgets.slider_float("Window.padding y", theme.Style.Window.padding.y, 0.0, 3.0)
    theme.Style.Window.padding  = theme.Vec2(wx, wy)
    theme.Style.Window.rounding = widgets.slider_float("Window.rounding", theme.Style.Window.rounding, 0.0, 1.0)
    theme.Style.Window.border   = widgets.slider_float("Window.border",   theme.Style.Window.border,   0.0, 10.0)

    layout.spacing()
    layout.separator_text("Frame")
    fpx = widgets.slider_float("Frame.padding x", theme.Style.Frame.padding.x, 0.0, 3.0)
    fpy = widgets.slider_float("Frame.padding y", theme.Style.Frame.padding.y, 0.0, 3.0)
    theme.Style.Frame.padding  = theme.Vec2(fpx, fpy)
    theme.Style.Frame.rounding = widgets.slider_float("Frame.rounding", theme.Style.Frame.rounding, 0.0, 1.0)
    theme.Style.Frame.border   = widgets.slider_float("Frame.border",   theme.Style.Frame.border,   0.0, 10.0)

    layout.spacing()
    layout.separator_text("Item")
    isx = widgets.slider_float("Item.spacing x",       theme.Style.Item.spacing.x,       0.0, 3.0)
    isy = widgets.slider_float("Item.spacing y",       theme.Style.Item.spacing.y,       0.0, 3.0)
    iix = widgets.slider_float("Item.inner_spacing x", theme.Style.Item.inner_spacing.x, 0.0, 3.0)
    iiy = widgets.slider_float("Item.inner_spacing y", theme.Style.Item.inner_spacing.y, 0.0, 3.0)
    theme.Style.Item.spacing       = theme.Vec2(isx, isy)
    theme.Style.Item.inner_spacing = theme.Vec2(iix, iiy)

    layout.spacing()
    layout.separator_text("Grab / Scrollbar / Tab / Child / Popup")
    theme.Style.Grab.min_size      = widgets.slider_float("Grab.min_size",      theme.Style.Grab.min_size,      0.0, 10.0)
    theme.Style.Grab.rounding      = widgets.slider_float("Grab.rounding",      theme.Style.Grab.rounding,      0.0, 1.0)
    theme.Style.Scrollbar.size     = widgets.slider_float("Scrollbar.size",     theme.Style.Scrollbar.size,     0.0, 5.0)
    theme.Style.Scrollbar.rounding = widgets.slider_float("Scrollbar.rounding", theme.Style.Scrollbar.rounding, 0.0, 1.0)
    theme.Style.Tab.rounding       = widgets.slider_float("Tab.rounding",       theme.Style.Tab.rounding,       0.0, 1.0)
    theme.Style.Child.rounding     = widgets.slider_float("Child.rounding",     theme.Style.Child.rounding,     0.0, 1.0)
    theme.Style.Child.border       = widgets.slider_float("Child.border",       theme.Style.Child.border,       0.0, 10.0)
    theme.Style.Popup.rounding     = widgets.slider_float("Popup.rounding",     theme.Style.Popup.rounding,     0.0, 1.0)

    theme.apply()

    layout.spacing()
    layout.separator_text("Aperçu")
    widgets.text("Texte normal")
    widgets.text_disabled("Texte désactivé")
    widgets.button("Bouton")
    layout.same_line()
    widgets.checkbox("Case", False)
    widgets.slider_float("Slider aperçu", 0.5, 0.0, 1.0)
    widgets.input_text("Champ", "valeur")
    layout.spacing()
    with container.panel("##prev_panel", Size(1.0, 0.25)):
        widgets.text("Panel child")
        widgets.button("Bouton dans panel")
        widgets.slider_float("Slider dans panel", 0.3, 0.0, 1.0)
    layout.spacing()
    with container.tab_bar("##prev_tabs"):
        with container.tab_item("Tab A") as (sel, _):
            if sel:
                widgets.text("Contenu A")
        with container.tab_item("Tab B") as (sel, _):
            if sel:
                widgets.text("Contenu B")
    layout.spacing()
    with container.tree("Nœud tree (indent)") as opened:
        if opened:
            widgets.text("enfant 1")
            with container.tree("sous-nœud") as sub:
                if sub:
                    widgets.text("profondeur 2")


# ─── Palette — couleurs de fond et widgets ────────────────────────────────────

@guify.testing.test
def test_style_palette():
    layout.separator_text("Fond")
    theme.Palette.primary   = widgets.color_edit4("primary",   theme.Palette.primary)
    theme.Palette.secondary = widgets.color_edit4("secondary", theme.Palette.secondary)
    theme.Palette.popup     = widgets.color_edit4("popup",     theme.Palette.popup)
    theme.Palette.title     = widgets.color_edit4("title",     theme.Palette.title)
    theme.Palette.menu      = widgets.color_edit4("menu",      theme.Palette.menu)
    theme.apply()

    layout.spacing()
    layout.separator_text("Bordures / Séparateurs")
    theme.Palette.border    = widgets.color_edit4("border",    theme.Palette.border)
    theme.Palette.separator = widgets.color_edit4("separator", theme.Palette.separator)
    theme.apply()

    layout.spacing()
    layout.separator_text("Widgets")
    theme.Palette.Widgets.primary = widgets.color_edit4("Widgets.primary", theme.Palette.Widgets.primary)
    theme.Palette.Widgets.hovered = widgets.color_edit4("Widgets.hovered", theme.Palette.Widgets.hovered)
    theme.Palette.Widgets.clicked = widgets.color_edit4("Widgets.clicked", theme.Palette.Widgets.clicked)
    theme.apply()

    layout.spacing()
    layout.separator_text("Scrollbar")
    theme.Palette.Scrollbar.primary = widgets.color_edit4("Scrollbar.primary", theme.Palette.Scrollbar.primary)
    theme.Palette.Scrollbar.grabbed = widgets.color_edit4("Scrollbar.grabbed", theme.Palette.Scrollbar.grabbed)
    theme.Palette.Scrollbar.hovered = widgets.color_edit4("Scrollbar.hovered", theme.Palette.Scrollbar.hovered)
    theme.Palette.Scrollbar.active  = widgets.color_edit4("Scrollbar.active",  theme.Palette.Scrollbar.active)
    theme.apply()

    layout.spacing()
    layout.separator_text("Tabs")
    theme.Palette.Tab.primary  = widgets.color_edit4("Tab.primary",  theme.Palette.Tab.primary)
    theme.Palette.Tab.hovered  = widgets.color_edit4("Tab.hovered",  theme.Palette.Tab.hovered)
    theme.Palette.Tab.selected = widgets.color_edit4("Tab.selected", theme.Palette.Tab.selected)
    theme.apply()

    layout.spacing()
    layout.separator_text("Aperçu")
    with container.tab_bar("##palette_preview"):
        with container.tab_item("Onglet A") as (sel, _):
            if sel:
                widgets.button("Bouton")
                layout.same_line()
                widgets.button("Autre")
        with container.tab_item("Onglet B") as (sel, _):
            if sel:
                widgets.text_disabled("désactivé")
    with container.panel("##pal_panel", Size(1.0, 0.15)):
        widgets.text("Panel child")


# ─── Preset themes hello_imgui ────────────────────────────────────────────────

@guify.testing.test
def test_style_presets():
    global _preset_idx
    labels = [name for name, _ in _presets]
    _preset_idx = widgets.combo("Thème", _preset_idx, labels)
    theme.apply_default(_presets[_preset_idx][1])

    layout.spacing()
    layout.separator_text("Aperçu après preset")

    widgets.text("Texte normal")
    widgets.text_disabled("Texte désactivé")
    widgets.button("Bouton")
    layout.same_line()
    widgets.checkbox("Case", False)
    layout.same_line()
    widgets.slider_float("Slider", 0.5, 0.0, 1.0)
    widgets.input_text("Champ", "valeur")

    layout.spacing()
    with container.tab_bar("##preset_tabs"):
        with container.tab_item("A") as (sel, _):
            if sel:
                widgets.text("Onglet A sélectionné")
        with container.tab_item("B") as (sel, _):
            if sel:
                widgets.text("Onglet B")

    layout.spacing()
    with container.tree("Nœud tree") as opened:
        if opened:
            widgets.text("enfant 1")
            widgets.text("enfant 2")

    layout.spacing()
    with container.panel("##preset_panel", Size(1.0, 0.15)):
        widgets.text("Panel child — couleur secondaire")

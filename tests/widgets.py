import guify
from guify import widgets, layout, container, theme
from guify.types import Color, Size, Vec2
from guify.layout import Anchor

# ─── State ────────────────────────────────────────────────────────────────────

_text_val      = "hello"
_text_hint     = ""
_text_ml       = "ligne 1\nligne 2"
_bool_val      = False
_radio_val     = 0
_sel_val       = False
_float_val     = 0.5
_int_val       = 3
_float2_val    = Vec2(0.2, 0.8)
_int2_val      = (10, 20)
_slider_f      = 0.5
_slider_i      = 5
_drag_f        = 1.0
_drag_i        = 0
_color3        = Color(0.2, 0.6, 1.0, 1.0)
_color4        = Color(1.0, 0.4, 0.2, 0.8)
_combo_idx     = 0
_list_idx      = 0
_progress      = 0.0
_progress_dir  = 1


# ─── Text ─────────────────────────────────────────────────────────────────────

@guify.testing.test
def test_text():
    widgets.text("Texte simple")
    widgets.text_colored("Texte coloré", Color.Red)
    widgets.text_disabled("Texte désactivé")
    widgets.text_wrapped("Texte wrappé " * 10)
    widgets.text_bullet("Item bullet")
    widgets.text_label("Clé", "valeur")


# ─── Button ───────────────────────────────────────────────────────────────────

@guify.testing.test
def test_button():
    widgets.button("Bouton normal")
    layout.same_line()
    widgets.button_small("Petit")
    layout.same_line()
    widgets.button_arrow("##arrow")
    widgets.button_invisible("##invisible", Vec2(80, 24))
    widgets.text("(invisible ci-dessus)")


# ─── Checkbox / Radio ─────────────────────────────────────────────────────────

@guify.testing.test
def test_checkbox_radio():
    global _bool_val, _radio_val
    _bool_val  = widgets.checkbox("Activer", _bool_val)
    _radio_val = 0 if widgets.radio("Option A", _radio_val == 0) else _radio_val
    layout.same_line()
    _radio_val = 1 if widgets.radio("Option B", _radio_val == 1) else _radio_val
    layout.same_line()
    _radio_val = 2 if widgets.radio("Option C", _radio_val == 2) else _radio_val
    widgets.text(f"radio = {_radio_val}  |  checkbox = {_bool_val}")


# ─── Selectable ───────────────────────────────────────────────────────────────

@guify.testing.test
def test_selectable():
    global _sel_val
    _sel_val = widgets.selectable("Sélectionnable", _sel_val)
    widgets.text(f"sélectionné = {_sel_val}")


# ─── Input Text ───────────────────────────────────────────────────────────────

@guify.testing.test
def test_input_text():
    global _text_val, _text_hint, _text_ml
    _text_val  = widgets.input_text("Texte", _text_val)
    _text_hint = widgets.input_text_hint("Hint", "taper ici...", _text_hint)
    _text_ml   = widgets.input_text_multiline("Multiline", _text_ml)
    widgets.text(f"val = {_text_val!r}")


# ─── Input Numeric ────────────────────────────────────────────────────────────

@guify.testing.test
def test_input_numeric():
    global _float_val, _int_val, _float2_val, _int2_val
    _float_val  = widgets.input_float("Float", _float_val, min=0.0, max=1.0)
    _int_val    = widgets.input_int("Int", _int_val, min=0, max=100)
    _float2_val = widgets.input_float2("Vec2", _float2_val, min=2)
    _int2_val   = widgets.input_int2("IVec2", _int2_val)
    widgets.text(f"float={_float_val:.3f}  int={_int_val}")


# ─── Slider ───────────────────────────────────────────────────────────────────

@guify.testing.test
def test_slider():
    global _slider_f, _slider_i
    _slider_f = widgets.slider_float("Float [0-1]", _slider_f, 0.0, 1.0)
    _slider_i = widgets.slider_int("Int [0-10]", _slider_i, 0, 10)
    widgets.text(f"float={_slider_f:.3f}  int={_slider_i}")


# ─── Drag ─────────────────────────────────────────────────────────────────────

@guify.testing.test
def test_drag():
    global _drag_f, _drag_i
    _drag_f = widgets.drag_float("Float", _drag_f, speed=0.01, min=0.0, max=5.0)
    _drag_i = widgets.drag_int("Int",   _drag_i, speed=1.0,   max=50)
    widgets.text(f"float={_drag_f:.3f}  int={_drag_i}")


# ─── Color ────────────────────────────────────────────────────────────────────

@guify.testing.test
def test_color():
    global _color3, _color4
    _color3 = widgets.color_edit3("Edit RGB",  _color3)
    _color4 = widgets.color_edit4("Edit RGBA", _color4)
    _color3 = widgets.color_picker3("Picker RGB",  _color3)
    _color4 = widgets.color_picker4("Picker RGBA", _color4)


# ─── Combo / List ─────────────────────────────────────────────────────────────

@guify.testing.test
def test_combo():
    global _combo_idx, _list_idx
    items = ["Alpha", "Beta", "Gamma", "Delta"]
    _combo_idx = widgets.combo("Combo", _combo_idx, items)
    _list_idx  = widgets.boxlist("Liste",  _list_idx,  items)
    widgets.text(f"combo={items[_combo_idx]}  liste={items[_list_idx]}")


# ─── Header / Progress ────────────────────────────────────────────────────────

@guify.testing.test
def test_misc():
    global _progress, _progress_dir
    _progress += 0.005 * _progress_dir
    if _progress >= 1.0 or _progress <= 0.0:
        _progress_dir *= -1
    _progress = max(0.0, min(1.0, _progress))

    widgets.progress_bar(_progress, f"{_progress*100:.0f}%")
    opened = widgets.header("Collapsible header")
    if opened:
        widgets.text("contenu du header")


# ─── Mise en page avec layout.push ────────────────────────────────────────────

@guify.testing.test
def test_layout_anchors():
    with layout.push(anchor=Anchor.Left):
        widgets.button("Gauche")
    with layout.push(anchor=Anchor.Center):
        widgets.button("Centre")
    with layout.push(anchor=Anchor.Right):
        widgets.button("Droite")

    layout.spacing()
    layout.separator_text("Padding custom")
    with layout.push(padding=Size(0.02, 0.02)):
        widgets.button("Avec padding")

    layout.separator_text("Indentation")
    layout.indent(0.05)
    widgets.text("Indenté à 5%")
    layout.unindent(0.05)
    widgets.text("De retour à gauche")


# ─── Test complexe : formulaire dans un panel ─────────────────────────────────

@guify.testing.test
def test_form_in_panel():
    global _text_val, _float_val, _bool_val, _combo_idx

    layout.separator_text("Formulaire")
    with container.panel("##form", Size(1.0, 0.6)):
        _text_val  = widgets.input_text("Nom", _text_val)
        _float_val = widgets.input_float("Score", _float_val, min=0.0, max=100.0)
        _bool_val  = widgets.checkbox("Actif", _bool_val)
        _combo_idx = widgets.combo("Catégorie", _combo_idx, ["A", "B", "C"])

        layout.spacing()
        with layout.push(anchor=Anchor.Right):
            widgets.button("Enregistrer")
        layout.same_line()
        with layout.push(anchor=Anchor.Right):
            widgets.button("Annuler")

    layout.separator_text("Résumé")
    widgets.text(f"Nom    : {_text_val}")
    widgets.text(f"Score  : {_float_val:.2f}")
    widgets.text(f"Actif  : {_bool_val}")


# ─── Test complexe : tabs + tree imbriqués ────────────────────────────────────

@guify.testing.test
def test_tabs_and_tree():
    global _slider_f, _drag_f, _color4

    with container.tab_bar("##tabs_test"):
        with container.tab_item("Sliders") as (selected, _):
            if selected:
                layout.separator_text("Float")
                _slider_f = widgets.slider_float("Valeur", _slider_f, 0.0, 1.0)
                _drag_f   = widgets.drag_float("Drag",   _drag_f, 0.01, min=0.0, max=10.0)

        with container.tab_item("Couleurs") as (selected, _):
            if selected:
                _color4 = widgets.color_edit4("RGBA", _color4)
                widgets.color_picker4("Picker", _color4)

        with container.tab_item("Arbre") as (selected, _):
            if selected:
                with container.tree("Nœud racine") as opened:
                    if opened:
                        widgets.text("enfant 1")
                        widgets.text("enfant 2")
                        with container.tree("Sous-nœud") as sub:
                            if sub:
                                widgets.text("profondeur 2")
                                widgets.slider_float("Nested", _slider_f, 0.0, 1.0)


# ─── Test complexe : layout.push + panel + anchors combinés ──────────────────

@guify.testing.test
def test_layout_advanced():
    global _text_val, _float_val

    layout.separator_text("Header barre")
    with container.panel("##header_bar", Size(1.0, 0.08)):
        with layout.push(anchor=Anchor.Left):
            widgets.text_colored("Guify", Color.Blue)
        with layout.push(anchor=Anchor.Right):
            widgets.button("X")

    layout.spacing()
    layout.separator_text("Colonnes simulées (same_line)")

    with container.panel("##cols", Size(1.0, 0.25)):
        with container.panel("##col1", Size(0.48, 1.0)):
            widgets.text("Colonne gauche")
            _text_val = widgets.input_text("Champ", _text_val)
        layout.same_line()
        with container.panel("##col2", Size(0.48, 1.0)):
            widgets.text("Colonne droite")
            _float_val = widgets.slider_float("Ratio", _float_val, 0.0, 1.0)

    layout.spacing()
    layout.separator_text("Padding personnalisé")
    with layout.push(padding=Size(0.1, 0.1)):
        widgets.button("Bouton espacé")
        layout.same_line(margin=Size(0.2, 0.0))
        widgets.button("Bouton espacé 2")

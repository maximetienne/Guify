import guify
from guify import widgets, layout, container
from guify.types import Color, Size
from guify.layout import Anchor

# ─── State ────────────────────────────────────────────────────────────────────

_text_val   = "hello"
_float_val  = 0.5
_bool_val   = False
_combo_idx  = 0
_popup_open = False
_modal_open = False


# ─── Panel simple ─────────────────────────────────────────────────────────────

@guify.testing.test
def test_panel():
    with container.panel("##p1", Size(1.0, 0.3)):
        widgets.text("Contenu dans un panel")
        widgets.text("Ligne 2")
    widgets.text("En dehors du panel")


# ─── Panel imbriqué ───────────────────────────────────────────────────────────

@guify.testing.test
def test_panel_nested():
    with container.panel("##outer", Size(1.0, 0.5)):
        widgets.text("Panneau extérieur")
        layout.spacing()
        with container.panel("##inner_l", Size(0.48, 0.6)):
            widgets.text("Gauche")
            widgets.button("A")
        layout.same_line()
        with container.panel("##inner_r", Size(0.48, 0.6)):
            widgets.text("Droite")
            widgets.button("B")
    widgets.text("Hors du panel externe")


# ─── Panel redimensionnable ───────────────────────────────────────────────────

@guify.testing.test
def test_panel_resizable():
    with container.panel("##resizable", Size(1.0, 0.4),
                         child_flags=container.Flags.Child.ResizeY):
        widgets.text("Panel avec ResizeY — glisse le bas pour redimensionner")
        widgets.text_disabled("(drag la bordure basse)")


# ─── Tab bar simple ───────────────────────────────────────────────────────────

@guify.testing.test
def test_tab_bar():
    with container.tab_bar("##tabs"):
        with container.tab_item("Onglet A") as (sel, _):
            if sel:
                widgets.text("Contenu de A")
                widgets.button("Action A")
        with container.tab_item("Onglet B") as (sel, _):
            if sel:
                widgets.text("Contenu de B")
                widgets.button("Action B")
        with container.tab_item("Onglet C") as (sel, _):
            if sel:
                widgets.text("Contenu de C")
                widgets.text_disabled("(désactivé fictif)")


# ─── Tab bar avec flags ───────────────────────────────────────────────────────

@guify.testing.test
def test_tab_bar_flags():
    with container.tab_bar("##tabs_flags",
                           flags=container.Flags.TabBar.AutoSelectNewTabs):
        with container.tab_item("Info") as (sel, _):
            if sel:
                widgets.text("Informations générales")
        with container.tab_item("Config") as (sel, _):
            if sel:
                widgets.text("Paramètres de configuration")
        with container.tab_item("Logs") as (sel, _):
            if sel:
                widgets.text_disabled("Aucun log pour le moment")


# ─── Tree simple ──────────────────────────────────────────────────────────────

@guify.testing.test
def test_tree():
    with container.tree("Nœud A") as opened:
        if opened:
            widgets.text("enfant A1")
            widgets.text("enfant A2")
    with container.tree("Nœud B") as opened:
        if opened:
            widgets.text("enfant B1")
            with container.tree("Sous-nœud B2") as sub:
                if sub:
                    widgets.text("profondeur 2")


# ─── Tree avec flags ──────────────────────────────────────────────────────────

@guify.testing.test
def test_tree_flags():
    with container.tree("DefaultOpen", flags=container.Flags.TreeNode.DefaultOpen) as opened:
        if opened:
            widgets.text("Ce nœud est ouvert par défaut")
            widgets.button("Action")
    with container.tree("Framed", flags=container.Flags.TreeNode.Framed) as opened:
        if opened:
            widgets.text("Ce nœud est encadré (style collapsing header)")


# ─── Group ────────────────────────────────────────────────────────────────────

@guify.testing.test
def test_group():
    with container.group():
        widgets.text("Groupe gauche")
        widgets.button("G1")
        widgets.button("G2")
    layout.same_line(margin=Size(0.05, 0.0))
    with container.group():
        widgets.text("Groupe droite")
        widgets.button("D1")
        widgets.button("D2")
    widgets.text("Les groupes permettent de traiter plusieurs widgets comme un bloc")


# ─── Popup ────────────────────────────────────────────────────────────────────

@guify.testing.test
def test_popup():
    global _popup_open
    if widgets.button("Ouvrir popup"):
        _popup_open = True
    if _popup_open:
        container.open_popup("##popup_test")
        _popup_open = False
    with container.popup("##popup_test"):
        widgets.text("Contenu du popup")
        widgets.text_disabled("Cliquer en dehors pour fermer")
        if widgets.button("Fermer"):
            container.close_popup()


# ─── Popup modal ──────────────────────────────────────────────────────────────

@guify.testing.test
def test_popup_modal():
    global _modal_open
    if widgets.button("Ouvrir modal"):
        _modal_open = True
    if _modal_open:
        container.open_popup("Confirmation##modal")
    with container.popup_modal("Confirmation##modal") as (opened, _):
        if opened:
            widgets.text("Êtes-vous sûr ?")
            layout.spacing()
            with layout.push(anchor=Anchor.Right):
                if widgets.button("Confirmer"):
                    _modal_open = False
                    container.close_popup()
            layout.same_line()
            with layout.push(anchor=Anchor.Right):
                if widgets.button("Annuler"):
                    _modal_open = False
                    container.close_popup()


# ─── Table ────────────────────────────────────────────────────────────────────

@guify.testing.test
def test_table():
    from imgui_bundle import imgui
    with container.table("##tbl", 3,
                         flags=container.Flags.Table.Resizable |
                               container.Flags.Table.Borders.All):
        imgui.table_setup_column("Nom")
        imgui.table_setup_column("Valeur")
        imgui.table_setup_column("Statut")
        imgui.table_headers_row()

        for name, val, status in [
            ("Alpha", "1.0", "OK"),
            ("Beta",  "2.5", "Warn"),
            ("Gamma", "0.0", "Err"),
        ]:
            imgui.table_next_row()
            imgui.table_set_column_index(0); widgets.text(name)
            imgui.table_set_column_index(1); widgets.text(val)
            imgui.table_set_column_index(2); widgets.text(status)


# ─── Interface complète : sidebar + contenu ───────────────────────────────────

@guify.testing.test
def test_sidebar_layout():
    global _text_val, _float_val, _bool_val, _combo_idx

    with container.panel("##app", Size(1.0, 0.88)):
        with container.panel("##sidebar", Size(0.25, 1.0)):
            layout.separator_text("Navigation")
            widgets.button("Accueil")
            widgets.button("Profil")
            widgets.button("Réglages")
            layout.spacing()
            layout.separator_text("Infos")
            widgets.text_label("Ver.", "1.0.0")
            widgets.text_label("FPS", "60")

        layout.same_line()

        with container.panel("##content", Size(1.0, 1.0)):
            layout.separator_text("Formulaire")
            _text_val  = widgets.input_text("Nom", _text_val)
            _float_val = widgets.slider_float("Score", _float_val, 0.0, 1.0)
            _bool_val  = widgets.checkbox("Actif", _bool_val)
            _combo_idx = widgets.combo("Type", _combo_idx, ["A", "B", "C"])
            layout.spacing()
            with layout.push(anchor=Anchor.Right):
                widgets.button("Enregistrer")

            layout.separator_text("Résumé")
            with container.tab_bar("##resume_tabs"):
                with container.tab_item("Données") as (sel, _):
                    if sel:
                        widgets.text(f"Nom   : {_text_val}")
                        widgets.text(f"Score : {_float_val:.2f}")
                        widgets.text(f"Actif : {_bool_val}")
                with container.tab_item("Arbre") as (sel, _):
                    if sel:
                        with container.tree("Détails") as opened:
                            if opened:
                                widgets.text_label("Nom", _text_val)
                                widgets.text_label("Score", f"{_float_val:.2f}")

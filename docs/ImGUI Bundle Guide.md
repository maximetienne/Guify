# ImGUI Bundle Guide

> Version basée sur Dear ImGui Bundle (doc Jun 2026) • Python-first • Desktop / Web / Mobile

---

## Table des matières

1. [Concepts fondamentaux](#1-concepts-fondamentaux)
2. [Installation & structure de projet](#2-installation--structure-de-projet)
3. [Anatomie d'une application](#3-anatomie-dune-application)
4. [Widgets de base](#4-widgets-de-base)
5. [Positionnement & Layout](#5-positionnement--layout)
6. [Tailles & DPI Scaling](#6-tailles--dpi-scaling)
7. [Thèmes & Style](#7-thèmes--style)
8. [Containers](#8-containers)
9. [Fonts & Icônes](#9-fonts--icônes)
10. [Add-ons essentiels](#10-add-ons-essentiels)
11. [Widgets supplémentaires](#11-widgets-supplémentaires)
12. [Patterns courants](#12-patterns-courants)
13. [Aide-mémoire rapide](#13-aide-mémoire-rapide)

---

## 1. Concepts fondamentaux

### Immediate Mode GUI

ImGui est **immediate mode** : la fonction `gui()` est appelée **chaque frame**. Aucun widget tree, aucun callback, aucune synchronisation d'état. Le code lit comme un livre.

```python
counter = 0

def gui():
    global counter
    imgui.text(f"Counter = {counter}")
    if imgui.button("Incrémenter"):
        counter += 1
    _, counter = imgui.slider_int("Valeur", counter, 0, 100)
```

### Règle Begin/End

Beaucoup de fonctions viennent par paires :

```python
# begin_* retourne True si visible → appeler end_* UNIQUEMENT si True
if imgui.begin_menu("Fichier"):
    if imgui.menu_item("Ouvrir"):
        open_file()
    imgui.end_menu()

# EXCEPTION : begin() / end() — toujours appeler end() même si begin() retourne False
if imgui.begin("Ma Fenêtre"):
    imgui.text("Contenu")
imgui.end()  # toujours appelé
```

**Python : context managers (recommandé — pas de risque d'oublier end()) :**

```python
from imgui_bundle import imgui, imgui_ctx

with imgui_ctx.begin("Ma Fenêtre") as opened:
    if opened:
        imgui.text("Contenu")
# end() appelé automatiquement, même en cas d'exception
```

### Système d'IDs — `##`, `###` et push/pop

C'est le concept le plus important à comprendre. ImGui identifie chaque widget par un **ID** calculé depuis son label. Deux widgets avec le même label dans le même scope entrent en conflit (le second sera ignoré ou se comportera de façon imprévisible).

#### Le séparateur `##` — label visible ≠ ID

`##` coupe le label en deux : **la partie gauche est affichée, la partie droite sert uniquement à l'ID.**

```python
# Problème : deux boutons "OK" dans le même scope → conflit d'ID
imgui.button("OK")   # ID = hash("OK")
imgui.button("OK")   # ID = hash("OK") → CONFLIT, le second widget est ignoré

# Solution avec ## : même affichage "OK", IDs différents
imgui.button("OK##confirmer")   # affiché: "OK"  — ID = hash("OK##confirmer")
imgui.button("OK##annuler")     # affiché: "OK"  — ID = hash("OK##annuler")

# Cas typique : champ input sans label visible
imgui.input_text("##search", search_text)   # affiché: rien — ID = hash("##search")

# Autre cas : bouton flèche sans texte
imgui.arrow_button("##left", imgui.Dir_.left)   # affiché: ← — ID = hash("##left")
```

#### Le séparateur `###` — ID fixe indépendant du label

`###` inverse la logique : **la partie droite définit l'ID, et la partie gauche peut changer librement** sans perturber l'état du widget (position de scroll, focus, etc.).

```python
# La fenêtre garde son état (position, taille) même si le titre change
titre = f"Résultats ({len(results)} items)###ResultsWindow"
imgui.begin(titre)
# → affiché: "Résultats (42 items)"  mais ID toujours = hash("ResultsWindow")
```

#### `push_id` / `pop_id` — scope d'ID pour les listes

Quand tu génères des widgets dynamiquement (boucle, liste d'entités…), chaque itération produit les mêmes labels → conflits. `push_id` crée un **scope d'ID** : tous les IDs des widgets enfants sont préfixés par cet ID.

```python
# SANS push_id — tous les boutons "Supprimer" ont le même ID → bug
for item in items:
    imgui.text(item.name)
    imgui.button("Supprimer")  # ID identique à chaque itération → CONFLIT

# AVEC push_id(int) — scope par index
for i, item in enumerate(items):
    imgui.push_id(i)           # scope = "0/", "1/", "2/"...
    imgui.text(item.name)
    imgui.button("Supprimer")  # IDs = "0/Supprimer", "1/Supprimer"...
    imgui.pop_id()

# AVEC push_id(str) — scope par nom
for item in items:
    imgui.push_id(item.id)     # scope = "item_01/", "item_02/"...
    imgui.button("Éditer")
    imgui.button("Supprimer")
    imgui.pop_id()

# push_id accepte aussi un objet Python (utilise son id())
imgui.push_id(my_object)
```

> **Règle pratique :**
> - Tu as des widgets répétés dans une boucle → `push_id(i)` ou `push_id(item.id)`
> - Tu veux cacher le label d'un widget → `##mon_id`
> - Tu veux un titre de fenêtre dynamique sans perdre son état → `###id_fixe`

### Retours des widgets en Python

En C++ les fonctions modifient les paramètres par pointeur. En Python, elles retournent un tuple `(changed, new_value)` :

```python
changed, value  = imgui.slider_float("Vitesse", value, 0.0, 100.0)
changed, text   = imgui.input_text("Nom", text)
changed, checked = imgui.checkbox("Activer", checked)

if changed:
    update_speed(value)

# Ignorer le changed avec _
_, value = imgui.slider_float("Vitesse", value, 0.0, 100.0)
```

---

## 2. Installation & structure de projet

### Installation

```bash
pip install imgui-bundle          # minimal
pip install "imgui-bundle[full]"  # tout inclus (ImmVision, etc.)
```

### Structure de projet recommandée

```
mon_projet/
├── main.py
└── assets/
    ├── fonts/
    │   ├── DroidSans.ttf           # améliore le rendu (surtout HiDPI)
    │   ├── fontawesome-webfont.ttf # icônes FontAwesome
    │   └── Roboto/                 # polices pour le markdown
    └── images/
        └── ...
```

> Le dossier `assets/` doit être **dans le même répertoire** que le script. Pour changer son emplacement :
> ```python
> hello_imgui.set_assets_folder("/chemin/vers/assets")
> ```

---

## 3. Anatomie d'une application

### hello_imgui.run — version simple

```python
from imgui_bundle import hello_imgui, imgui

def gui():
    imgui.text("Hello!")

hello_imgui.run(gui, window_title="Mon App", window_size=(800, 600))
```

### immapp.run — avec add-ons

Utiliser `immapp` quand on a besoin d'ImPlot, Markdown, Node Editor, etc.

```python
from imgui_bundle import immapp, imgui, implot, imgui_md

def gui():
    imgui_md.render("# Titre")
    if implot.begin_plot("Mon Plot"):
        implot.plot_line("data", [1, 2, 3], [1, 4, 2])
        implot.end_plot()

immapp.run(gui, window_title="Mon App", window_size=(800, 600),
           with_implot=True, with_markdown=True)
```

**Flags add-ons disponibles :**

| Flag               | Add-on                       |
|--------------------|------------------------------|
| `with_implot`      | ImPlot — courbes 2D          |
| `with_implot3d`    | ImPlot3D — courbes 3D        |
| `with_markdown`    | Markdown                     |
| `with_latex`       | LaTeX math (implique markdown) |
| `with_node_editor` | Node Editor                  |
| `with_tex_inspect` | Inspecteur de textures GPU   |

### RunnerParams — configuration complète

```python
params = hello_imgui.RunnerParams()

params.app_window_params.window_title = "Mon Application"
params.app_window_params.window_geometry.size = (1200, 800)
params.app_window_params.restore_previous_geometry = True

params.imgui_window_params.show_menu_bar  = True
params.imgui_window_params.show_status_bar = True

params.callbacks.show_gui   = gui
params.callbacks.show_menus = lambda: imgui.text("Menu custom")
params.callbacks.post_init  = lambda: print("OpenGL prêt")
params.callbacks.before_exit = lambda: print("Fermeture")

params.ini_folder_type = hello_imgui.IniFolderType.app_user_config_folder
params.ini_filename    = "mon_app/settings.ini"

params.fps_idling.fps_idle      = 10.0
params.fps_idling.enable_idling = True

hello_imgui.run(params)
```

### Manual Render Loop — intégration dans un moteur

```python
runner_params = hello_imgui.RunnerParams()
runner_params.callbacks.show_gui = gui
addons = immapp.AddOnsParams()
addons.with_implot = True

immapp.manual_render.setup_from_runner_params(runner_params, addons)

while not hello_imgui.get_runner_params().app_shall_exit:
    immapp.manual_render.render()
    # physique, réseau, etc.

immapp.manual_render.tear_down()
```

---

## 4. Widgets de base

### Texte

```python
imgui.text("Normal")
imgui.text_colored(imgui.ImVec4(1, 0.3, 0.3, 1), "Rouge")
imgui.text_disabled("Grisé")
imgui.text_wrapped("Long texte qui revient à la ligne...")
imgui.label_text("Label", "Valeur côte à côte")
imgui.separator_text("Titre de section")
imgui.bullet_text("Item avec puce")
```

| Fonction | Paramètres | Retour | Rôle |
|---|---|---|---|
| `text(s)` | `s: str` | `None` | Texte simple |
| `text_colored(col, s)` | `col: ImVec4`, `s: str` | `None` | Texte coloré |
| `text_disabled(s)` | `s: str` | `None` | Texte grisé |
| `text_wrapped(s)` | `s: str` | `None` | Texte avec retour à la ligne auto |
| `label_text(label, s)` | `label: str`, `s: str` | `None` | Label + valeur alignés |
| `separator_text(s)` | `s: str` | `None` | Ligne séparatrice avec titre |
| `bullet_text(s)` | `s: str` | `None` | Texte avec puce •  |

---

### Boutons

```python
if imgui.button("Sauvegarder"):
    save()

if imgui.button("Grand", em_to_vec2(10, 2)):
    pass

if imgui.small_button("mini"):
    pass

if imgui.arrow_button("##gauche", imgui.Dir_.left):
    go_left()

if imgui.image_button("##icon", texture_id, em_to_vec2(2, 2)):
    pass

changed = imgui.checkbox("Activer", checked)   # retour spécial, voir tableau
```

| Fonction | Paramètres | Retour | Rôle |
|---|---|---|---|
| `button(label, size?)` | `label: str`, `size: ImVec2 = (0,0)` | `bool` — cliqué ce frame | Bouton standard |
| `small_button(label)` | `label: str` | `bool` | Bouton inline sans padding vertical |
| `arrow_button(id, dir)` | `id: str`, `dir: Dir_` | `bool` | Bouton flèche directionnelle |
| `image_button(id, tex, size)` | `id: str`, `tex: int`, `size: ImVec2` | `bool` | Bouton avec texture |
| `invisible_button(id, size)` | `id: str`, `size: ImVec2` | `bool` | Zone cliquable invisible |
| `radio_button(label, active)` | `label: str`, `active: bool` | `bool` — cliqué | Radio bouton (forme booléenne) |
| `radio_button(label, v, v_button)` | `label: str`, `v: int`, `v_button: int` | `(bool, int)` | Radio bouton (forme int) |

`Dir_` : `left`, `right`, `up`, `down`

---

### Checkbox & Toggle

```python
changed, checked = imgui.checkbox("Son activé", checked)
changed, flags   = imgui.checkbox_flags("Option A", flags, 0x01)
```

| Fonction | Paramètres | Retour | Rôle |
|---|---|---|---|
| `checkbox(label, v)` | `label: str`, `v: bool` | `(bool changed, bool v)` | Case à cocher |
| `checkbox_flags(label, flags, flags_value)` | `label: str`, `flags: int`, `flags_value: int` | `(bool changed, int flags)` | Case à cocher qui toggle un bit |

---

### Inputs texte

```python
changed, text = imgui.input_text("Nom", text)
changed, text = imgui.input_text_multiline("Bio", text, imgui.ImVec2(300, 100))
changed, text = imgui.input_text_with_hint("Recherche", "Tapez ici...", text)
```

| Fonction | Paramètres | Retour | Rôle |
|---|---|---|---|
| `input_text(label, text, flags?)` | `label: str`, `text: str`, `flags: InputTextFlags = 0` | `(bool changed, str text)` | Champ texte mono-ligne |
| `input_text_multiline(label, text, size?, flags?)` | `label: str`, `text: str`, `size: ImVec2`, `flags: int` | `(bool changed, str text)` | Champ texte multi-lignes |
| `input_text_with_hint(label, hint, text, flags?)` | `label: str`, `hint: str`, `text: str`, `flags: int` | `(bool changed, str text)` | Input avec placeholder |

**Flags `InputTextFlags_` courants :**

| Flag | Effet |
|---|---|
| `chars_uppercase` | Force majuscules |
| `chars_no_blank` | Interdit les espaces |
| `chars_decimal` | Autorise uniquement 0-9 et `.` |
| `password` | Masque les caractères (•••) |
| `read_only` | Lecture seule |
| `auto_select_all` | Sélectionne tout au focus |
| `no_horizontal_scroll` | Désactive le scroll horizontal |
| `allow_tab_input` | Tab insère `\t` au lieu de changer de focus |

```python
flags = imgui.InputTextFlags_.password | imgui.InputTextFlags_.chars_no_blank
changed, pwd = imgui.input_text("Mot de passe", pwd, flags)
```

---

### Inputs numériques

```python
changed, val_f  = imgui.input_float("Float",  val_f)
changed, val_i  = imgui.input_int("Int",    val_i)
changed, val_f2 = imgui.input_float2("Vec2", val_f2)  # tuple (x, y)
changed, val_f3 = imgui.input_float3("Vec3", val_f3)  # tuple (x, y, z)
changed, val_f4 = imgui.input_float4("Vec4", val_f4)  # tuple (x, y, z, w)
```

| Fonction | Paramètres | Retour | Rôle |
|---|---|---|---|
| `input_float(label, v, step?, step_fast?, format?, flags?)` | `label: str`, `v: float`, step: `float=0`, step_fast: `float=0`, format: `str="%.3f"` | `(bool, float)` | Input float |
| `input_int(label, v, step?, step_fast?, flags?)` | `label: str`, `v: int`, step: `int=1`, step_fast: `int=100` | `(bool, int)` | Input entier |
| `input_float2/3/4(label, v, format?, flags?)` | idem mais `v: tuple` | `(bool, tuple)` | Input vecteur |
| `input_double(label, v, ...)` | comme `input_float` | `(bool, float)` | Double précision |

---

### Sliders

```python
changed, speed  = imgui.slider_float("Vitesse",  speed,  0.0, 100.0)
changed, level  = imgui.slider_int("Niveau",   level,  1,   10)
changed, angle  = imgui.slider_angle("Angle",   angle)          # en radians, affiché en degrés
changed, pos    = imgui.slider_float2("Position", pos, -1.0, 1.0)

# Drag — plus ergonomique pour grandes plages
changed, mass   = imgui.drag_float("Masse",  mass,  0.1,  0.0,  1000.0)
changed, count  = imgui.drag_int("Nombre", count, 1,    0,    9999)
```

| Fonction | Paramètres | Retour | Rôle |
|---|---|---|---|
| `slider_float(label, v, v_min, v_max, format?, flags?)` | `label: str`, `v: float`, `v_min: float`, `v_max: float`, `format: str="%.3f"` | `(bool, float)` | Slider float |
| `slider_int(label, v, v_min, v_max, format?, flags?)` | `label: str`, `v: int`, `v_min: int`, `v_max: int` | `(bool, int)` | Slider entier |
| `slider_angle(label, v_rad, v_deg_min?, v_deg_max?, format?, flags?)` | `label: str`, `v_rad: float`, min=-360, max=360 | `(bool, float)` | Slider angle (rad↔deg) |
| `slider_float2/3/4(label, v, v_min, v_max, ...)` | idem, `v: tuple` | `(bool, tuple)` | Slider vecteur |
| `drag_float(label, v, speed?, v_min?, v_max?, format?, flags?)` | `label: str`, `v: float`, `speed: float=1.0` | `(bool, float)` | Drag float (clic+glisser) |
| `drag_int(label, v, speed?, v_min?, v_max?, format?, flags?)` | `label: str`, `v: int`, `speed: float=1.0` | `(bool, int)` | Drag entier |
| `drag_float2/3/4(label, v, ...)` | idem, `v: tuple` | `(bool, tuple)` | Drag vecteur |

**Flags `SliderFlags_` courants :**

| Flag | Effet |
|---|---|
| `always_clamp` | Clamp même lors du drag |
| `logarithmic` | Échelle logarithmique |
| `no_round_to_format` | Ne pas arrondir à l'affichage |

---

### Couleurs

```python
color3 = (1.0, 0.5, 0.2)          # RGB tuple
color4 = (1.0, 0.5, 0.2, 1.0)     # RGBA tuple

changed, color3 = imgui.color_edit3("Couleur RGB",  color3)
changed, color4 = imgui.color_edit4("Couleur RGBA", color4)
changed, color4 = imgui.color_picker4("Picker",     color4)
if imgui.color_button("##preview", imgui.ImVec4(*color4), 0, em_to_vec2(2,2)):
    imgui.open_popup("color_picker")
```

| Fonction | Paramètres | Retour | Rôle |
|---|---|---|---|
| `color_edit3(label, col, flags?)` | `label: str`, `col: tuple(3)` | `(bool, tuple(3))` | Éditeur RGB compact |
| `color_edit4(label, col, flags?)` | `label: str`, `col: tuple(4)` | `(bool, tuple(4))` | Éditeur RGBA compact |
| `color_picker3(label, col, flags?)` | `label: str`, `col: tuple(3)` | `(bool, tuple(3))` | Color picker inline RGB |
| `color_picker4(label, col, flags?)` | `label: str`, `col: tuple(4)` | `(bool, tuple(4))` | Color picker inline RGBA |
| `color_button(id, col, flags?, size?)` | `id: str`, `col: ImVec4`, `size: ImVec2` | `bool` — cliqué | Bouton carré de couleur |

**Flags `ColorEditFlags_` courants :**

| Flag | Effet |
|---|---|
| `no_alpha` | Cache le canal alpha |
| `hdr` | Valeurs > 1.0 autorisées |
| `uint8` / `float` | Format d'affichage |
| `display_rgb` / `display_hsv` / `display_hex` | Mode d'affichage |
| `picker_hue_bar` / `picker_hue_wheel` | Forme du picker |
| `no_tooltip` | Cache le tooltip au survol |
| `no_inputs` | Cache les champs numériques |
| `no_label` | Cache le label |

---

### Listes & Combos

```python
items = ["Pomme", "Banane", "Cerise"]

changed, selected = imgui.combo("Fruit", selected, items)
changed, selected = imgui.list_box("Fruits", selected, items)
changed, selected = imgui.list_box("Fruits", selected, items, height_in_items=5)
```

| Fonction | Paramètres | Retour | Rôle |
|---|---|---|---|
| `combo(label, current, items, popup_max_height?)` | `label: str`, `current: int`, `items: list[str]`, `popup_max_height: int=-1` | `(bool, int)` | Dropdown compact |
| `list_box(label, current, items, height_in_items?)` | `label: str`, `current: int`, `items: list[str]`, `height_in_items: int=-1` | `(bool, int)` | Liste scrollable |

**Combo custom (contenu arbitraire) :**

```python
if imgui.begin_combo("Sélection", items[selected]):
    for i, item in enumerate(items):
        is_selected = (i == selected)
        if imgui.selectable(item, is_selected)[0]:
            selected = i
        if is_selected:
            imgui.set_item_default_focus()
    imgui.end_combo()
```

| Fonction | Paramètres | Retour | Rôle |
|---|---|---|---|
| `begin_combo(label, preview, flags?)` | `label: str`, `preview: str` | `bool` — ouvert | Commence un combo custom |
| `end_combo()` | — | `None` | Termine le combo (si begin_combo True) |
| `selectable(label, selected, flags?, size?)` | `label: str`, `selected: bool`, `size: ImVec2=(0,0)` | `(bool clicked, bool selected)` | Item sélectionnable |

---

### Arbres & Collapses

```python
if imgui.tree_node("Entité #1"):
    imgui.text("Transform")
    imgui.text("Renderer")
    if imgui.tree_node("Enfants"):
        imgui.text("Enfant A")
        imgui.tree_pop()
    imgui.tree_pop()

if imgui.collapsing_header("Paramètres avancés"):
    imgui.slider_float("Friction", friction, 0, 1)
```

| Fonction | Paramètres | Retour | Rôle |
|---|---|---|---|
| `tree_node(label, flags?)` | `label: str` | `bool` — ouvert | Nœud d'arbre (appeler `tree_pop()` si True) |
| `tree_node_ex(label, flags?, ...)` | `label: str`, `flags: TreeNodeFlags_` | `bool` | Nœud avec flags avancés |
| `tree_pop()` | — | `None` | Ferme un nœud ouvert |
| `collapsing_header(label, flags?)` | `label: str` | `bool` — ouvert | Header cliquable avec flèche |
| `collapsing_header(label, p_visible, flags?)` | `label: str`, `p_visible: bool` | `(bool open, bool visible)` | Avec bouton ✕ de fermeture |
| `set_next_item_open(is_open, cond?)` | `is_open: bool`, `cond: Cond_` | `None` | Force l'état ouvert/fermé du prochain tree_node |

**Flags `TreeNodeFlags_` courants :**

| Flag | Effet |
|---|---|
| `default_open` | Ouvert par défaut |
| `selected` | Apparaît sélectionné |
| `framed` | Avec cadre (comme collapsing_header) |
| `open_on_arrow` | Ouvre uniquement sur la flèche, pas sur le label |
| `open_on_double_click` | Ouvre sur double-clic |
| `leaf` | Pas de flèche (nœud feuille) |
| `bullet` | Affiche une puce au lieu de la flèche |
| `span_avail_width` | Zone de clic sur toute la largeur |

---

### Séparateurs & Espacement

```python
imgui.separator()                           # ligne horizontale
imgui.separator_text("Section")            # ligne avec titre
imgui.spacing()                             # espace vertical (item_spacing)
imgui.dummy(imgui.ImVec2(0, 20))           # espace vide de 20px de haut
imgui.new_line()                            # retour à la ligne (annule same_line)
```

| Fonction | Paramètres | Retour | Rôle |
|---|---|---|---|
| `separator()` | — | `None` | Ligne séparatrice horizontale |
| `separator_text(label)` | `label: str` | `None` | Ligne avec texte centré |
| `spacing()` | — | `None` | Espace vertical = `item_spacing.y` |
| `dummy(size)` | `size: ImVec2` | `None` | Espace vide de taille arbitraire |
| `new_line()` | — | `None` | Nouvelle ligne (utile après `same_line`) |

---

## 5. Positionnement & Layout

### Flux de base

Par défaut, les widgets sont placés **de haut en bas**, alignés à gauche. Chaque widget avance le curseur vers le bas.

### same_line — alignement horizontal

```python
imgui.button("A")
imgui.same_line()
imgui.button("B")
imgui.same_line(0, 20)         # 20px d'espacement avant B
imgui.button("C")

# Offset depuis le début de la ligne
imgui.text("Label:")
imgui.same_line(120)           # B commence à x=120 depuis le bord gauche
imgui.input_text("##val", val)
```

| Fonction | Paramètres | Retour | Rôle |
|---|---|---|---|
| `same_line(offset_from_start_x?, spacing?)` | `offset_from_start_x: float=0`, `spacing: float=-1` | `None` | Place le prochain widget sur la même ligne. Si `offset=0` → juste après. Si `offset>0` → à cette position X. `spacing=-1` → utilise `item_spacing.x` |

### Positionnement curseur

```python
# Absolu dans la fenêtre
imgui.set_cursor_pos(imgui.ImVec2(50, 100))
imgui.set_cursor_pos_x(200)
imgui.set_cursor_pos_y(100)

# Relatif
y = imgui.get_cursor_pos_y()
imgui.set_cursor_pos_y(y + 10)   # décaler de 10px vers le bas

# En coordonnées écran (pour DrawList)
screen_pos = imgui.get_cursor_screen_pos()
```

| Fonction | Paramètres | Retour | Rôle |
|---|---|---|---|
| `set_cursor_pos(pos)` | `pos: ImVec2` | `None` | Positionne le curseur (relatif à la fenêtre) |
| `set_cursor_pos_x(x)` | `x: float` | `None` | Positionne uniquement X |
| `set_cursor_pos_y(y)` | `y: float` | `None` | Positionne uniquement Y |
| `get_cursor_pos()` | — | `ImVec2` | Position courante (relatif à la fenêtre) |
| `get_cursor_pos_x/y()` | — | `float` | Composante X ou Y du curseur |
| `get_cursor_screen_pos()` | — | `ImVec2` | Position courante en coordonnées écran |

### Espace disponible

```python
avail = imgui.get_content_region_avail()
# avail.x = largeur restante, avail.y = hauteur restante

imgui.button("Full width", imgui.ImVec2(avail.x, 0))
imgui.button("Demi", imgui.ImVec2(avail.x * 0.5, 0))

# Centrer horizontalement
text = "Titre"
w = imgui.calc_text_size(text).x
imgui.set_cursor_pos_x((avail.x - w) * 0.5)
imgui.text(text)

# Aligner à droite
btn_w = em_size(8)
imgui.set_cursor_pos_x(avail.x - btn_w)
imgui.button("Droite", imgui.ImVec2(btn_w, 0))
```

| Fonction | Paramètres | Retour | Rôle |
|---|---|---|---|
| `get_content_region_avail()` | — | `ImVec2` | Espace disponible dans la fenêtre/child courante |
| `get_content_region_max()` | — | `ImVec2` | Bord droit/bas de la zone de contenu |
| `get_window_size()` | — | `ImVec2` | Taille totale de la fenêtre |
| `get_window_pos()` | — | `ImVec2` | Position de la fenêtre en coordonnées écran |
| `calc_text_size(text, hide_after_##?)` | `text: str` | `ImVec2` | Taille qu'occupera ce texte |

### Indent

```python
imgui.indent()          # indente de indent_spacing (défaut du style)
imgui.indent(30.0)      # indente de 30px
imgui.text("Indenté")
imgui.unindent(30.0)
```

| Fonction | Paramètres | Retour | Rôle |
|---|---|---|---|
| `indent(indent_w?)` | `indent_w: float=0` | `None` | Indente (0 = valeur du style) |
| `unindent(indent_w?)` | `indent_w: float=0` | `None` | Désindente |

### Colonnes (legacy — préférer Tables)

```python
imgui.columns(3, "cols", border=True)
imgui.text("Col A"); imgui.next_column()
imgui.text("Col B"); imgui.next_column()
imgui.text("Col C")
imgui.columns(1)
```

### Tables

```python
flags = (imgui.TableFlags_.resizable
       | imgui.TableFlags_.borders_inner
       | imgui.TableFlags_.row_bg
       | imgui.TableFlags_.scroll_y)

if imgui.begin_table("ma_table", 3, flags, outer_size=imgui.ImVec2(0, 300)):
    imgui.table_setup_scroll_freeze(0, 1)   # geler la ligne de headers
    imgui.table_setup_column("Nom",   imgui.TableColumnFlags_.width_stretch)
    imgui.table_setup_column("Type",  imgui.TableColumnFlags_.width_fixed, 80)
    imgui.table_setup_column("Valeur",imgui.TableColumnFlags_.width_fixed, 80)
    imgui.table_headers_row()

    for row in data:
        imgui.table_next_row()
        imgui.table_set_column_index(0); imgui.text(row["name"])
        imgui.table_set_column_index(1); imgui.text(row["type"])
        imgui.table_set_column_index(2); imgui.text(str(row["value"]))

    imgui.end_table()
```

**Flags `TableFlags_` courants :**

| Flag | Effet |
|---|---|
| `resizable` | Colonnes redimensionnables |
| `reorderable` | Colonnes réorganisables par drag |
| `hideable` | Menu clic-droit pour cacher colonnes |
| `sortable` | Colonnes triables |
| `borders_outer` | Bordure extérieure |
| `borders_inner` | Bordures entre colonnes |
| `borders_h` | Bordures horizontales entre lignes |
| `row_bg` | Alternance de couleurs de fond |
| `scroll_x` / `scroll_y` | Scroll horizontal/vertical |
| `no_host_extend_x` | Ne s'étend pas à la largeur parent |

**Flags `TableColumnFlags_` :**

| Flag | Effet |
|---|---|
| `width_stretch` | Colonne extensible (prend l'espace restant) |
| `width_fixed` | Largeur fixe (préciser en 3e param) |
| `no_resize` | Non redimensionnable |
| `default_hide` | Cachée par défaut |
| `no_sort` | Non triable |

### Child Windows — zones indépendantes

```python
if imgui.begin_child("liste", imgui.ImVec2(200, 300),
                      child_flags=imgui.ChildFlags_.border):
    for i in range(100):
        imgui.text(f"Item {i}")
imgui.end_child()

# Context manager
with imgui_ctx.begin_child("zone", imgui.ImVec2(300, 200)) as visible:
    if visible:
        imgui.text("Contenu scrollable")
```

| Fonction | Paramètres | Retour | Rôle |
|---|---|---|---|
| `begin_child(id, size?, child_flags?, window_flags?)` | `id: str`, `size: ImVec2=(0,0)`, `child_flags: ChildFlags_=0`, `window_flags: WindowFlags_=0` | `bool` — visible | Zone de contenu avec son propre scroll |
| `end_child()` | — | `None` | Toujours appeler après begin_child |

`size=(0,0)` → prend tout l'espace disponible. `size=(0, 200)` → hauteur fixe, largeur auto.

**`ChildFlags_` courants :** `border`, `auto_resize_x`, `auto_resize_y`, `frame_style`

---

## 6. Tailles & DPI Scaling

**Règle absolue : ne jamais hardcoder des pixels.**

### Unités em — la bonne approche

**1 em = hauteur de la police courante** (en pixels, après scaling DPI). Sur un écran Retina 2×, `em_size(1)` retourne 2× plus de pixels qu'un écran standard — c'est automatique.

```python
from imgui_bundle import imgui, hello_imgui, em_to_vec2, em_size

def gui():
    imgui.button("Bouton",  em_to_vec2(10, 2))   # 10em large, 2em haut
    imgui.button("Carré",   em_to_vec2(3, 3))
    w = em_size(15)                               # largeur = 15em en float
    imgui.set_next_item_width(w)
    imgui.slider_float("Val", val, 0, 100)
```

| Fonction | Paramètres | Retour | Rôle |
|---|---|---|---|
| `em_to_vec2(w, h)` | `w: float`, `h: float` | `ImVec2` | w em × h em → ImVec2 pixels |
| `em_size(n)` | `n: float` | `float` | n em → pixels |
| `imgui.get_font_size()` | — | `float` | Taille police en pixels (= 1 em) |
| `imgui.get_content_region_avail()` | — | `ImVec2` | Espace dispo (pour % de la largeur) |
| `imgui.calc_text_size(s)` | `s: str` | `ImVec2` | Taille d'un texte rendu |
| `imgui.set_next_item_width(w)` | `w: float` | `None` | Force la largeur du prochain widget |

### Conventions ImVec2 de taille

| Valeur | Comportement |
|---|---|
| `ImVec2(0, 0)` | Taille auto (s'adapte au contenu) |
| `ImVec2(w, 0)` | Largeur fixe, hauteur auto |
| `ImVec2(0, h)` | Largeur auto, hauteur fixe |
| `ImVec2(w, h)` | Taille fixe |
| `ImVec2(-1, 0)` | Prend toute la largeur disponible |
| `ImVec2(avail.x * 0.5, 0)` | 50% de la largeur disponible |

---

## 7. Thèmes & Style

### Thèmes Hello ImGui

```python
params = hello_imgui.RunnerParams()
params.imgui_window_params.tweaked_theme.theme = hello_imgui.ImGuiTheme_.darcula
hello_imgui.run(params)

# Ou dynamiquement :
hello_imgui.apply_theme(hello_imgui.ImGuiTheme_.so_dark_accent_blue)
```

**Thèmes disponibles (`hello_imgui.ImGuiTheme_`) :**

| Enum | Description |
|---|---|
| `imgui_colors_dark` | Dark par défaut d'ImGui |
| `imgui_colors_light` | Light par défaut |
| `imgui_colors_classic` | Classique gris |
| `darcula` | Sombre JetBrains |
| `darcula_darker` | Darcula plus sombre |
| `gray_variations` | Gris neutre |
| `gray_variations_darker` | Gris foncé |
| `microsoft_style` | Style Fluent Design |
| `cherry` | Rouge sombre |
| `light_rounded` | Clair avec coins arrondis |
| `so_dark_accent_blue` | Très sombre, accent bleu |
| `so_dark_accent_yellow` | Très sombre, accent jaune |
| `so_dark_accent_red` | Très sombre, accent rouge |
| `black_is_black` | Fond noir pur |
| `white_is_white` | Fond blanc pur |

### Tweaks du thème

```python
tweaked = params.imgui_window_params.tweaked_theme
tweaked.theme = hello_imgui.ImGuiTheme_.darcula
tweaked.tweaks.rounding   = 8.0   # arrondi global (0 = carré)
tweaked.tweaks.alpha      = 1.0   # opacité globale
tweaked.tweaks.alphas_bg  = 0.9   # opacité des fonds de fenêtres
```

### Style ImGui — géométrie & espacements

```python
style = imgui.get_style()
```

| Propriété | Type | Rôle |
|---|---|---|
| `window_padding` | `ImVec2` | Padding intérieur des fenêtres |
| `frame_padding` | `ImVec2` | Padding des widgets (boutons, inputs…) |
| `item_spacing` | `ImVec2` | Espacement entre widgets |
| `item_inner_spacing` | `ImVec2` | Espacement interne (label ↔ widget) |
| `indent_spacing` | `float` | Largeur d'une indentation |
| `scrollbar_size` | `float` | Largeur de la scrollbar |
| `grab_min_size` | `float` | Taille minimum du grab de slider |
| `window_rounding` | `float` | Arrondi des coins de fenêtre |
| `frame_rounding` | `float` | Arrondi des widgets (inputs, boutons…) |
| `grab_rounding` | `float` | Arrondi du grab de slider |
| `tab_rounding` | `float` | Arrondi des onglets |
| `child_rounding` | `float` | Arrondi des child windows |
| `popup_rounding` | `float` | Arrondi des popups |
| `scrollbar_rounding` | `float` | Arrondi des scrollbars |
| `window_border_size` | `float` | Épaisseur bordure fenêtre (0 ou 1) |
| `frame_border_size` | `float` | Épaisseur bordure widgets (0 ou 1) |
| `child_border_size` | `float` | Épaisseur bordure child windows |

### Couleurs — `Col_` enum

```python
colors = imgui.get_style().colors
colors[imgui.Col_.button] = imgui.ImVec4(0.26, 0.59, 0.98, 1.0)
```

**Couleurs clés (`imgui.Col_`) :**

| Enum | Zone colorée |
|---|---|
| `window_bg` | Fond des fenêtres |
| `child_bg` | Fond des child windows |
| `popup_bg` | Fond des popups |
| `border` | Bordures |
| `frame_bg` | Fond des inputs, sliders, checkboxes |
| `frame_bg_hovered` | Fond au survol |
| `frame_bg_active` | Fond au clic |
| `title_bg` | Titre fenêtre inactive |
| `title_bg_active` | Titre fenêtre active |
| `title_bg_collapsed` | Titre fenêtre réduite |
| `menu_bar_bg` | Fond de la barre de menus |
| `scrollbar_bg` | Fond de la scrollbar |
| `scrollbar_grab` | Grab de la scrollbar |
| `scrollbar_grab_hovered` | Grab au survol |
| `scrollbar_grab_active` | Grab actif |
| `check_mark` | Couleur de la coche checkbox |
| `slider_grab` | Grab du slider |
| `slider_grab_active` | Grab actif |
| `button` | Fond des boutons |
| `button_hovered` | Bouton au survol |
| `button_active` | Bouton au clic |
| `header` | Fond des selectables/tree nodes |
| `header_hovered` | Au survol |
| `header_active` | Au clic |
| `separator` | Couleur des séparateurs |
| `text` | Couleur du texte principal |
| `text_disabled` | Texte désactivé |
| `tab` | Onglet inactif |
| `tab_hovered` | Onglet au survol |
| `tab_selected` | Onglet actif |

### Push/Pop Style — style local temporaire

```python
# Changer la couleur d'un seul bouton
imgui.push_style_color(imgui.Col_.button,         imgui.ImVec4(0.8, 0.2, 0.2, 1.0))
imgui.push_style_color(imgui.Col_.button_hovered, imgui.ImVec4(1.0, 0.3, 0.3, 1.0))
imgui.button("Bouton rouge")
imgui.pop_style_color(2)   # dépiler le même nombre que push

# Changer la géométrie d'un seul widget
imgui.push_style_var(imgui.StyleVar_.frame_rounding, 12.0)
imgui.push_style_var(imgui.StyleVar_.frame_padding,  imgui.ImVec2(16, 8))
imgui.button("Bouton arrondi")
imgui.pop_style_var(2)
```

| Fonction | Paramètres | Retour | Rôle |
|---|---|---|---|
| `push_style_color(idx, col)` | `idx: Col_`, `col: ImVec4\|int` | `None` | Override couleur (empilable) |
| `pop_style_color(count?)` | `count: int=1` | `None` | Restaure `count` couleurs |
| `push_style_var(idx, val)` | `idx: StyleVar_`, `val: float\|ImVec2` | `None` | Override variable de style |
| `pop_style_var(count?)` | `count: int=1` | `None` | Restaure `count` variables |

**`StyleVar_` disponibles :**

| Enum | Type | Propriété modifiée |
|---|---|---|
| `alpha` | `float` | Opacité globale |
| `window_padding` | `ImVec2` | Padding fenêtre |
| `window_rounding` | `float` | Arrondi fenêtre |
| `window_border_size` | `float` | Bordure fenêtre |
| `window_min_size` | `ImVec2` | Taille minimale fenêtre |
| `frame_padding` | `ImVec2` | Padding widgets |
| `frame_rounding` | `float` | Arrondi widgets |
| `frame_border_size` | `float` | Bordure widgets |
| `item_spacing` | `ImVec2` | Espacement items |
| `item_inner_spacing` | `ImVec2` | Espacement interne |
| `indent_spacing` | `float` | Indentation |
| `cell_padding` | `ImVec2` | Padding cellules table |
| `scrollbar_size` | `float` | Taille scrollbar |
| `scrollbar_rounding` | `float` | Arrondi scrollbar |
| `grab_min_size` | `float` | Taille min grab |
| `grab_rounding` | `float` | Arrondi grab |
| `tab_rounding` | `float` | Arrondi onglets |
| `button_text_align` | `ImVec2` | Alignement texte bouton |

### Thème custom complet — pattern recommandé

```python
def apply_custom_theme():
    style  = imgui.get_style()
    colors = style.colors

    style.window_rounding  = 6.0
    style.frame_rounding   = 4.0
    style.grab_rounding    = 4.0
    style.window_padding   = imgui.ImVec2(10, 10)
    style.frame_padding    = imgui.ImVec2(8, 4)
    style.item_spacing     = imgui.ImVec2(8, 6)

    bg_dark    = imgui.ImVec4(0.08, 0.08, 0.10, 1.0)
    bg_medium  = imgui.ImVec4(0.14, 0.14, 0.18, 1.0)
    accent     = imgui.ImVec4(0.26, 0.59, 0.98, 1.0)
    accent_hov = imgui.ImVec4(0.40, 0.70, 1.00, 1.0)

    colors[imgui.Col_.window_bg]      = bg_dark
    colors[imgui.Col_.child_bg]       = bg_medium
    colors[imgui.Col_.frame_bg]       = bg_medium
    colors[imgui.Col_.button]         = accent
    colors[imgui.Col_.button_hovered] = accent_hov
    colors[imgui.Col_.slider_grab]    = accent
    colors[imgui.Col_.check_mark]     = accent

params.callbacks.post_init = apply_custom_theme
```

---

## 8. Containers

Les containers suivent le pattern **begin/end**. Utiliser les context managers (`imgui_ctx`) pour ne jamais oublier le `end`.

### Vue d'ensemble

| Container | À quoi ça sert | Signature begin | end |
|---|---|---|---|
| `window` | Fenêtre flottante indépendante | `begin(label, p_open?, flags?)` → `bool` | `end()` |
| `child` | Zone scrollable dans une fenêtre | `begin_child(id, size?, child_flags?, window_flags?)` → `bool` | `end_child()` |
| `popup` | Menu contextuel, se ferme en cliquant ailleurs | `begin_popup(id, flags?)` → `bool` | `end_popup()` |
| `popup_modal` | Dialogue bloquant, force l'interaction | `begin_popup_modal(name, p_open?, flags?)` → `bool` | `end_popup()` |
| `menu_bar` | Barre de menus en haut de fenêtre | `begin_menu_bar()` → `bool` | `end_menu_bar()` |
| `menu` | Sous-menu dans une menu_bar | `begin_menu(label, enabled?)` → `bool` | `end_menu()` |
| `tab_bar` | Conteneur d'onglets | `begin_tab_bar(id, flags?)` → `bool` | `end_tab_bar()` |
| `tab_item` | Un onglet dans une tab_bar | `begin_tab_item(label, p_open?, flags?)` → `(bool, bool)` | `end_tab_item()` |
| `tree_node` | Nœud dépliable, pour hiérarchies | `tree_node(label, flags?)` → `bool` | `tree_pop()` |
| `collapsing_header` | Section repliable avec header cliquable | `collapsing_header(label, flags?)` → `bool` | *(pas de end)* |
| `tooltip` | Info-bulle au survol | `begin_tooltip()` → `bool` | `end_tooltip()` |
| `table` | Grille de données en colonnes | `begin_table(id, columns, flags?, outer_size?, inner_width?)` → `bool` | `end_table()` |
| `group` | Groupe de widgets traités comme un seul item | `begin_group()` | `end_group()` |

### Fenêtre

```python
imgui.set_next_window_pos(imgui.ImVec2(50, 50), imgui.Cond_.once)
imgui.set_next_window_size(imgui.ImVec2(400, 300), imgui.Cond_.once)

if imgui.begin("Ma Fenêtre"):
    imgui.text("Contenu")
imgui.end()

# HUD overlay transparent
flags = (imgui.WindowFlags_.no_title_bar | imgui.WindowFlags_.no_resize
       | imgui.WindowFlags_.no_move | imgui.WindowFlags_.no_inputs)
if imgui.begin("HUD", flags=flags):
    imgui.text("Score: 42")
imgui.end()
```

**`set_next_window_*` — appeler AVANT `begin()` :**

| Fonction | Rôle |
|---|---|
| `set_next_window_pos(pos, cond?, pivot?)` | Position |
| `set_next_window_size(size, cond?)` | Taille |
| `set_next_window_size_constraints(min, max)` | Contraintes de taille |
| `set_next_window_collapsed(collapsed, cond?)` | État réduit |
| `set_next_window_focus()` | Force le focus |
| `set_next_window_bg_alpha(alpha)` | Transparence du fond |

**`Cond_` :**

| Enum | Quand appliquer |
|---|---|
| `always` | Chaque frame |
| `once` | Une seule fois |
| `first_use_ever` | Si jamais existé dans l'ini |
| `appearing` | Quand la fenêtre (ré)apparaît |

**`WindowFlags_` courants :**

| Flag | Effet |
|---|---|
| `no_title_bar` | Cache le titre |
| `no_resize` | Non redimensionnable |
| `no_move` | Non déplaçable |
| `no_background` | Fond transparent |
| `no_saved_settings` | N'enregistre pas dans l'ini |
| `no_inputs` | Ignore tous les inputs |
| `menu_bar` | Ajoute une barre de menus |
| `always_auto_resize` | Taille auto chaque frame |
| `no_docking` | Désactive le docking |

### Child — zone scrollable

```python
if imgui.begin_child("liste", imgui.ImVec2(200, 300), imgui.ChildFlags_.resize_y):
    for i in range(100):
        imgui.text(f"Item {i}")
imgui.end_child()
```

### Popup & Modal

```python
if imgui.button("Options"):
    imgui.open_popup("options_popup")
if imgui.begin_popup("options_popup"):
    imgui.text("Option A")
    imgui.end_popup()

if imgui.button("Supprimer"):
    imgui.open_popup("confirm")
if imgui.begin_popup_modal("confirm", None, imgui.WindowFlags_.always_auto_resize):
    imgui.text("Confirmer la suppression ?")
    if imgui.button("OK"):      imgui.close_current_popup()
    imgui.same_line()
    if imgui.button("Annuler"): imgui.close_current_popup()
    imgui.end_popup()
```

### Menus

```python
if imgui.begin_menu_bar():
    if imgui.begin_menu("Fichier"):
        if imgui.menu_item("Ouvrir"):  open_file()
        if imgui.menu_item("Quitter"): quit()
        imgui.end_menu()
    imgui.end_menu_bar()
```

### Onglets

```python
if imgui.begin_tab_bar("main_tabs"):
    if imgui.begin_tab_item("Scène")[0]:
        imgui.text("Contenu scène")
        imgui.end_tab_item()
    if imgui.begin_tab_item("Paramètres")[0]:
        imgui.text("Contenu paramètres")
        imgui.end_tab_item()
    imgui.end_tab_bar()
```

### Arbre & Collapse

```python
if imgui.tree_node("Entité"):
    imgui.text("Transform")
    if imgui.tree_node("Enfants"):
        imgui.text("Enfant A")
        imgui.tree_pop()
    imgui.tree_pop()

if imgui.collapsing_header("Paramètres avancés"):
    imgui.slider_float("Friction", friction, 0, 1)
```

### Table

```python
flags = imgui.TableFlags_.resizable | imgui.TableFlags_.borders
if imgui.begin_table("ma_table", 3, flags):
    imgui.table_setup_column("Nom")
    imgui.table_setup_column("Type")
    imgui.table_setup_column("Valeur")
    imgui.table_headers_row()
    for row in data:
        imgui.table_next_row()
        imgui.table_set_column_index(0); imgui.text(row["name"])
        imgui.table_set_column_index(1); imgui.text(row["type"])
        imgui.table_set_column_index(2); imgui.text(str(row["value"]))
    imgui.end_table()
```

### Docking avec Hello ImGui

```python
params = hello_imgui.RunnerParams()
params.imgui_window_params.default_imgui_window_type = (
    hello_imgui.DefaultImGuiWindowType_.provide_full_screen_dock_space
)

params.docking_params.dockable_windows = [
    hello_imgui.DockableWindow(label="Hierarchy", dock_space_name="Left",   gui_function=gui_hierarchy),
    hello_imgui.DockableWindow(label="Inspector", dock_space_name="Right",  gui_function=gui_inspector),
    hello_imgui.DockableWindow(label="Viewport",  dock_space_name="Main",   gui_function=gui_viewport),
    hello_imgui.DockableWindow(label="Console",   dock_space_name="Bottom", gui_function=gui_console),
]

params.docking_params.docking_splits = [
    hello_imgui.DockingSplit(initial_dock="Main", new_dock="Left",   direction=imgui.Dir_.left,  ratio=0.25),
    hello_imgui.DockingSplit(initial_dock="Main", new_dock="Right",  direction=imgui.Dir_.right, ratio=0.30),
    hello_imgui.DockingSplit(initial_dock="Main", new_dock="Bottom", direction=imgui.Dir_.down,  ratio=0.25),
]

hello_imgui.run(params)
```

---

## 9. Fonts & Icônes

### Charger des polices custom

```python
def load_fonts():
    io = imgui.get_io()
    font_size = hello_imgui.em_size(1.0)
    ma_police = io.fonts.add_font_from_file_ttf("assets/fonts/Roboto-Regular.ttf", font_size)
    return ma_police

params.callbacks.load_additional_fonts = load_fonts

# Utilisation
imgui.push_font(ma_police)
imgui.text("Texte en Roboto")
imgui.pop_font()
```

### Icônes FontAwesome

```python
from imgui_bundle.immapp import icons_fontawesome_6 as fa

imgui.button(fa.ICON_FA_SAVE + " Sauvegarder")
imgui.button(fa.ICON_FA_TRASH + " Supprimer")
imgui.text(fa.ICON_FA_CIRCLE_INFO + " Info")
```

---

## 10. Add-ons essentiels

### ImPlot — graphiques 2D

```python
import numpy as np
from imgui_bundle import implot, hello_imgui

x = np.linspace(0, 10, 200, dtype=np.float64)
y = np.sin(x)

def gui():
    if implot.begin_plot("Mon graphique", hello_imgui.em_to_vec2(40, 20)):
        implot.setup_axes("Temps", "Valeur")
        implot.plot_line("sin(x)", x, y)
        implot.plot_scatter("Points", x[::10], y[::10])
        implot.end_plot()
```

> ⚠️ Les arrays passés à un même appel doivent avoir le **même dtype**.
> ```python
> implot.plot_line("data", xs.astype(ys.dtype), ys)
> ```

### Markdown

```python
from imgui_bundle import imgui_md

def gui():
    imgui_md.render_unindented("""
    # Titre
    Texte **gras** et *italique*.
    - Item 1
    - Item 2
    """)

immapp.run(gui, with_markdown=True)
```

### ImGuizmo — gizmos 3D (aperçu)

```python
from imgui_bundle import imguizmo
# pip install PyGLM

imguizmo.set_orthographic(False)
imguizmo.begin_frame()
# Voir doc imguizmo pour les détails matrices
```

### Node Editor (aperçu)

```python
from imgui_bundle import imgui_node_editor as ne

def gui():
    ne.begin("Éditeur")
    ne.begin_node(1)
    ne.begin_pin(1, ne.PinKind.input)
    imgui.text("→ Input")
    ne.end_pin()
    ne.end_node()
    ne.end()

immapp.run(gui, with_node_editor=True)
```

---

## 11. Widgets supplémentaires

### imgui_toggle — toggle switch iOS

```python
from imgui_bundle import imgui_toggle

changed, enabled = imgui_toggle.toggle("Activer", enabled)
changed, enabled = imgui_toggle.toggle("Custom", enabled,
    config=imgui_toggle.ToggleConfig(animation_duration=0.2))
```

| Fonction | Paramètres | Retour | Rôle |
|---|---|---|---|
| `toggle(label, v, config?, flags?)` | `label: str`, `v: bool`, `config: ToggleConfig` | `(bool changed, bool v)` | Toggle switch animé |

### imgui_knobs — potentiomètres

```python
from imgui_bundle import imgui_knobs

changed, volume = imgui_knobs.knob(
    "Volume", volume, 0.0, 100.0,
    speed=0,
    variant=imgui_knobs.KnobVariant_.wiper,
    size=em_size(3)
)
```

| Fonction | Paramètres | Retour | Rôle |
|---|---|---|---|
| `knob(label, v, v_min, v_max, speed?, variant?, size?, flags?, steps?)` | `label: str`, `v: float`, `v_min: float`, `v_max: float` | `(bool changed, float v)` | Potentiomètre rotatif |

**`KnobVariant_` :** `tick`, `dot`, `wiper`, `wiper_only`, `wiper_dot`, `stepped`, `space`

### imspinner — spinners de chargement

```python
from imgui_bundle import imspinner

imspinner.spinner_ang_triple("loading",
    radius1=16, radius2=13, radius3=10, thickness=3,
    c1=imgui.ImColor(255, 255, 255),
    c2=imgui.ImColor(255, 100, 100),
    c3=imgui.ImColor(100, 100, 255))

# Voir tous les types disponibles :
imspinner.demo_spinners()
```

### portable_file_dialogs — dialogues natifs OS

```python
from imgui_bundle import portable_file_dialogs as pfd

sel = pfd.open_file("Ouvrir", ".", ["Images", "*.png *.jpg", "Tous", "*"])
if sel.ready():
    path = sel.result()

pfd.save_file("Sauvegarder", ".", ["JSON", "*.json"])
pfd.select_folder("Dossier", ".")
pfd.message("Titre", "Contenu", pfd.choice.ok, pfd.icon.info)
```

| Fonction | Paramètres | Retour | Rôle |
|---|---|---|---|
| `open_file(title, dir, filters?)` | `title: str`, `dir: str`, `filters: list[str]` | `open_file` → `.ready()`, `.result()` | Dialog d'ouverture natif |
| `save_file(title, dir, filters?)` | idem | `save_file` → `.ready()`, `.result()` | Dialog de sauvegarde natif |
| `select_folder(title, dir?)` | `title: str`, `dir: str` | `select_folder` → `.ready()`, `.result()` | Sélecteur de dossier natif |
| `message(title, msg, choice, icon)` | `title: str`, `msg: str`, `choice: pfd.choice`, `icon: pfd.icon` | `message` → `.ready()`, `.result()` | Boîte de dialogue native |

---

## 12. Patterns courants

### State management — classe d'état

```python
class AppState:
    counter: int  = 0
    name: str     = ""
    speed: float  = 1.0
    show_debug: bool = False

state = AppState()

def gui():
    imgui.text(f"Counter: {state.counter}")
    if imgui.button("Incrémenter"):
        state.counter += 1
    _, state.name  = imgui.input_text("Nom", state.name)
    _, state.speed = imgui.slider_float("Vitesse", state.speed, 0.0, 10.0)
```

### Static variables (équivalent C++ `static`)

```python
from imgui_bundle import immapp

@immapp.static(count=0, open=False)
def my_widget():
    static = my_widget
    if imgui.button("Ouvrir"):
        static.open = True
    if static.open:
        imgui.text(f"Ouvert {static.count} fois")
        static.count += 1
```

### Popup / Modal

```python
def gui():
    if imgui.button("Popup"):
        imgui.open_popup("ma_popup")
    if imgui.begin_popup("ma_popup"):
        imgui.text("Contenu")
        if imgui.button("Fermer"):
            imgui.close_current_popup()
        imgui.end_popup()

    if imgui.button("Modal"):
        imgui.open_popup("ma_modal")
    if imgui.begin_popup_modal("ma_modal", None, imgui.WindowFlags_.always_auto_resize):
        imgui.text("Êtes-vous sûr ?")
        if imgui.button("OK"):      imgui.close_current_popup()
        imgui.same_line()
        if imgui.button("Annuler"): imgui.close_current_popup()
        imgui.end_popup()
```

### Tooltip

```python
imgui.text("Survoler pour info")
imgui.set_item_tooltip("Tooltip rapide")   # raccourci

# Tooltip custom
if imgui.is_item_hovered():
    imgui.begin_tooltip()
    imgui.text("Contenu riche")
    imgui.text_colored(imgui.ImVec4(1,1,0,1), "Attention !")
    imgui.end_tooltip()
```

### Draw List — dessin 2D custom

```python
draw_list = imgui.get_window_draw_list()
p = imgui.get_cursor_screen_pos()

draw_list.add_rect_filled(imgui.ImVec2(p.x, p.y), imgui.ImVec2(p.x+100, p.y+50),
                           imgui.IM_COL32(100, 150, 255, 255), rounding=4.0)
draw_list.add_rect(imgui.ImVec2(p.x, p.y), imgui.ImVec2(p.x+100, p.y+50),
                   imgui.IM_COL32(255,255,255,200), rounding=4.0, thickness=1.0)
draw_list.add_circle_filled(imgui.ImVec2(p.x+50, p.y+25), radius=20,
                             col=imgui.IM_COL32(255, 100, 100, 255))
draw_list.add_line(imgui.ImVec2(p.x, p.y), imgui.ImVec2(p.x+100, p.y+50),
                   imgui.IM_COL32(255,255,255,200), thickness=2.0)
draw_list.add_text(imgui.ImVec2(p.x+10, p.y+10), imgui.IM_COL32(255,255,255,255), "Texte")

imgui.dummy(imgui.ImVec2(100, 50))   # réserver l'espace dans le layout
```

| Méthode DrawList | Paramètres clés | Rôle |
|---|---|---|
| `add_rect_filled(p_min, p_max, col, rounding?)` | `ImVec2`, `ImVec2`, `int(col32)`, `float` | Rectangle plein |
| `add_rect(p_min, p_max, col, rounding?, thickness?)` | idem + `float thickness=1` | Rectangle contour |
| `add_circle_filled(center, radius, col, segments?)` | `ImVec2`, `float`, `int` | Cercle plein |
| `add_circle(center, radius, col, segments?, thickness?)` | idem + `float thickness` | Cercle contour |
| `add_line(p1, p2, col, thickness?)` | `ImVec2`, `ImVec2`, `int`, `float=1` | Ligne |
| `add_triangle_filled(p1, p2, p3, col)` | 3× `ImVec2`, `int` | Triangle plein |
| `add_text(pos, col, text)` | `ImVec2`, `int`, `str` | Texte |
| `add_image(tex_id, p_min, p_max, ...)` | `int`, `ImVec2`, `ImVec2` | Image/texture |
| `add_bezier_cubic(p1, p2, p3, p4, col, thickness)` | 4× `ImVec2`, `int`, `float` | Courbe de Bézier |
| `push_clip_rect(p_min, p_max, intersect?)` | `ImVec2`, `ImVec2`, `bool` | Zone de clipping |
| `pop_clip_rect()` | — | Fin du clipping |

### Keyboard input

```python
io = imgui.get_io()

if imgui.is_key_pressed(imgui.Key.escape):       print("Échap")
if io.key_ctrl and imgui.is_key_pressed(imgui.Key.s): save()
if io.key_shift and imgui.is_key_down(imgui.Key.a):  print("Shift+A maintenu")
```

| Fonction | Paramètres | Retour | Rôle |
|---|---|---|---|
| `is_key_pressed(key, repeat?)` | `key: Key`, `repeat: bool=True` | `bool` | Touche enfoncée ce frame |
| `is_key_down(key)` | `key: Key` | `bool` | Touche maintenue |
| `is_key_released(key)` | `key: Key` | `bool` | Touche relâchée ce frame |
| `get_io().key_ctrl/shift/alt/super` | — | `bool` | Modificateurs |

---

## 13. Aide-mémoire rapide

### Imports courants

```python
from imgui_bundle import (
    imgui, imgui_ctx, hello_imgui, immapp,
    implot, imgui_md, imgui_knobs, imgui_toggle, imspinner,
    portable_file_dialogs as pfd,
    em_to_vec2, em_size,
)
```

### IDs — règles de survie

```python
# Problème → Solution
imgui.button("OK")          # conflit si appelé 2x → "OK##confirm" / "OK##cancel"
for i in items:             # même label en boucle → push_id(i) / pop_id()
    imgui.button("Éditer")
imgui.input_text("", text)  # champ sans label → "##search"
f"Titre {n}###MyWin"        # titre dynamique mais ID stable
```

### Layout en 1 ligne

```python
same_line()                            # horizontal, espacement auto
same_line(0, 20)                       # 20px d'espace
same_line(200)                         # à x=200 depuis le bord
set_cursor_pos_x(avail.x - btn_w)     # aligner à droite
set_cursor_pos_x((avail.x - tw) * .5) # centrer
```

### Tailles DPI-safe

```python
em_to_vec2(10, 2)    # ImVec2 DPI-safe
em_size(5)           # float DPI-safe
ImVec2(avail.x, 0)   # toute la largeur
ImVec2(-1, 0)        # toute la largeur (shortcut)
ImVec2(0, 0)         # auto
```

### Checklist nouvelle app

- [ ] `assets/fonts/DroidSans.ttf` présent
- [ ] Toutes les tailles via `em_to_vec2` / `em_size`
- [ ] Thème défini dans `params.callbacks.post_init`
- [ ] État dans une classe, pas de globales
- [ ] `with imgui_ctx.begin(...)` pour les fenêtres
- [ ] `push_id` dans toutes les boucles de widgets
- [ ] `immapp.run()` si add-ons, sinon `hello_imgui.run()`

---

## Références

| Ressource | Lien |
|---|---|
| Explorer interactif | https://imgui-bundle.pages.dev/explorer/ |
| Playground Python | https://imgui-bundle.pages.dev/playground/ |
| Doc officielle | https://imgui-bundle.pages.dev/doc/ |
| Repo GitHub | https://github.com/pthom/imgui_bundle |
| Stubs Python ImGui | `imgui/__init__.pyi` dans le package |

from imgui_bundle import imgui, hello_imgui
from contextlib import contextmanager
from pathlib import Path
from .types import Font
from .application import App
from imgui_bundle.immapp import icons_fontawesome_6 as icons

__all__ = ["load", "set", "push", "icons"]

def load(path : str, size : float = 1.0, icons: bool = False) -> Font:
    path_obj = Path(path)
    if not path_obj.exists():
        raise FileNotFoundError(f"File : {path} does not exist !")

    absolute_path = path_obj.resolve().as_posix()

    if icons:
        font = hello_imgui.load_font_ttf_with_font_awesome_icons(absolute_path, hello_imgui.em_size(size))
    else:
        font = hello_imgui.load_font(absolute_path, hello_imgui.em_size(size))

    App.fonts[path_obj.stem] = font
    return font

def set(font: Font):
    imgui.get_io().font_default = font

@contextmanager
def push(font : Font):
    imgui.push_font(font)
    try:
        yield
    finally:
        imgui.pop_font()
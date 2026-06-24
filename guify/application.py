from .input import Window, Item
from .types import Vec2, List, Dict, ItemID, Size, Callable
from . import theme
from imgui_bundle import hello_imgui, immapp
import sys

class App:
	containers: List[Vec2]       = []
	widgets:    Dict[ItemID, float] = {}
	anchor:     float            = 0.0
	fonts = {}

	_fonts_callback: None   = None
	_gui_callback: Callable = lambda: None

	@classmethod
	def push_container_region(cls) -> None:
		cls.containers.append(Window.available())
	
	@classmethod
	def pop_container_region(cls) -> Vec2:
		return cls.containers.pop()
	
	@classmethod
	def get_container_region(cls) -> Vec2:
		if cls.containers: return cls.containers[-1]
		return Window.available()

	@classmethod
	def push_widget_size(cls, key) -> None:
		cls.widgets[key] = Item.size()
	
	@classmethod
	def reset_gui(cls) -> None:
		cls.containers = []
		cls.widgets    = {}
		cls.anchor     = 0.0

	@classmethod
	def reset(cls) -> None:
		cls.reset_gui()
		cls.fonts = {}
		cls._fonts_callback = None
		cls._gui_callback   = lambda: None

	@staticmethod
	def create_id() -> ItemID:
		frame = sys._getframe(2)
		return hash(f"{frame.f_code.co_filename}:{frame.f_lineno}") & 0x7FFFFFFF

	@classmethod
	def run(cls, title: str="Application", size: tuple=(800, 600), menu_bar: bool=False):
		params = hello_imgui.RunnerParams()

		def gui():
			cls.reset_gui()
			theme.apply()
			cls._gui_callback()

		params.app_window_params.window_title = title
		params.app_window_params.window_geometry.size = size
		params.imgui_window_params.show_menu_bar = menu_bar
		if cls._fonts_callback:
			params.callbacks.load_additional_fonts = cls._fonts_callback
		params.callbacks.show_gui = gui
		immapp.run(params)

	@classmethod
	def quit(cls):
		cls.reset()
		hello_imgui.get_runner_params().app_shall_exit = True

def gui(func):
	App._gui_callback = func
	return func

def load_fonts(func):
	App._fonts_callback = func
	return func
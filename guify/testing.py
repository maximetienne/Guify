from pathlib import Path
from .types import Dict, List, Callable, Anchor, Size, Color, Vec2
from . import input, layout, widgets, application, draw, container, theme
import importlib
import importlib.util

__all__ = ["test", "run"]

_suites: Dict[str, List[Callable]] = {}
_current_suite: str = None
_test: int = 0

_INVALID_TEST = -2

def test(func):
	suite = Path(func.__code__.co_filename).stem
	_suites.setdefault(suite, []).append(func)
	return func

def _gui_test(test: int) -> int:
	if not input.Item.any_active():
		if input.Keyboard.released(input.Key.Right):
			return test + 1
		if input.Keyboard.released(input.Key.Left):
			return test - 1
		if input.Keyboard.released(input.Key.Space):
			return test + 1
		if input.Keyboard.released(input.Key.Enter):
			return _INVALID_TEST

	with container.panel("##test", Size(1.0, 0.04)):
		draw.rect(Size(0.5, 0.5), Size(1.0, 1.0), Color(64, 100, 95, 255), thickness=1.0)
		with layout.push(anchor=Anchor.Center):
			func_name = _suites[_current_suite][test].__name__
			widgets.text_colored(f"{_current_suite}  ·  {_test + 1}/{len(_suites[_current_suite])}  ·  {func_name}", Color.White)

	_suites[_current_suite][test]()
	return test

def _gui() -> None:
	global _test

	prev = _test
	_test = _gui_test(_test)

	if _test == -1:
		_test = len(_suites[_current_suite]) - 1
	if _test >= len(_suites[_current_suite]) or _test == _INVALID_TEST:
		application.App.quit()

	if prev != _test:
		application.App.reset_gui()

def run(suite: str, package: str = "tests"):
	global _current_suite, _test

	if importlib.util.find_spec(f"{package}.{suite}") is None:
		raise IndexError(f"The suite test : {suite} does not exists ! Please enter the module filename ex : 'widgets.py' = 'widgets'")

	importlib.import_module(f"{package}.{suite}")

	_current_suite = suite
	_test = 0
	application.App._gui_callback = _gui
	application.App.run("Testing")
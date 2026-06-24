from imgui_bundle import imgui, immvision, hello_imgui
from pathlib import Path
from typing import List, Dict, Tuple, Callable
import PIL
import numpy as np

__all__ = ["Color", "Vec2", "Vec3", "Vec4", "IVec2", "IVec3", "IVec4", "Size", "Anchor", "Image", "List", "Dict", "Tuple", "Font", "Callable", "Em", "Em2"]

Em  = hello_imgui.em_size
Em2 = hello_imgui.em_to_vec2

Color = imgui.ImColor
Color.Black = Color(0, 0, 0, 255)
Color.White = Color(255, 255, 255, 255)
Color.Red   = Color(255, 0, 0, 255)
Color.Green = Color(0, 255, 0, 255)
Color.Blue  = Color(0, 0, 255, 255)
Vec2  = imgui.ImVec2
Vec3  = tuple[float, float, float]
Vec4  = imgui.ImVec4
IVec2 = tuple[int, int]
IVec3 = tuple[int, int, int]
IVec4 = tuple[int, int, int, int]
TextureID = imgui.ImTextureRef
ItemID = int
Font = imgui.ImFont

class Size:
	__slots__ = ['_w', '_h']

	def __init__(self, w=0.0, h: float = 0.0):
		s = Size._coerce(w, h)
		self._w = s._w
		self._h = s._h

	@staticmethod
	def _clamp(v: float) -> float:
		return max(0.0, min(1.0, float(v)))

	@staticmethod
	def _coerce(w, h: float = 0.0) -> 'Size':
		s = object.__new__(Size)
		if isinstance(w, Size):
			s._w = w._w
			s._h = w._h
		elif isinstance(w, Vec2):
			s._w = Size._clamp(w.x)
			s._h = Size._clamp(w.y)
		elif isinstance(w, (tuple, list)):
			s._w = Size._clamp(w[0])
			s._h = Size._clamp(w[1]) if len(w) > 1 else 0.0
		elif isinstance(w, dict):
			s._w = Size._clamp(w.get('w', w.get('x', 0.0)))
			s._h = Size._clamp(w.get('h', w.get('y', 0.0)))
		elif isinstance(w, (int, float)):
			s._w = Size._clamp(w)
			s._h = Size._clamp(h)
		else:
			raise TypeError(f"Cannot convert {type(w)} to Size")
		return s

	@property
	def w(self): return self._w
	@w.setter
	def w(self, v): self._w = self._clamp(v)

	@property
	def h(self): return self._h
	@h.setter
	def h(self, v): self._h = self._clamp(v)

	# ── Arithmetic ────────────────────────────────────────────────────────────

	def __add__(self, other):
		o = Size._coerce(other)
		return Size(self._w + o._w, self._h + o._h)

	def __radd__(self, other):
		return self.__add__(other)

	def __sub__(self, other):
		o = Size._coerce(other)
		return Size(self._w - o._w, self._h - o._h)

	def __rsub__(self, other):
		o = Size._coerce(other)
		return Size(o._w - self._w, o._h - self._h)

	def __mul__(self, other):
		o = Size._coerce(other)
		return Size(self._w * o._w, self._h * o._h)

	def __rmul__(self, other):
		return self.__mul__(other)

	def __truediv__(self, other):
		o = Size._coerce(other)
		return Size(self._w / o._w if o._w else 0.0,
					self._h / o._h if o._h else 0.0)

	def __neg__(self):
		return Size(-self._w, -self._h)

	# ── Comparison ────────────────────────────────────────────────────────────

	def __eq__(self, other):
		o = Size._coerce(other)
		return self._w == o._w and self._h == o._h

	def __lt__(self, other):
		o = Size._coerce(other)
		return self._w < o._w and self._h < o._h

	def __le__(self, other):
		o = Size._coerce(other)
		return self._w <= o._w and self._h <= o._h

	# ── Indexing ──────────────────────────────────────────────────────────────

	def __getitem__(self, i: int) -> float:
		if i == 0: return self._w
		if i == 1: return self._h
		raise IndexError(i)

	def __setitem__(self, i: int, v: float):
		if i == 0: self.w = v
		elif i == 1: self.h = v
		else: raise IndexError(i)

	def __iter__(self):
		yield self._w
		yield self._h

	def __len__(self):
		return 2

	# ── Conversion ────────────────────────────────────────────────────────────
	def to_tuple(self) -> tuple[float, float]:
		return (self._w, self._h)

	def __repr__(self):
		return f"({self._w:.3f}, {self._h:.3f})"

class Anchor:
	Left   = 0.0
	Center = 0.5
	Right  = 1.0

class Image:
    def __init__(self, path: str):
        self._path = Path(path)
        if not self._path.exists():
            raise FileNotFoundError(f"File {path} does not exists !")

        self.data = PIL.Image.open(self._path.resolve().as_posix()).convert("RGBA")
        self.texture = immvision.GlTexture(np.array(self.data, dtype=np.uint8))
    
    @property
    def size(self) -> Vec2:
        return Vec2(self.data.width, self.data.height)

    @property
    def textureID(self) -> TextureID:
        return self.texture.texture_id
"""Draw text as glyph outlines for SVGs that GitHub serves as images.

GitHub shows README images through <img>, which cannot load web fonts, and
every visitor has different system fonts. So display text is converted to
outlines here. Each glyph is defined once per SVG and placed with <use>, which
keeps the files small.

The fonts are two SIL OFL families, read from where Windows installs them:
Noto Serif SC (its Latin comes from Source Serif) and LXGW WenKai. Elsewhere,
point FONT_FILES at your copies.
"""
from __future__ import annotations

import os
from functools import lru_cache

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.ttLib import TTFont

_USER = os.path.expandvars(r"%LOCALAPPDATA%\Microsoft\Windows\Fonts")
_SYS = r"C:\Windows\Fonts"

FONT_FILES = {
    "serif": os.path.join(_SYS, "NotoSerifSC-VF.ttf"),
    "kai": os.path.join(_USER, "LXGWWenKai-Regular.ttf"),
}


def num(v: float, nd: int = 2) -> str:
    """Short decimal for SVG attributes."""
    s = f"{v:.{nd}f}".rstrip("0").rstrip(".")
    return "0" if s in ("", "-0") else s


@lru_cache(maxsize=None)
def _load(key: str) -> TTFont:
    return TTFont(FONT_FILES[key], lazy=True)


@lru_cache(maxsize=None)
def face(key: str, weight: float | None = None) -> "Face":
    return Face(key, weight)


class Face:
    """One font file at one weight."""

    def __init__(self, key: str, weight: float | None = None):
        self.key = key
        self.tt = _load(key)
        self.upem = self.tt["head"].unitsPerEm
        variable = "fvar" in self.tt
        self.weight = weight if variable else None
        self.uid = f"{key}@{self.weight}"
        if variable and weight is not None:
            self.glyphs = self.tt.getGlyphSet(location={"wght": weight})
        else:
            self.glyphs = self.tt.getGlyphSet()
        self.cmap = self.tt.getBestCmap()
        os2 = self.tt["OS/2"]
        self.ascender = os2.sTypoAscender
        self.descender = os2.sTypoDescender
        self.cap_height = getattr(os2, "sCapHeight", 0) or 700
        self.x_height = getattr(os2, "sxHeight", 0) or 500
        self._kern = None
        self._vert = None
        self._paths: dict = {}

    # glyph lookup -----------------------------------------------------
    def gname(self, ch: str) -> str:
        g = self.cmap.get(ord(ch))
        if g is None:
            raise KeyError(f"{self.key} has no glyph for {ch!r} (U+{ord(ch):04X})")
        return g

    def advance(self, g: str) -> float:
        return self.glyphs[g].width

    def path(self, g: str) -> str:
        if g not in self._paths:
            pen = SVGPathPen(self.glyphs, ntos=lambda v: "%d" % round(v))
            self.glyphs[g].draw(pen)
            self._paths[g] = pen.getCommands()
        return self._paths[g]

    # OpenType features, read directly (no shaping engine here) ---------
    def kern(self, a: str, b: str) -> float:
        if self._kern is None:
            self._kern = _build_kern(self.tt)
        return self._kern(a, b)

    def vert(self, g: str) -> str:
        if self._vert is None:
            self._vert = _single_subst(self.tt, ("vert", "vrt2"))
        return self._vert.get(g, g)

    def proportional(self, g: str) -> str:
        """CJK fonts draw curly quotes full-width; Latin text wants the narrow forms."""
        if not hasattr(self, "_pwid"):
            self._pwid = _single_subst(self.tt, ("pwid",))
        return self._pwid.get(g, g)


# punctuation shared by Latin and CJK text, which CJK fonts set full-width by default
_LATIN_PUNCT = set("‘’“”—–·…")


def _single_subst(tt: TTFont, tags) -> dict:
    out: dict = {}
    if "GSUB" not in tt:
        return out
    table = tt["GSUB"].table
    for rec in table.FeatureList.FeatureRecord:
        if rec.FeatureTag not in tags:
            continue
        for li in rec.Feature.LookupListIndex:
            lookup = table.LookupList.Lookup[li]
            for st in lookup.SubTable:
                if lookup.LookupType == 7:
                    st = st.ExtSubTable
                mapping = getattr(st, "mapping", None)
                if mapping:
                    for k, v in mapping.items():
                        out.setdefault(k, v)
    return out


def _value_x(vr) -> float:
    if vr is None:
        return 0
    return getattr(vr, "XAdvance", 0) or 0


def _build_kern(tt: TTFont):
    pairs: dict = {}
    classes: list = []
    if "GPOS" in tt:
        table = tt["GPOS"].table
        seen = set()
        for rec in table.FeatureList.FeatureRecord:
            if rec.FeatureTag != "kern":
                continue
            for li in rec.Feature.LookupListIndex:
                if li in seen:
                    continue
                seen.add(li)
                lookup = table.LookupList.Lookup[li]
                for st in lookup.SubTable:
                    ltype = lookup.LookupType
                    if ltype == 9:
                        ltype = st.ExtensionLookupType
                        st = st.ExtSubTable
                    if ltype != 2:
                        continue
                    if st.Format == 1:
                        for first, pset in zip(st.Coverage.glyphs, st.PairSet):
                            for pvr in pset.PairValueRecord:
                                v = _value_x(pvr.Value1)
                                if v:
                                    pairs.setdefault((first, pvr.SecondGlyph), v)
                    elif st.Format == 2:
                        classes.append(
                            (
                                set(st.Coverage.glyphs),
                                st.ClassDef1.classDefs if st.ClassDef1 else {},
                                st.ClassDef2.classDefs if st.ClassDef2 else {},
                                st.Class1Record,
                            )
                        )

    def kern(a: str, b: str) -> float:
        v = pairs.get((a, b))
        if v is not None:
            return v
        for cov, cd1, cd2, recs in classes:
            if a in cov:
                rec = recs[cd1.get(a, 0)].Class2Record[cd2.get(b, 0)]
                return _value_x(rec.Value1)
        return 0

    return kern


class Canvas:
    """Collects glyph definitions for one SVG file and emits text runs."""

    def __init__(self, prefix: str = "g"):
        self.prefix = prefix
        self._defs: dict = {}

    def _ref(self, f: Face, g: str) -> str:
        key = (f.uid, g)
        if key not in self._defs:
            self._defs[key] = (f"{self.prefix}{len(self._defs):x}", f.path(g))
        return self._defs[key][0]

    # layout -------------------------------------------------------------
    def layout(self, f: Face, text: str, tracking: float = 0.0, kern: bool = True):
        """Return [(glyph, x_in_font_units)], total advance in font units."""
        out = []
        x = 0.0
        prev = None
        track = tracking * f.upem
        for ch in text:
            g = f.gname(ch)
            if ch in _LATIN_PUNCT:
                g = f.proportional(g)
            if kern and prev is not None:
                x += f.kern(prev, g)
            out.append((g, x))
            x += f.advance(g) + track
            prev = g
        if text:
            x -= track
        return out, x

    def width(self, f: Face, text: str, size: float, tracking: float = 0.0, kern: bool = True) -> float:
        return self.layout(f, text, tracking, kern)[1] * size / f.upem

    def text(
        self,
        f: Face,
        text: str,
        x: float,
        y: float,
        size: float,
        fill: str | None = None,
        tracking: float = 0.0,
        anchor: str = "start",
        attrs: str = "",
        glyph_attrs=None,
        kern: bool = True,
    ) -> str:
        """A horizontal run with its baseline at y."""
        glyphs, total = self.layout(f, text, tracking, kern)
        s = size / f.upem
        if anchor == "middle":
            x -= total * s / 2
        elif anchor == "end":
            x -= total * s
        fill_attr = f' fill="{fill}"' if fill else ""
        parts = [f'<g transform="translate({num(x)} {num(y)}) scale({num(s, 5)} -{num(s, 5)})"{fill_attr}{(" " + attrs) if attrs else ""}>']
        for i, (g, gx) in enumerate(glyphs):
            if not self._has_ink(f, g):
                continue
            extra = glyph_attrs(i, text[i]) if glyph_attrs else ""
            parts.append(f'<use xlink:href="#{self._ref(f, g)}" x="{num(gx, 1)}"{(" " + extra) if extra else ""}/>')
        parts.append("</g>")
        return "".join(parts)

    def vtext(
        self,
        f: Face,
        text: str,
        cx: float,
        top: float,
        size: float,
        fill: str | None = None,
        tracking: float = 0.0,
        attrs: str = "",
        glyph_attrs=None,
    ) -> str:
        """A vertical column; each em box is centred on cx, the first starts at top."""
        s = size / f.upem
        step = f.upem * (1 + tracking)
        fill_attr = f' fill="{fill}"' if fill else ""
        x0 = cx - f.upem * s / 2
        y0 = top + f.ascender * s
        parts = [f'<g transform="translate({num(x0)} {num(y0)}) scale({num(s, 5)} -{num(s, 5)})"{fill_attr}{(" " + attrs) if attrs else ""}>']
        for i, ch in enumerate(text):
            g = f.vert(f.gname(ch))
            if not self._has_ink(f, g):
                continue
            dx = (f.upem - f.advance(g)) / 2
            extra = glyph_attrs(i, ch) if glyph_attrs else ""
            parts.append(
                f'<use xlink:href="#{self._ref(f, g)}" x="{num(dx, 1)}" y="{num(-i * step, 1)}"{(" " + extra) if extra else ""}/>'
            )
        parts.append("</g>")
        return "".join(parts)

    def vheight(self, f: Face, text: str, size: float, tracking: float = 0.0) -> float:
        n = len(text)
        return (n * (1 + tracking) - tracking) * size if n else 0

    @staticmethod
    def _has_ink(f: Face, g: str) -> bool:
        return bool(f.path(g))

    def defs(self) -> str:
        return "".join(f'<path id="{i}" d="{d}"/>' for (i, d) in self._defs.values())


def svg_doc(width: float, height: float, body: str, canvas: Canvas | None = None, title: str = "", desc: str = "", style: str = "", extra_defs: str = "") -> str:
    """Wrap a body in an SVG root with the glyph defs and an accessible name."""
    defs = (canvas.defs() if canvas else "") + extra_defs
    head = (
        f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
        f'width="{num(width)}" height="{num(height)}" viewBox="0 0 {num(width)} {num(height)}" '
        f'role="img" aria-labelledby="t d">'
        f'<title id="t">{_esc(title)}</title><desc id="d">{_esc(desc)}</desc>'
    )
    style_block = f"<style>{style}</style>" if style else ""
    return f"{head}{style_block}<defs>{defs}</defs>{body}</svg>\n"


def _esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

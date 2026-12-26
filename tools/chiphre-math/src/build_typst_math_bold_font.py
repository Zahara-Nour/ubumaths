#!/usr/bin/env python3
"""
Construit la version grasse de « Chiphre Math » pour Typst, à partir de
static/fonts/chiphre-math-typst/ChiphreMath.ttf (build_typst_math_font.py d'abord).

Elle sert aux formules écrites dans du gras (`**le volume est divisé par $27$**`,
écart V401) : Typst n'épaissit pas une formule de lui-même.

- lettres latines et chiffres : le vrai gras, déjà dans la police maigre
  (U+1D400…, U+1D7CE…), pris tel quel. L'épaissir encore le rendait plus noir que
  le texte (essai du 2026-12-25) ;
- tout le reste (signes, parenthèses, flèches, racines, grec) : tracé maigre épaissi
  de THICKEN unités, et barres de fraction et de racine d'autant ;
- lettres grecques et capitales calligraphiques « grasses » (`bold()` de Typst) :
  les mêmes tracés épaissis.

Largeurs, tailles successives et assemblages ne changent pas.
Sortie : static/fonts/chiphre-math-typst/ChiphreMath-Bold.ttf (famille « Chiphre
Math », graisse 700).
"""

from __future__ import annotations

import unicodedata

import pathops
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib import TTFont

from build_typst_math_font import (
    FAMILY,
    OUTPUT,
    OUTPUT_DIR,
    REPO_ROOT,
    STROKE,
    math_italic_codepoint,
    math_script_codepoint,
)

BOLD_OUTPUT = OUTPUT_DIR / "ChiphreMath-Bold.ttf"

# Épaississement des signes, en unités pour 1000/em (choisi par David parmi 24, 36 et 46)
THICKEN = 36

# Blocs « gras mathématique » déjà dessinés dans la police maigre
TRUE_BOLD = [(0x1D7CE, 10), (0x1D400, 26), (0x1D41A, 26), (0x1D468, 26), (0x1D482, 26)]


def thicken(glyph_set, name: str):
    """Contour du glyphe, épaissi de THICKEN unités (moitié de chaque côté du trait)."""
    path = pathops.Path()
    glyph_set[name].draw(path.getPen(glyphSet=glyph_set))
    path.simplify(fix_winding=True)
    border = pathops.Path(path)
    border.stroke(THICKEN, pathops.LineCap.ROUND_CAP, pathops.LineJoin.ROUND_JOIN, 4)
    border.convertConicsToQuads()
    union = pathops.op(path, border, pathops.PathOp.UNION, fix_winding=True)
    pen = TTGlyphPen(None)
    union.draw(Cu2QuPen(pen, 1.0))
    glyph = pen.glyph()
    glyph.recalcBounds(None)
    return glyph


def bold_sources(codepoint: int) -> list[int]:
    """Caractères maigres dont `codepoint` (grec ou calligraphique gras) est la version grasse."""
    name = unicodedata.name(chr(codepoint), "")
    if "BOLD" not in name or "SANS" in name or "FRAKTUR" in name:
        return []
    base = unicodedata.normalize("NFKC", chr(codepoint))
    if "SCRIPT" in name:
        return [math_script_codepoint(base)] if "A" <= base <= "Z" else []
    italic = math_italic_codepoint(base)
    return ([italic] if italic is not None and "ITALIC" in name else []) + [ord(base)]


def main() -> None:
    font = TTFont(OUTPUT)
    glyph_set = font.getGlyphSet()
    cmap = dict(font.getBestCmap())
    true_bold = {cmap[start + i] for start, count in TRUE_BOLD for i in range(count)}

    thickened = {
        name: thicken(glyph_set, name)
        for name in font.getGlyphOrder()
        if name != ".notdef" and name not in true_bold
    }
    for name, glyph in thickened.items():
        font["glyf"][name] = glyph
        font["hmtx"][name] = (font["hmtx"][name][0], getattr(glyph, "xMin", 0))

    # Caractère -> glyphe : lettres et chiffres ordinaires vers le vrai gras
    additions = {}
    for i in range(10):
        additions[ord("0") + i] = cmap[0x1D7CE + i]
    for i in range(26):
        for lower, upper in ((0x61, 0x1D41A), (0x41, 0x1D400)):
            additions[lower + i] = cmap[upper + i]
            additions[math_italic_codepoint(chr(lower + i))] = cmap[upper + i]
    for codepoint in range(0x1D400, 0x1D800):
        if codepoint in cmap:
            continue
        source = next((c for c in bold_sources(codepoint) if c in cmap), None)
        if source is not None:
            additions[codepoint] = cmap[source]
    for table in font["cmap"].tables:
        for codepoint, name in additions.items():
            if codepoint <= 0xFFFF or table.format == 12:
                table.cmap[codepoint] = name

    constants = font["MATH"].table.MathConstants
    for constant in ("FractionRuleThickness", "RadicalRuleThickness"):
        getattr(constants, constant).Value = STROKE + THICKEN

    # Bit 5 : Bold ; bit 6 : Regular
    font["OS/2"].usWeightClass = 700
    font["OS/2"].fsSelection = (font["OS/2"].fsSelection & ~0x40) | 0x20
    font["head"].macStyle |= 1
    for name_id, value in ((2, "Bold"), (3, f"{FAMILY} Bold"), (4, f"{FAMILY} Bold"), (6, "ChiphreMath-Bold")):
        font["name"].setName(value, name_id, 3, 1, 0x409)

    font.save(BOLD_OUTPUT)
    print(f"{FAMILY} Bold: {len(font.getGlyphOrder())} glyphes -> {BOLD_OUTPUT.relative_to(REPO_ROOT)}")


if __name__ == "__main__":
    main()

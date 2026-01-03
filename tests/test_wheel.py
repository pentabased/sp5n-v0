"""
unit tests for the wheel module
"""

import pytest

from sp5n.wheel import Bend, BendKind, EventKind, SpinError, spin


def test_spin_no_input():
    """
    spin should return None if there is no input
    """
    assert spin({}) is None


def test_spin_unreleased_press():
    """
    spin should return None if no keys were released
    """
    assert spin({"qQ": EventKind.PRESSED}) is None


def test_spin_bloom():
    """
    spin should return a bloom bend if only a glyph key was released
    """
    assert spin({"qQ": EventKind.RELEASED}) == Bend(BendKind.BLOOM, "Q")


def test_spin_chord_and_glyph_release():
    """
    spin should return a bend if a chord and glyph key are released
    """
    assert spin(
        {"enter": EventKind.RELEASED, "zZ": EventKind.RELEASED}
    ) == Bend(BendKind.CANT, "#")


def test_spin_multiple_chords():
    """
    spin should raise SpinError if multiple chord keys are active
    """
    with pytest.raises(SpinError, match="chord keys 'k' and 'c' both active"):
        spin({"enter": EventKind.PRESSED, "right-shift": EventKind.HELD})


def test_spin_multiple_glyphs():
    """
    spin should raise SpinError if multiple glyph keys are active
    """
    with pytest.raises(SpinError, match="glyph keys 'Q' and 'w' both active"):
        spin({"qQ": EventKind.PRESSED, "wW": EventKind.HELD})


def test_spin_unexpected_key():
    """
    spin should raise SpinError if an unexpected key is active
    """
    with pytest.raises(SpinError, match="unexpected key 'unexpected'"):
        spin({"unexpected": EventKind.PRESSED})  # type: ignore


@pytest.mark.parametrize(
    "chord_key,bend_kind,glyph_key,petal",
    [
        ("enter", BendKind.CANT, "zZ", "#"),
        ("right-shift", BendKind.SWERVE, "aA", "a"),
        ("left-shift", BendKind.YANK, "xX", "x"),
        ("space", BendKind.LOOP, "[{", "-"),
    ],
)
def test_spin_valid_bends(chord_key, bend_kind, glyph_key, petal):
    """
    spin should return the correct bend for valid inputs
    """
    inputs = {chord_key: EventKind.RELEASED, glyph_key: EventKind.RELEASED}
    assert spin(inputs) == Bend(bend_kind, petal)


@pytest.mark.parametrize(
    "chord_key,bend_kind,glyph_key,expected_error",
    [
        ("enter", BendKind.CANT, "qQ", "no cant for 'Q'"),
        ("right-shift", BendKind.SWERVE, "jJ", "no swerve for 'j'"),
        ("left-shift", BendKind.YANK, "qQ", "no yank for 'Q'"),
        ("space", BendKind.LOOP, "gG", "no loop for 'G'"),
    ],
)
def test_spin_invalid_bends(chord_key, bend_kind, glyph_key, expected_error):
    """
    spin should raise SpinError for invalid glyphs for a given bend kind
    """
    inputs = {chord_key: EventKind.RELEASED, glyph_key: EventKind.RELEASED}
    with pytest.raises(SpinError, match=expected_error):
        spin(inputs)


def test_spin_chord_release_no_glyph():
    """
    spin should return a bend with the default glyph '-' if only a chord key is released
    """
    assert spin({"enter": EventKind.RELEASED}) == Bend(BendKind.CANT, "-")

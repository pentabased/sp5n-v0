"""
wheel module accepts character input and spins bends in thread to loom
"""

from enum import Enum
from typing import Final, Literal

from sp5n.bend import (
    Bend,
    BendKind,
    cant_glyphs,
    loop_glyphs,
    swerve_glyphs,
    yank_glyphs,
)
from sp5n.petal import Petal

type Key = Literal[
    "qQ",
    "wW",
    "eE",
    "rR",
    "tT",
    "yY",
    "uU",
    "iI",
    "oO",
    "pP",
    "[{",
    "aA",
    "sS",
    "dD",
    "fF",
    "gG",
    "hH",
    "jJ",
    "kK",
    "lL",
    ":;",
    "'\"",
    "zZ",
    "xX",
    "cC",
    "vV",
    "bB",
    "nN",
    "mM",
    ",<",
    ".>",
    "/?",
    "enter",
    "space",
    "left-shift",
    "right-shift",
]


# maps glyph input keys to petals
glyph_key_map: Final[dict[Key, Petal]] = {
    "qQ": "Q",
    "wW": "w",
    "eE": "e",
    "rR": "r",
    "tT": "t",
    "yY": "y",
    "uU": "?",
    "iI": "5",
    "oO": "0",
    "pP": "p",
    "[{": "-",
    "aA": "a",
    "sS": "$",
    "dD": "6",
    "fF": "f",
    "gG": "G",
    "hH": "h",
    "jJ": "j",
    "kK": "k",
    "lL": "7",
    ":;": "*",
    "'\"": "2",
    "zZ": "#",
    "xX": "x",
    "cC": "c",
    "vV": "v",
    "bB": "8",
    "nN": "N",
    "mM": "m",
    ",<": "3",
    ".>": "4",
    "/?": "?",
}

# maps chord input keys to kinds of bends
chord_key_map: Final[dict[Key, BendKind]] = {
    "enter": BendKind.CANT,
    "space": BendKind.LOOP,
    "left-shift": BendKind.YANK,
    "right-shift": BendKind.SWERVE,
}


class EventKind(Enum):
    """
    kinds of key input events
    """

    RELEASED = -1
    HELD = 0
    PRESSED = 1


class SpinError(RuntimeError):
    """
    error raised when spin is called with ambiguous inputs
    """


def spin(inputs: dict[Key, EventKind]) -> Bend | None:
    """
    try to spin a set of key input events into a bend in a thread

    raises SpinError unless there is unambiguously 0 or 1 inputs
    - multiple chord keys are active simultaneously
    - multiple petal keys are active simultaneously
    - unexpected petal key modifying current chord key
    """
    chord: BendKind | None = None
    chord_released: bool = False  # track if a chord key was released
    glyph: Petal | None = None
    glyph_released: bool = False  # track if a glyph key was released

    # loop through inputs
    for key, event in inputs.items():
        # handle chord keys
        if key in chord_key_map:
            if chord is not None:
                raise SpinError(
                    f"chord keys '{chord}' and "
                    f"'{chord_key_map[key]}' both active"
                )
            chord = chord_key_map[key]
            if event == EventKind.RELEASED:
                chord_released = True

        # handle glyph keys
        elif key in glyph_key_map:
            if glyph is not None:
                raise SpinError(
                    f"glyph keys '{glyph}' and "
                    f"'{glyph_key_map[key]}' both active"
                )
            glyph = glyph_key_map[key]
            if event == EventKind.RELEASED:
                glyph_released = True

        else:
            raise SpinError(f"unexpected key '{key}'")

    # if no keys were released do not return a bend
    if not chord_released and not glyph_released:
        return None

    # if there is no active chord key return a bloom or none
    if chord is None:
        if glyph is None:
            return None
        return Bend(BendKind.BLOOM, glyph)

    # if the glyph is none set it to `-` before returning bend
    if glyph is None:
        glyph = "-"

    # check if glyph is valid for active non-bloom bend kind
    match chord:
        case BendKind.CANT:
            if glyph not in cant_glyphs:
                raise SpinError(f"no cant for '{glyph}'")

        case BendKind.SWERVE:
            if glyph not in swerve_glyphs:
                raise SpinError(f"no swerve for '{glyph}'")

        case BendKind.YANK:
            if glyph not in yank_glyphs:
                raise SpinError(f"no yank for '{glyph}'")

        case BendKind.LOOP:
            if glyph not in loop_glyphs:
                raise SpinError(f"no loop for '{glyph}'")

        case _:
            raise SpinError(f"unexpected bend kind '{chord}'")

    return Bend(chord, glyph)

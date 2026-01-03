"""
wheel module accepts character input and publishes to thread
"""

from dataclasses import dataclass
from enum import Enum, StrEnum
from typing import Final, Literal

# utf-8 character encoding for each of the 32 glyphs of pentabased
type Petal = Literal[
    "-",
    "*",
    "2",
    "3",
    "4",
    "?",
    "a",
    "8",
    "c",
    "6",
    "e",
    "f",
    "G",
    "h",
    "5",
    "j",
    "k",
    "7",
    "m",
    "N",
    "0",
    "p",
    "Q",
    "r",
    "$",
    "t",
    "µ",
    "v",
    "w",
    "x",
    "y",
    "#",
]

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


class BendKind(StrEnum):
    """
    kinds of input events that can be encoded in a thread
    """

    CANT = "k"  # enter
    SWERVE = "c"  # right-shift
    YANK = "y"  # left-shift
    LOOP = "7"  # space
    BLOOM = "8"  # no chord key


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

# ```
# -*234?a8c6efGh5jk7mN0pQr$tµvwxy#
# 00000000000000001111111111111111
# 0123456789abcdef0123456789abcdef
# ```
petal_order: Final[dict[Petal, int]] = {
    "-": 0x00,  # [beat]
    "*": 0x01,  # [belonging | addressing]
    "2": 0x02,  # TH
    "3": 0x03,  # DH
    "4": 0x04,  # ER
    "?": 0x05,  # NG
    "a": 0x06,  # AE
    "8": 0x07,  # B
    "c": 0x08,  # S
    "6": 0x09,  # D
    "e": 0x0A,  # EH
    "f": 0x0B,  # F
    "G": 0x0C,  # G
    "h": 0x0D,  # H
    "5": 0x0E,  # IH
    "j": 0x0F,  # JH
    "k": 0x10,  # K
    "7": 0x11,  # L
    "m": 0x12,  # M
    "N": 0x13,  # N
    "0": 0x14,  # OW
    "p": 0x15,  # P
    "Q": 0x16,  # CH
    "r": 0x17,  # R
    "$": 0x18,  # ZH
    "t": 0x19,  # T
    "µ": 0x1A,  # AH
    "v": 0x1B,  # V
    "w": 0x1C,  # W
    "x": 0x1D,  # SH
    "y": 0x1E,  # Y
    "#": 0x1F,  # Z
}


class EventKind(Enum):
    """
    kinds of key input events
    """

    RELEASED = -1
    HELD = 0
    PRESSED = 1


class CantKind(StrEnum):
    """
    kinds of cant actions that can be encoded in a bend
    """

    NOPE = "-"  # undo last input
    THUMP = "#"  # no-op


cant_glyphs: Final[set[Petal]] = {kind.value for kind in CantKind}


class SwerveKind(StrEnum):
    """
    kinds of swerve actions that can be encoded in a bend
    """

    BACK = "a"  # move needle backward one patch
    FORWARD = "d"  # move needle forward one patch
    GROW = "w"  # increase scope of needle to next larger patch
    SHRINK = "$"  # reduce scope of needle to next smaller patch
    SCOOP = "Q"  # expand needle backward
    STRETCH = "e"  # expand needle forward


swerve_glyphs: Final[set[Petal]] = {kind.value for kind in SwerveKind}


class YankKind(StrEnum):
    """
    kinds of yank actions that can be encoded in a bend
    """

    DELETE = "#"
    CUT = "x"
    COPY = "c"
    PASTE = "v"
    BRACKET = "8"


yank_glyphs: Final[set[Petal]] = {kind.value for kind in YankKind}


class LoopKind(StrEnum):
    """
    kinds of loops (document nodes) that can be encoded in a bend
    """

    TAPE = "t"  # document root
    CANTO = "k"
    FIT = "f"
    VERSE = "v"
    LINE = "7"
    NEEM = "-"  # default

    # meta loops that can be set on a tape
    TAG = "#"  # unique 12-glyph identifier for a tape
    CHECK = "Q"  # tag of tape this tape responds to
    SHIB = "x"  # key-value pair where key and value are each a single neem


loop_glyphs: Final[set[Petal]] = {kind.value for kind in LoopKind}


@dataclass
class Bend:
    """
    a single thread input
    """

    kind: BendKind
    order: Petal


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

"""
thread bends encode input from wheel to loom
"""

from dataclasses import dataclass
from enum import StrEnum
from typing import Final

from sp5n.petal import Petal


class BendKind(StrEnum):
    """
    kinds of input events that can be encoded in a thread
    """

    CANT = "k"  # enter
    SWERVE = "c"  # right-shift
    YANK = "y"  # left-shift
    LOOP = "7"  # space
    BLOOM = "8"  # no chord key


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
    OPUS = "0"
    CANTO = "k"
    FIT = "f"
    VERSE = "v"
    LINE = "7"
    NEEM = "-"  # default

    # meta loops
    TAG = "#"  # unique 13-glyph identifier for a warp
    CHECK = "Q"  # tags of tapes this tape responds to
    HASH = "w"  # unique 13-glyph identifier for a weft
    AT = "a"  # clique and handle of spinner to address this tape toward
    HANDLE = "?"  # handle of spinner (single neem)
    CLIQUE = "5"  # clique of spinner (single neem)
    BOX = "8"  # set of shibs labeling a tape
    SHIB = "x"  # key-value pair where key and value are each a single neem
    HEADER = "h"  # holds a single-neem title / header labeling parent loop
    SLUG = "c"  # holds a single-line slug describing parent loop
    ROOT = "r"  # loop kind and warp tag of root node of parent tape


loop_glyphs: Final[set[Petal]] = {kind.value for kind in LoopKind}


@dataclass
class Bend:
    """
    a single thread input
    """

    kind: BendKind
    order: Petal

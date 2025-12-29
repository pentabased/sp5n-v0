"""
wheel module accepts character input and publishes to thread
"""

from dataclasses import dataclass
from enum import Enum, StrEnum
from typing import Final, Literal

type Petal = Literal[
    "-",
    "*",
    "2",
    "3",
    "4",
    "5",
    "6",
    "7",
    "8",
    "?",
    "a",
    "x",
    "c",
    "$",
    "e",
    "f",
    "G",
    "h",
    "y",
    "j",
    "k",
    "&",
    "m",
    "N",
    "0",
    "p",
    "Q",
    "r",
    "t",
    "v",
    "w",
    "z",
]

petal_order: Final[dict[Petal, int]] = {
    "-": 0x00,  # [beat]
    "*": 0x01,  # [belonging | addressing]
    "2": 0x02,  # TH
    "3": 0x03,  # D
    "4": 0x04,  # ER
    "5": 0x05,  # IH
    "6": 0x06,  # DH
    "7": 0x07,  # L
    "8": 0x08,  # B
    "?": 0x09,  # AH
    "a": 0x0A,  # AE
    "x": 0x0B,  # SH
    "c": 0x0C,  # S
    "$": 0x0D,  # ZH
    "e": 0x0E,  # EH
    "f": 0x0F,  # F
    "G": 0x10,  # G
    "h": 0x11,  # H
    "y": 0x12,  # Y
    "j": 0x13,  # JH
    "k": 0x14,  # K
    "&": 0x15,  # NG
    "m": 0x16,  # M
    "N": 0x17,  # N
    "0": 0x18,  # OW
    "p": 0x19,  # P
    "Q": 0x1A,  # CH
    "r": 0x1B,  # R
    "t": 0x1C,  # T
    "v": 0x1D,  # V
    "w": 0x1E,  # W
    "z": 0x1F,  # Z
}


class EventKind(Enum):
    """
    kinds of input events
    """

    RELEASE = -1
    HOLD = 0
    PRESS = 1


class KnotKind(StrEnum):
    """
    kinds of input events that can be encoded in a thread
    """

    SWERVE = "w"
    YANK = "y"
    PATCH = "p"
    NOPE = "N"
    BLOOM = "8"


class SwerveKind(StrEnum):
    """
    kinds of navigation actions that can be encoded in a knot
    """

    BACK = "a"  # move needle backward one patch
    FORWARD = "d"  # move needle forward one patch
    GROW = "w"  # increase scope of needle to next larger patch
    SHRINK = "$"  # reduce scope of needle to next smaller patch
    SCOOP = "Q"  # expand needle backward
    STRETCH = "e"  # expand needle forward


class YankKind(StrEnum):
    """
    kinds of yank actions that can be encoded in a knot
    """

    DELETE = "z"
    CUT = "x"
    COPY = "c"
    PASTE = "v"
    BRACKET = "8"


class PatchKind(StrEnum):
    """
    kinds of document nodes encoded in a knot
    """

    SCREED = "c"  # document root
    BOOK = "k"
    CHAPTER = "Q"
    VERSE = "v"
    BAR = "8"
    NEEM = "N"  # default
    BRACKET = "*"
    ZIP = "z"  # close open screed


@dataclass
class Knot:
    """
    a single input encoded in a thread
    """

    kind: KnotKind
    value: str | None


def spin(inputs: dict[str, EventKind]) -> list[Knot]:
    """
    spin a set of key input events into a list of knots
    """
    # TODO: implement spin logic
    return []

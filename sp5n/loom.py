"""
loom module accepts thread input and records tapes to a corpus

each tape is composed of warps and wefts that refer to skein input
"""

from dataclasses import dataclass
from enum import StrEnum
from typing import TypeVar

from sp5n.petal import Petal


class Tag:
    """
    13-glyph / 64 bit monotonically increasing tag identifying a warp

    - bits 0-34: seconds since the epoch
    - bits 35-45: loom index
    - bits 46-63: counter
    """


class Hash:
    """
    13-glyph / 64 bit hash of the contents of a weft

    in case of a collision a thump `2` no-op is appended to the weft before
    rehashing
    """


class WarpKind(StrEnum):
    """kinds of warp"""

    TAPE = "t"
    OPUS = "0"
    CANTO = "k"
    FIT = "f"
    VERSE = "v"
    LINE = "7"
    CHECK = "Q"
    AT = "a"
    BOX = "8"
    HEADER = "h"
    SLUG = "c"


class WeftKind(StrEnum):
    """kinds of weft"""

    # root wefts hold the tag of a single branch warp
    TAPE = "t"

    # branch wefts hold tags to child warps
    OPUS = "0"
    CANTO = "k"
    FIT = "f"

    # leaf wefts hold petal content directly
    VERSE = "v"
    LINE = "7"
    CHECK = "Q"
    AT = "a"
    BOX = "8"
    HEADER = "h"
    SLUG = "c"


@dataclass
class Warp:
    """
    a warp is identified by a unique tag that also indexes a weft

    * each warp has a kind specified by a warp kind enum
    * each warp has a collection of tags to meta loops indexed by
      the petal glyph for that loop including:
        - box: `8` warp tag of box of key-value shib tags
        - check: `Q` warp tag of check of tags of checked tapes
        - at: `a` warp tag of a list of spinners tape is addressed to
        - header: `h` warp tag of header
        - slug: `c` warp tag of slug
    """

    tag: Tag
    kind: WarpKind
    meta: dict[Petal, Tag]


@dataclass
class Neem:
    blooms: list[Petal]


@dataclass
class Line:
    neems: list[Neem]


@dataclass
class Shib:
    key: Neem
    value: Neem


@dataclass
class Spinner:
    clique: Neem
    handle: Neem


LT = TypeVar("LT", bound=Tag | Neem | Line | Shib | Spinner)


@dataclass
class Weft:
    hash: Hash
    kind: WeftKind
    loops: list[LT]


@dataclass
class Verse:
    header: Neem | None
    slug: Line | None
    Lines: list[Line]


@dataclass
class Fit:
    header: Neem | None
    slug: Line | None
    verses: list[Verse]


@dataclass
class Canto:
    header: Neem | None
    slug: Line | None
    fits: list[Fit]


@dataclass
class Opus:
    header: Neem | None
    slug: Line | None
    cantos: list[Canto]


@dataclass
class Tape:
    tag: Tag
    box: dict[Neem, Shib]
    check: list[Tag]
    at: list[Spinner]
    root: Opus | Canto | Fit | Verse | Line

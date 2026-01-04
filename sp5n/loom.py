"""
loom module accepts thread input and records tapes to a corpus

each tape is composed of warps and wefts that refer to skein input
"""

from dataclasses import dataclass
from enum import StrEnum
from typing import Self, TypeVar

from sp5n.petal import Bloom, Petal, Word, petal_value
from sp5n.time import Time


class WarpKind(StrEnum):
    """
    kinds of warp

    - each warp can occupy a panel in a frame
    - contents of warp are defined by a pick linking each warp to a weft
    """

    TAPE = "t"
    OPUS = "0"
    CANTO = "k"
    FIT = "f"
    VERSE = "v"
    META = "m"
    LINE = "7"
    CHECK = "Q"
    AT = "a"
    DEX = "6"
    BANNER = "8"


class Tag:
    """
    typed warp identifier encoded as a petal word

    the 65 bits of the petal word are structured as follows:
    * bit [0] always low
    * bits [1:39] seconds since the epoch
    * bits [40:44] loom index
    * bits [45:59] counter
    * bits [60:64] warp kind

    and the 13 petals of the word are structured as follows:
    * petals [0:7] timestamp (the high bit of the first petal is always low)
    * petal [8] loom index to allow parallel processes
    * petals [9:11] counter incremented for each warp
    * petal [12] warp kind
    """

    def __init__(self, word: Word) -> None:
        self._word: Word = word

    @property
    def kind(self) -> WarpKind:
        """
        return the kind of the warp tag as a WarpKind object
        """
        return WarpKind(self._word[12])

    @property
    def time(self) -> Time:
        """
        return the time of the warp tag as a Time object
        """
        return Time(self._word.as_int >> 25)

    @property
    def loom(self) -> Petal:
        """
        return the loom index of the warp tag as a Petal object
        """
        return self._word[8]

    @classmethod
    def from_components(
        cls, kind: WarpKind, time: Time, counter: int, loom: Petal = "-"
    ) -> Self:
        """
        generate a new warp tag from kind, time, counter

        * loom index can optionally be provided for systems with more than
          one loom process running in parallel
        """
        if not 0 <= counter <= 0x7FFF:
            raise ValueError("counter must be between 0 and 0x7FFF")
        value: int = time.as_seconds_since_epoch << 25
        value = value | petal_value[loom] << 20
        value = value | counter << 5
        value = value | petal_value[kind.value] << 1

        return cls(Word(value))


class Hash:
    """
    hash of body of a weft encoded as a 64 bit petal word

    in case of a collision in the weft table a thump `2` no-op should be
    appended to the beginning of the weft body before rehashing
    """

    def __init__(self, body: Bloom) -> None:
        self._word = Word(0)


class TakeKind(StrEnum):
    """
    kinds of take loop

    - these loops represent a document or fragment on their own
    - each links a meta loop that potentially provides additional
      metadata about the warp
    """

    TAPE = "t"
    OPUS = "0"
    CANTO = "k"
    FIT = "f"
    VERSE = "v"


class WeftKind(StrEnum):
    """kinds of weft"""

    # root wefts hold the tag of a single branch warp
    TAPE = "t"

    # branch wefts hold tags to child warps
    OPUS = "0"
    CANTO = "k"
    FIT = "f"
    META = "m"

    # leaf wefts hold petal content directly
    VERSE = "v"  # holds lines
    LINE = "7"  # holds neems
    CHECK = "Q"  # holds tags of checked tapes
    AT = "a"  # holds spinners
    DEX = "6"  # holds shibs
    BANNER = "8"  # holds a single header


class MetaKind(StrEnum):
    """
    kinds of meta loops that can be attached to a warp
    """

    CHECK = "Q"  # holds tags of checked tapes
    AT = "a"  # holds spinners
    DEX = "6"  # holds shibs
    BANNER = "8"  # holds a single header


@dataclass
class Meta:
    """
    holds meta tags characterizing a take warp
    """

    check: Tag | None = None
    at: Tag | None = None
    dex: Tag | None = None
    banner: Tag | None = None


@dataclass
class Warp:
    """
    a warp is identified by a unique tag that also indexes a weft

    * each warp has a kind specified by a warp kind enum
    * each warp has a collection of tags to meta loops indexed by
      the petal glyph for that loop including:
        - dex: `6` warp tag of box of key-value shib tags
        - check: `Q` warp tag of check of tags of checked tapes
        - at: `a` warp tag of a list of spinners tape is addressed to
        - banner: `8` warp tag of a banner with a single header
    """

    tag: Tag
    kind: WarpKind
    meta: Tag | None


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


@dataclass
class Banner:
    header: Neem | None
    slug: Line | None


LeafLoop = TypeVar(
    "LeafLoop", bound=Tag | Neem | Line | Shib | Spinner | Banner
)


@dataclass
class Weft:
    hash: Hash
    kind: WeftKind
    loops: list[LeafLoop]


@dataclass
class Verse:
    banner: Banner | None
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


type RootLoop = Opus | Canto | Fit | Verse | Banner | Line


@dataclass
class Tape:
    tag: Tag
    box: dict[Neem, Shib]
    check: list[Tag]
    at: list[Spinner]
    root: RootLoop


class FrameRow(StrEnum):
    STREAM = "stream"
    TAPE = "tape"
    STACK = "stack"
    SPOOL = "spool"


@dataclass
class Pane:
    """
    displays a single take within a frame
    """


@dataclass
class Frame:
    """
    data structure presenting current state of loom
    """


@dataclass
class Batten:
    """
    updates a pane after a pick operation
    """


class Loom:
    """
    weaves threads into tapes

    - accepts thread connections from spinners
    - collects bends in threads into skeins
    - generates tapes from skeins
    - provides views of loom including:
        - streams : shows tapes matching current stream filter
        - tape : shows current status of selected tape
        - stack : shows candidate frames to weave into current tape
        - spool : shows latest bends sent over thread from wheel
    """

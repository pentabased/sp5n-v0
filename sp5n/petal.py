"""
defines utf-8 glyphs for the 32 petals of pentabased

```
-*234?a8c6efGh5jk7mN0pQr$tµvwxy#
00000000000000001111111111111111
0123456789abcdef0123456789abcdef
```
"""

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

petal_order: Final[tuple[Petal, ...]] = (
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
)

petal_value: Final[dict[Petal, int]] = {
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

# tuple of 13 (`h` in pentabased) petals describing 65 bits
# - used to hold a 64 bit standard word
# - the high bit of the first petal should always be zero to avoid loss
#   when converting to a 64 bit integer
type HPetal = tuple[
    Petal,
    Petal,
    Petal,
    Petal,
    Petal,
    Petal,
    Petal,
    Petal,
    Petal,
    Petal,
    Petal,
    Petal,
    Petal,
]


class Word:
    """
    stores a 64 bit standard word as a tuple of 13 petals

    * the high bit of the first petal should always be zero to avoid loss
      when converting to a 64 bit integer
    """

    def __init__(self, value: HPetal | int):
        if isinstance(value, int):
            self._value = value
        else:
            self._value = 0
            for petal in value:
                self._value << 5
                self._value |= petal_value[petal]

        if self._value.bit_length() > 63:
            raise ValueError(
                f"value '{self._value}' wont fit in a 64 bit signed integer"
            )

    @property
    def as_int(self) -> int:
        return self._value

    @property
    def as_petals(self) -> HPetal:
        petals = []
        for i in range(12, -1, -1):
            order: int = (self._value >> (i * 5)) & 0x1F
            petals.append(petal_order[order])
        return tuple(petals)

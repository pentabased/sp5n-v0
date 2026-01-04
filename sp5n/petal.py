"""
defines utf-8 glyphs for the 32 petals of pentabased

also provides a petal representation for a 64 bit word of memory as a
tuple of 13 petals with the high bit of the first petal restricted to 0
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
    "-",  # 0x00 0b00000
    "*",  # 0x01 0b00001
    "2",  # 0x02 0b00010
    "3",  # 0x03 0b00011
    "4",  # 0x04 0b00100
    "?",  # 0x05 0b00101
    "a",  # 0x06 0b00110
    "8",  # 0x07 0b00111
    "c",  # 0x08 0b01000
    "6",  # 0x09 0b01001
    "e",  # 0x0A 0b01010
    "f",  # 0x0B 0b01011
    "G",  # 0x0C 0b01100
    "h",  # 0x0D 0b01101
    "5",  # 0x0E 0b01110
    "j",  # 0x0F 0b01111
    "k",  # 0x10 0b10000
    "7",  # 0x11 0b10001
    "m",  # 0x12 0b10010
    "N",  # 0x13 0b10011
    "0",  # 0x14 0b10100
    "p",  # 0x15 0b10101
    "Q",  # 0x16 0b10110
    "r",  # 0x17 0b10111
    "$",  # 0x18 0b11000
    "t",  # 0x19 0b11001
    "µ",  # 0x1A 0b11010
    "v",  # 0x1B 0b11011
    "w",  # 0x1C 0b11100
    "x",  # 0x1D 0b11101
    "y",  # 0x1E 0b11110
    "#",  # 0x1F 0b11111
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
      when converting to a 64 bit signed integer
    * if initializing with an int the value must fit in a 64 bit signed integer
    """

    def __init__(self, value: HPetal | int):
        if isinstance(value, int):
            if not -(2**63) <= value < 2**63:
                raise ValueError(
                    f"int value '{value}' wont fit in a 64 bit signed integer"
                )
            self._value = value
        else:
            if petal_value[value[0]] & 0x10:
                raise ValueError("high bit of the first petal must be zero")
            self._value = 0
            for petal in value:
                self._value = (self._value << 5) | petal_value[petal]

    @property
    def as_int(self) -> int:
        return self._value

    @property
    def as_petals(self) -> HPetal:
        petals = []

        # python bigint gives high 65th bit for negative values
        value: int = self._value & 0xFFFFFFFFFFFFFFFF

        for i in range(12, -1, -1):
            order: int = (value >> (i * 5)) & 0x1F
            petals.append(petal_order[order])

        return tuple(petals)

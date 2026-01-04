"""
unit tests for the petal module
"""

import pytest

from sp5n.petal import Bloom, Word


def test_word_from_bloom():
    """
    Tests that a Word object can be created from an Bloom sequence
    and that the integer and petal representations are correct.
    """
    bloom_input: Bloom = Bloom(("-",) * 11 + ("*", "2"))
    word = Word(bloom_input)
    expected_int = (1 << 5) | 2
    assert word.as_int == expected_int
    assert word.as_bloom == bloom_input


def test_word_from_int():
    """
    Tests that a Word object can be created from an integer
    and that the integer and petal representations are correct.
    """
    int_input = 12345
    word = Word(int_input)
    expected_bloom: Bloom = Bloom(("-",) * 10 + ("G", "*", "t"))
    assert word.as_bloom == expected_bloom
    assert word.as_int == int_input


def test_word_from_large_int():
    """
    Tests that creating a Word from a large integer preserves the value.
    """
    # largest positive value that can be represented in a 64-bit signed integer
    large_int = (2**63) - 1
    word = Word(large_int)
    assert word.as_int == large_int
    # the signed 64 bit integer representation of 2**63-1 is 0x7FFFFFFFFFFFFFFF
    #
    # when expanded to 65 bits this is 13 groups of 5 bits,
    # with the top two bits being 0 and the next 63 bits are all 1s
    #
    # the groups of 5 bits are:
    expected_bloom: Bloom = Bloom(
        (
            "8",  #  7 - 0b00111
            "#",  # 31 - 0b11111
            "#",  # 31 - 0b11111
            "#",  # 31 - 0b11111
            "#",  # 31 - 0b11111
            "#",  # 31 - 0b11111
            "#",  # 31 - 0b11111
            "#",  # 31 - 0b11111
            "#",  # 31 - 0b11111
            "#",  # 31 - 0b11111
            "#",  # 31 - 0b11111
            "#",  # 31 - 0b11111
            "#",  # 31 - 0b11111
        )
    )
    assert word.as_bloom == expected_bloom


def test_word_from_small_int():
    """
    Tests that creating a Word from a small integer preserves the value.
    """
    # largest negative value that can be represented in a 64-bit signed integer
    small_int = -(2**63)
    word = Word(small_int)
    assert word.as_int == small_int
    # the signed 64 bit integer representation of -(2**63) is 0x8000000000000000
    #
    # when expanded to 65 bits this is 13 groups of 5 bits, with the top bit
    # being 0, the second bit being 1 and the next 63 bits are all 0s
    #
    # the groups of 5 bits are:
    expected_bloom: Bloom = Bloom(
        (
            "c",  # 8 - 0b01000
            "-",  # 0 - 0b00000
            "-",  # 0 - 0b00000
            "-",  # 0 - 0b00000
            "-",  # 0 - 0b00000
            "-",  # 0 - 0b00000
            "-",  # 0 - 0b00000
            "-",  # 0 - 0b00000
            "-",  # 0 - 0b00000
            "-",  # 0 - 0b00000
            "-",  # 0 - 0b00000
            "-",  # 0 - 0b00000
            "-",  # 0 - 0b00000
        )
    )
    assert word.as_bloom == expected_bloom


def test_word_from_negative_int():
    """
    Tests that creating a Word from negative 1 preserves the value.
    """
    # largest positive value that can be represented in a 64-bit signed integer
    small_int = -1
    word = Word(small_int)
    assert word.as_int == small_int
    # the signed 64 bit integer representation of -1 is 0xFFFFFFFFFFFFFFFF
    #
    # when expanded to 65 bits this is 13 groups of 5 bits, with the top bit
    # being 0 and the next 64 bits are all 1s
    #
    # the groups of 5 bits are:
    expected_petals: Bloom = Bloom(
        (
            "j",  # 15 - 0b01111
            "#",  # 31 - 0b11111
            "#",  # 31 - 0b11111
            "#",  # 31 - 0b11111
            "#",  # 31 - 0b11111
            "#",  # 31 - 0b11111
            "#",  # 31 - 0b11111
            "#",  # 31 - 0b11111
            "#",  # 31 - 0b11111
            "#",  # 31 - 0b11111
            "#",  # 31 - 0b11111
            "#",  # 31 - 0b11111
            "#",  # 31 - 0b11111
        )
    )
    assert word.as_bloom == expected_petals


def test_word_invalid_int():
    """
    Tests that a ValueError is raised if the integer is too large.
    """
    with pytest.raises(
        ValueError,
        match="value '9223372036854775808' wont fit in a 64 bit signed integer",
    ):
        Word(2**63)


def test_word_invalid_bloom():
    """
    Tests that a ValueError is raised if the first petal of an HPetal
    has its high bit set.
    """
    invalid_bloom: Bloom = Bloom(("k",) + ("-",) * 12)
    with pytest.raises(
        ValueError, match="cant create word from a bloom with more than 64 bits"
    ):
        Word(invalid_bloom)

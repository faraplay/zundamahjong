import pytest

from zundamahjong.mahjong.shanten.calculate_shanten import suit_shanten_data
from zundamahjong.mahjong.shanten.generate_data import generate_table
from zundamahjong.mahjong.shanten.suit_shanten_table import (
    FreqsGenerator,
    SUIT_TABLE_MAX_TILE_COUNT,
    SUIT_SHANTEN_TABLE,
)


class TestShantenSuit:
    def test_suit_shanten_1(self) -> None:
        data = suit_shanten_data([1, 0, 0, 0, 0, 0, 0, 0, 0])
        assert data == [
            [0, 0b000_000_000],
            [1, 0b100_000_000],
            [1, 0b111_000_000],
            [1, 0b111_111_111],
            [1, 0b111_111_111],
            [1, 0b111_111_111],
            [1, 0b111_111_111],
            [1, 0b111_111_111],
            [1, 0b111_111_111],
            [1, 0b111_111_111],
        ]

    def test_suit_shanten_5(self) -> None:
        data = suit_shanten_data([0, 0, 0, 0, 1, 0, 0, 0, 0])
        assert data == [
            [0, 0b000_000_000],
            [1, 0b000_010_000],
            [1, 0b001_111_100],
            [1, 0b111_111_111],
            [1, 0b111_111_111],
            [1, 0b111_111_111],
            [1, 0b111_111_111],
            [1, 0b111_111_111],
            [1, 0b111_111_111],
            [1, 0b111_111_111],
        ]

    def test_suit_shanten_34(self) -> None:
        data = suit_shanten_data([0, 0, 1, 1, 0, 0, 0, 0, 0])
        assert data == [
            [0, 0b000_000_000],
            [1, 0b001_100_000],
            [2, 0b010_010_000],
            [2, 0b111_111_111],
            [2, 0b111_111_111],
            [2, 0b111_111_111],
            [2, 0b111_111_111],
            [2, 0b111_111_111],
            [2, 0b111_111_111],
            [2, 0b111_111_111],
        ]

    def test_suit_shanten_2344(self) -> None:
        data = suit_shanten_data([0, 1, 1, 2, 0, 0, 0, 0, 0])
        assert data == [
            [0, 0b000_000_000],
            [2, 0b000_000_000],
            [3, 0b000_000_000],
            [4, 0b100_100_000],
            [4, 0b111_111_000],
            [4, 0b111_111_111],
            [4, 0b111_111_111],
            [4, 0b111_111_111],
            [4, 0b111_111_111],
            [4, 0b111_111_111],
        ]

    def test_suit_shanten_233444556(self) -> None:
        data = suit_shanten_data([0, 1, 2, 3, 2, 1, 0, 0, 0])
        assert data == [
            [0, 0b000_000_000],
            [2, 0b000_000_000],
            [3, 0b000_000_000],
            [5, 0b000_000_000],
            [6, 0b000_000_000],
            [7, 0b111_111_100],
            [9, 0b000_000_000],
            [9, 0b111_111_111],
            [9, 0b111_111_111],
            [9, 0b111_111_111],
        ]

    def test_suit_shanten_10_tiles(self) -> None:
        data = suit_shanten_data([0, 1, 2, 3, 2, 1, 0, 1, 0])
        assert data == [
            [0, 0b000_000_000],
            [2, 0b000_000_000],
            [3, 0b000_000_000],
            [5, 0b000_000_000],
            [6, 0b000_000_000],
            [7, 0b111_111_110],
            [9, 0b000_000_000],
            [10, 0b000_000_010],
            [10, 0b001_001_111],
            [10, 0b111_111_111],
        ]

    def test_suit_shanten_11_tiles(self) -> None:
        data = suit_shanten_data([0, 1, 2, 3, 2, 1, 0, 2, 0])
        assert data == [
            [0, 0b000_000_000],
            [2, 0b000_000_000],
            [3, 0b000_000_000],
            [5, 0b000_000_000],
            [6, 0b000_000_000],
            [8, 0b000_000_000],
            [9, 0b000_000_000],
            [11, 0b000_000_000],
            [11, 0b000_000_010],
            [11, 0b111_111_111],
        ]

    def test_suit_shanten_12_tiles(self) -> None:
        data = suit_shanten_data([0, 1, 3, 3, 2, 1, 0, 2, 0])
        assert data == [
            [0, 0b000_000_000],
            [2, 0b000_000_000],
            [3, 0b000_000_000],
            [5, 0b000_000_000],
            [6, 0b000_000_000],
            [8, 0b000_000_000],
            [9, 0b000_000_000],
            [11, 0b000_000_000],
            [11, 0b000_000_110],
            [12, 0b111_111_110],
        ]

    def test_suit_shanten_13_tiles(self) -> None:
        data = suit_shanten_data([1, 1, 3, 3, 2, 1, 0, 2, 0])
        assert data == [
            [0, 0b000_000_000],
            [2, 0b000_000_000],
            [3, 0b000_000_000],
            [5, 0b000_000_000],
            [6, 0b000_000_000],
            [8, 0b000_000_000],
            [9, 0b000_000_000],
            [11, 0b000_000_000],
            [11, 0b010_010_110],
            [13, 0b010_010_000],
        ]

    def test_suit_shanten_matches_table(self) -> None:
        table = generate_table(SUIT_TABLE_MAX_TILE_COUNT)
        for freqs in FreqsGenerator.freqs(SUIT_TABLE_MAX_TILE_COUNT):
            assert table[tuple(freqs)] == SUIT_SHANTEN_TABLE[tuple(freqs)]

    @pytest.mark.slow
    def test_suit_shanten_matches_table_slow(self) -> None:
        for freqs in FreqsGenerator.freqs(SUIT_TABLE_MAX_TILE_COUNT):
            assert suit_shanten_data(freqs, None) == [
                [datum >> 9, datum & 0b111_111_111]
                for datum in SUIT_SHANTEN_TABLE[tuple(freqs)]
            ]

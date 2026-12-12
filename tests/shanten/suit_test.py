import pytest

from zundamahjong.mahjong.shanten.calculate_shanten import suit_shanten_data
from zundamahjong.mahjong.shanten.generate_data import generate_table
from zundamahjong.mahjong.shanten.suit_shanten_table import (
    FreqsGenerator,
    SUIT_TABLE_MAX_TILE_COUNT,
    SUIT_SHANTEN_TABLE,
)
from zundamahjong.mahjong.tile import MAX_TILE_VALUE


class TestShantenSuit:
    def test_suit_shanten_1(self) -> None:
        data = suit_shanten_data(0, [1, 0, 0, 0, 0, 0, 0, 0, 0])
        assert data == [
            (0, 0b000_000_000 << (MAX_TILE_VALUE - 9)),
            (1, 0b100_000_000 << (MAX_TILE_VALUE - 9)),
            (1, 0b111_000_000 << (MAX_TILE_VALUE - 9)),
            (1, 0b111_111_111 << (MAX_TILE_VALUE - 9)),
            (1, 0b111_111_111 << (MAX_TILE_VALUE - 9)),
            (1, 0b111_111_111 << (MAX_TILE_VALUE - 9)),
            (1, 0b111_111_111 << (MAX_TILE_VALUE - 9)),
            (1, 0b111_111_111 << (MAX_TILE_VALUE - 9)),
            (1, 0b111_111_111 << (MAX_TILE_VALUE - 9)),
            (1, 0b111_111_111 << (MAX_TILE_VALUE - 9)),
        ]

    def test_suit_shanten_5(self) -> None:
        data = suit_shanten_data(0, [0, 0, 0, 0, 1, 0, 0, 0, 0])
        assert data == [
            (0, 0b000_000_000 << (MAX_TILE_VALUE - 9)),
            (1, 0b000_010_000 << (MAX_TILE_VALUE - 9)),
            (1, 0b001_111_100 << (MAX_TILE_VALUE - 9)),
            (1, 0b111_111_111 << (MAX_TILE_VALUE - 9)),
            (1, 0b111_111_111 << (MAX_TILE_VALUE - 9)),
            (1, 0b111_111_111 << (MAX_TILE_VALUE - 9)),
            (1, 0b111_111_111 << (MAX_TILE_VALUE - 9)),
            (1, 0b111_111_111 << (MAX_TILE_VALUE - 9)),
            (1, 0b111_111_111 << (MAX_TILE_VALUE - 9)),
            (1, 0b111_111_111 << (MAX_TILE_VALUE - 9)),
        ]

    def test_suit_shanten_34(self) -> None:
        data = suit_shanten_data(0, [0, 0, 1, 1, 0, 0, 0, 0, 0])
        assert data == [
            (0, 0b000_000_000 << (MAX_TILE_VALUE - 9)),
            (1, 0b001_100_000 << (MAX_TILE_VALUE - 9)),
            (2, 0b010_010_000 << (MAX_TILE_VALUE - 9)),
            (2, 0b111_111_111 << (MAX_TILE_VALUE - 9)),
            (2, 0b111_111_111 << (MAX_TILE_VALUE - 9)),
            (2, 0b111_111_111 << (MAX_TILE_VALUE - 9)),
            (2, 0b111_111_111 << (MAX_TILE_VALUE - 9)),
            (2, 0b111_111_111 << (MAX_TILE_VALUE - 9)),
            (2, 0b111_111_111 << (MAX_TILE_VALUE - 9)),
            (2, 0b111_111_111 << (MAX_TILE_VALUE - 9)),
        ]

    def test_suit_shanten_2344(self) -> None:
        data = suit_shanten_data(0, [0, 1, 1, 2, 0, 0, 0, 0, 0])
        assert data == [
            (0, 0b000_000_000 << (MAX_TILE_VALUE - 9)),
            (2, 0b000_000_000 << (MAX_TILE_VALUE - 9)),
            (3, 0b000_000_000 << (MAX_TILE_VALUE - 9)),
            (4, 0b100_100_000 << (MAX_TILE_VALUE - 9)),
            (4, 0b111_111_000 << (MAX_TILE_VALUE - 9)),
            (4, 0b111_111_111 << (MAX_TILE_VALUE - 9)),
            (4, 0b111_111_111 << (MAX_TILE_VALUE - 9)),
            (4, 0b111_111_111 << (MAX_TILE_VALUE - 9)),
            (4, 0b111_111_111 << (MAX_TILE_VALUE - 9)),
            (4, 0b111_111_111 << (MAX_TILE_VALUE - 9)),
        ]

    def test_suit_shanten_233444556(self) -> None:
        data = suit_shanten_data(0, [0, 1, 2, 3, 2, 1, 0, 0, 0])
        assert data == [
            (0, 0b000_000_000 << (MAX_TILE_VALUE - 9)),
            (2, 0b000_000_000 << (MAX_TILE_VALUE - 9)),
            (3, 0b000_000_000 << (MAX_TILE_VALUE - 9)),
            (5, 0b000_000_000 << (MAX_TILE_VALUE - 9)),
            (6, 0b000_000_000 << (MAX_TILE_VALUE - 9)),
            (7, 0b111_111_100 << (MAX_TILE_VALUE - 9)),
            (9, 0b000_000_000 << (MAX_TILE_VALUE - 9)),
            (9, 0b111_111_111 << (MAX_TILE_VALUE - 9)),
            (9, 0b111_111_111 << (MAX_TILE_VALUE - 9)),
            (9, 0b111_111_111 << (MAX_TILE_VALUE - 9)),
        ]

    def test_suit_shanten_10_tiles(self) -> None:
        data = suit_shanten_data(0, [0, 1, 2, 3, 2, 1, 0, 1, 0])
        assert data == [
            (0, 0b000_000_000 << (MAX_TILE_VALUE - 9)),
            (2, 0b000_000_000 << (MAX_TILE_VALUE - 9)),
            (3, 0b000_000_000 << (MAX_TILE_VALUE - 9)),
            (5, 0b000_000_000 << (MAX_TILE_VALUE - 9)),
            (6, 0b000_000_000 << (MAX_TILE_VALUE - 9)),
            (7, 0b111_111_110 << (MAX_TILE_VALUE - 9)),
            (9, 0b000_000_000 << (MAX_TILE_VALUE - 9)),
            (10, 0b000_000_010 << (MAX_TILE_VALUE - 9)),
            (10, 0b001_001_111 << (MAX_TILE_VALUE - 9)),
            (10, 0b111_111_111 << (MAX_TILE_VALUE - 9)),
        ]

    def test_suit_shanten_11_tiles(self) -> None:
        data = suit_shanten_data(0, [0, 1, 2, 3, 2, 1, 0, 2, 0])
        assert data == [
            (0, 0b000_000_000 << (MAX_TILE_VALUE - 9)),
            (2, 0b000_000_000 << (MAX_TILE_VALUE - 9)),
            (3, 0b000_000_000 << (MAX_TILE_VALUE - 9)),
            (5, 0b000_000_000 << (MAX_TILE_VALUE - 9)),
            (6, 0b000_000_000 << (MAX_TILE_VALUE - 9)),
            (8, 0b000_000_000 << (MAX_TILE_VALUE - 9)),
            (9, 0b000_000_000 << (MAX_TILE_VALUE - 9)),
            (11, 0b000_000_000 << (MAX_TILE_VALUE - 9)),
            (11, 0b000_000_010 << (MAX_TILE_VALUE - 9)),
            (11, 0b111_111_111 << (MAX_TILE_VALUE - 9)),
        ]

    def test_suit_shanten_12_tiles(self) -> None:
        data = suit_shanten_data(0, [0, 1, 3, 3, 2, 1, 0, 2, 0])
        assert data == [
            (0, 0b000_000_000 << (MAX_TILE_VALUE - 9)),
            (2, 0b000_000_000 << (MAX_TILE_VALUE - 9)),
            (3, 0b000_000_000 << (MAX_TILE_VALUE - 9)),
            (5, 0b000_000_000 << (MAX_TILE_VALUE - 9)),
            (6, 0b000_000_000 << (MAX_TILE_VALUE - 9)),
            (8, 0b000_000_000 << (MAX_TILE_VALUE - 9)),
            (9, 0b000_000_000 << (MAX_TILE_VALUE - 9)),
            (11, 0b000_000_000 << (MAX_TILE_VALUE - 9)),
            (11, 0b000_000_110 << (MAX_TILE_VALUE - 9)),
            (12, 0b111_111_110 << (MAX_TILE_VALUE - 9)),
        ]

    def test_suit_shanten_13_tiles(self) -> None:
        data = suit_shanten_data(0, [1, 1, 3, 3, 2, 1, 0, 2, 0])
        assert data == [
            (0, 0b000_000_000 << (MAX_TILE_VALUE - 9)),
            (2, 0b000_000_000 << (MAX_TILE_VALUE - 9)),
            (3, 0b000_000_000 << (MAX_TILE_VALUE - 9)),
            (5, 0b000_000_000 << (MAX_TILE_VALUE - 9)),
            (6, 0b000_000_000 << (MAX_TILE_VALUE - 9)),
            (8, 0b000_000_000 << (MAX_TILE_VALUE - 9)),
            (9, 0b000_000_000 << (MAX_TILE_VALUE - 9)),
            (11, 0b000_000_000 << (MAX_TILE_VALUE - 9)),
            (11, 0b010_010_110 << (MAX_TILE_VALUE - 9)),
            (13, 0b010_010_000 << (MAX_TILE_VALUE - 9)),
        ]

    def test_suit_shanten_matches_table(self) -> None:
        table = generate_table(SUIT_TABLE_MAX_TILE_COUNT)
        for freqs in FreqsGenerator.freqs(SUIT_TABLE_MAX_TILE_COUNT):
            assert table[tuple(freqs)] == SUIT_SHANTEN_TABLE[tuple(freqs)]

    @pytest.mark.slow
    def test_suit_shanten_matches_table_slow(self) -> None:
        for freqs in FreqsGenerator.freqs(SUIT_TABLE_MAX_TILE_COUNT):
            assert suit_shanten_data(0, freqs, None) == [
                (datum >> 9, (datum & 0b111_111_111) << (MAX_TILE_VALUE - 9))
                for datum in SUIT_SHANTEN_TABLE[tuple(freqs)]
            ]

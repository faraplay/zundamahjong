from zundamahjong.mahjong.shanten.calculate_shanten import calculate_shanten
from zundamahjong.mahjong.tile import tiles_to_flags


class TestShanten:
    def test_shanten_1shanten_small(self) -> None:
        shanten, useful_tiles = calculate_shanten([2, 3, 15, 32])
        assert shanten == 1
        assert useful_tiles == tiles_to_flags([1, 4, 15, 32])

    def test_shanten_1shanten(self) -> None:
        shanten, useful_tiles = calculate_shanten(
            [5, 6, 7, 8, 9, 17, 18, 19, 23, 24, 29, 29, 29]
        )
        assert shanten == 1
        assert useful_tiles == tiles_to_flags([4, 5, 6, 7, 8, 9, 22, 23, 24, 25])

    def test_shanten_2shanten(self) -> None:
        shanten, useful_tiles = calculate_shanten(
            [7, 8, 12, 14, 18, 18, 23, 24, 24, 26, 27, 27, 28]
        )
        assert shanten == 2
        assert useful_tiles == tiles_to_flags([6, 9, 13, 18, 22, 24, 25])

    def test_shanten_2shanten_allow7pairs(self) -> None:
        shanten, useful_tiles = calculate_shanten(
            [3, 4, 4, 11, 12, 13, 17, 17, 24, 26, 26, 35, 35]
        )
        assert shanten == 2
        assert useful_tiles == tiles_to_flags(
            [2, 3, 4, 5, 11, 12, 13, 17, 24, 25, 26, 35]
        )

    def test_shanten_3shanten(self) -> None:
        shanten, useful_tiles = calculate_shanten(
            [14, 17, 18, 22, 24, 25, 26, 27, 28, 33, 35, 37, 37]
        )
        assert shanten == 3
        assert useful_tiles == tiles_to_flags(
            [
                12,
                13,
                14,
                15,
                16,
                19,
                21,
                22,
                23,
                24,
                25,
                26,
                27,
                28,
                29,
                33,
                35,
                37,
            ]
        )

    def test_shanten_4shanten_allow7pairs_allow13orphans(self) -> None:
        shanten, useful_tiles = calculate_shanten(
            [1, 9, 11, 19, 21, 23, 31, 31, 31, 31, 32, 32, 33]
        )
        assert shanten == 4
        assert useful_tiles == tiles_to_flags(
            [
                1,
                2,
                3,
                7,
                8,
                9,
                11,
                12,
                13,
                17,
                18,
                19,
                21,
                22,
                23,
                29,
                31,
                32,
                33,
                34,
                35,
                36,
                37,
            ]
        )

    def test_shanten_3player(self) -> None:
        shanten, useful_tiles = calculate_shanten([1, 9, 25, 25], is_3player=True)
        assert shanten == 1
        assert useful_tiles == tiles_to_flags([1, 9, 25])

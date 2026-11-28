from zundamahjong.mahjong.shanten.calculate_shanten import honours_shanten_data


class TestShantenHonours:
    def test_honours_shanten_1(self) -> None:
        data = honours_shanten_data([1, 0, 0, 0, 0, 0, 0])
        assert data == [
            [0, 0b0000_000],
            [1, 0b1000_000],
            [1, 0b1000_000],
            [1, 0b1111_111],
            [1, 0b1111_111],
            [1, 0b1111_111],
            [1, 0b1111_111],
            [1, 0b1111_111],
            [1, 0b1111_111],
            [1, 0b1111_111],
        ]

    def test_honours_shanten_112(self) -> None:
        data = honours_shanten_data([2, 1, 0, 0, 0, 0, 0])
        assert data == [
            [0, 0b0000_000],
            [2, 0b0000_000],
            [2, 0b1000_000],
            [3, 0b1100_000],
            [3, 0b1100_000],
            [3, 0b1111_111],
            [3, 0b1111_111],
            [3, 0b1111_111],
            [3, 0b1111_111],
            [3, 0b1111_111],
        ]

    def test_honours_shanten_11123(self) -> None:
        data = honours_shanten_data([3, 1, 1, 0, 0, 0, 0])
        assert data == [
            [0, 0b0000_000],
            [2, 0b0000_000],
            [3, 0b0000_000],
            [4, 0b0110_000],
            [4, 0b0110_000],
            [5, 0b0110_000],
            [5, 0b0110_000],
            [5, 0b1111_111],
            [5, 0b1111_111],
            [5, 0b1111_111],
        ]

    def test_honours_shanten_112234(self) -> None:
        data = honours_shanten_data([2, 2, 1, 1, 0, 0, 0])
        assert data == [
            [0, 0b0000_000],
            [2, 0b0000_000],
            [2, 0b1100_000],
            [4, 0b1100_000],
            [4, 0b1100_000],
            [5, 0b1111_000],
            [5, 0b1111_000],
            [6, 0b1111_000],
            [6, 0b1111_000],
            [6, 0b1111_111],
        ]

    def test_honours_shanten_11112234(self) -> None:
        data = honours_shanten_data([4, 2, 1, 1, 0, 0, 0])
        assert data == [
            [0, 0b0000_000],
            [2, 0b0000_000],
            [3, 0b0000_000],
            [5, 0b0000_000],
            [5, 0b0100_000],
            [6, 0b1111_000],
            [6, 0b1111_000],
            [7, 0b1111_000],
            [7, 0b1111_000],
            [8, 0b1111_000],
        ]

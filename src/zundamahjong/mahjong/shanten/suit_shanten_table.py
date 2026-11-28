import base64
from collections.abc import Iterator
import struct
from typing import final
import zlib

try:
    from . import suit_data_generated

    generated_version = getattr(suit_data_generated, "VERSION", None)
    generated_data = getattr(suit_data_generated, "SUIT_SHANTEN_DATA", None)
except ImportError:
    generated_version = None
    generated_data = None

SUIT_TABLE_VERSION = 1
SUIT_TABLE_MAX_TILE_COUNT = 9
SUIT_TABLE_ROW = struct.Struct("<9H")


@final
class FreqsGenerator:
    def __init__(self) -> None:
        self.tile_freqs = [0, 0, 0, 0, 0, 0, 0, 0, 0]

    def _freqs(self, tile: int, tile_count_remaining: int) -> Iterator[list[int]]:
        # - Must have self.tile_freqs[later_tile] == 0 for all later_tile > tile
        # - self.tile_freqs always has length 9
        # - self.tile_freqs has the same value between
        #     when this function is called and when it exits
        yield self.tile_freqs.copy()
        if tile_count_remaining == 0:
            return
        first_tile_to_add = tile if self.tile_freqs[tile] < 4 else tile + 1
        for tile_to_add in range(first_tile_to_add, 9):
            self.tile_freqs[tile_to_add] += 1
            yield from self._freqs(tile_to_add, tile_count_remaining - 1)
            self.tile_freqs[tile_to_add] -= 1

    @classmethod
    def freqs(cls, max_tile_count: int) -> Iterator[list[int]]:
        return FreqsGenerator()._freqs(0, max_tile_count)


def build_table(
    data_string: str | None, version: int | None
) -> dict[tuple[int, ...], list[list[int]]]:
    if data_string is None or version != SUIT_TABLE_VERSION:
        return {}
    try:
        rows: Iterator[tuple[int, int, int, int, int, int, int, int, int]] = (
            SUIT_TABLE_ROW.iter_unpack(zlib.decompress(base64.b64decode(data_string)))
        )
        freqs_rows = zip(
            (tuple(freqs) for freqs in FreqsGenerator.freqs(SUIT_TABLE_MAX_TILE_COUNT)),
            (
                [
                    [0, 0],
                    *([value >> 9, value & 0b111_111_111] for value in row),
                ]
                for row in rows
            ),
            strict=True,
        )
        return dict(freqs_rows)
    except Exception:
        return {}


SUIT_SHANTEN_TABLE = build_table(generated_data, generated_version)

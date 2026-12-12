from collections.abc import Iterable, Sequence


TileId = int
"Represents a Mahjong tile. Every tile in the deck has a unique TileId."

TileValue = int
"""
Represents the value of a mahjong tile.

- 1-9 are manzu (characters)
- 11-19 are pinzu (dots)
- 21-29 are souzu (bamboos)
- 31-37 are jihai (winds and dragons, in the order ESWNWhGR)
- 41-48 are flowers (seasons and flowers)
"""

MAX_TILE_VALUE = 37
"The largest non-flower tile value."

TileValueFlags = int
"""
Represents an on/off bitflag for each non-flower tile value.
"""

N = 10
"""
Constant used to calculate the value of a mahjong tile.

Mahjong tiles with tile id :math:`N a, N a + 1, \\dotsc, N a + (a - 1)`
all have tile value :math:`a`.
"""


def get_tile_value(tile: TileId) -> TileValue:
    "Return the value of a mahjong tile."
    return tile // N


def get_tile_values(tiles: Sequence[TileId]) -> list[TileValue]:
    "Return a list of tile values given a list of tiles."
    return [tile // N for tile in tiles]


def get_tile_value_buckets(tiles: Sequence[TileId]) -> dict[TileValue, list[TileId]]:
    "Sort tiles into buckets based on the tile's value."
    tile_value_buckets: dict[TileValue, list[TileId]] = {}
    for tile in tiles:
        tile_value = get_tile_value(tile)
        bucket = tile_value_buckets.get(tile_value)
        if bucket is None:
            bucket = []
            tile_value_buckets[tile_value] = bucket
        bucket.append(tile)
    return tile_value_buckets


def remove_tile_value(tiles: list[TileId], tile_value: TileValue) -> TileId:
    """
    Remove the first tile in the list with the specified value.

    Returns the removed tile.
    Raises an exception if no such tile is in the list.
    """
    for tile in tiles:
        if get_tile_value(tile) == tile_value:
            tiles.remove(tile)
            return tile
    raise Exception(f"Tile value {tile_value} not found in hand!")


def is_number(tile: TileValue) -> bool:
    """
    Return True if the tile value corresponds to a number tile.

    Return True if the tile value corresponds to a character tile,
    dot tile or bamboo tile.
    Return False if the tile value corresponds to
    an honour tile or flower tile.
    """
    return tile < 30


def is_flower(tile: TileValue) -> bool:
    """
    Return True if the tile value corresponds to a flower tile.
    """
    return tile > 40


def tile_id_is_flower(tile: TileId) -> bool:
    """
    Return True if the tile is a flower tile.
    """
    return get_tile_value(tile) > 40


def tile_to_flags(tile: TileId) -> TileValueFlags:
    return 1 << (MAX_TILE_VALUE - tile // N)


def tile_value_to_flag(tile: TileValue) -> TileValueFlags:
    return 1 << (MAX_TILE_VALUE - tile)


def tiles_to_flags(tiles: Iterable[TileValue]) -> TileValueFlags:
    flags = 0
    for tile in tiles:
        flags |= 1 << (MAX_TILE_VALUE - tile)
    return flags


def flags_to_tiles(flags: int) -> list[TileValue]:
    result: list[TileValue] = []
    tile_end_offset = MAX_TILE_VALUE + 1
    while flags != 0:
        last_bit = flags & -flags
        result.append(tile_end_offset - last_bit.bit_length())
        flags ^= last_bit
    return result


def flags_contains_tile_value(flags: TileValueFlags, tile: TileValue) -> bool:
    """
    Get the bitflag in `flags` at position `tile`.
    """
    return (flags & 1 << (MAX_TILE_VALUE - tile)) != 0


def flags_contains_tile(flags: TileValueFlags, tile: TileId) -> bool:
    """
    Get the bitflag in `flags` at position `get_tile_value(tile)`.
    """
    return (flags & 1 << (MAX_TILE_VALUE - tile // N)) != 0


orphans = [1, 9, 11, 19, 21, 29, 31, 32, 33, 34, 35, 36, 37]
"A list of the values of all orphan tiles."

NINES_FLAGS = 0b000000001_0_000000001_0_000000001_0_0000000
TERMINALS_FLAGS = NINES_FLAGS | (NINES_FLAGS << 8)
WINDS_FLAGS = 0b000000000_0_000000000_0_000000000_0_1111000
DRAGONS_FLAGS = 0b000000000_0_000000000_0_000000000_0_0000111
ORPHANS_FLAGS = TERMINALS_FLAGS | WINDS_FLAGS | DRAGONS_FLAGS
ALL_TILES_FLAGS = ((NINES_FLAGS << 9) - NINES_FLAGS) | WINDS_FLAGS | DRAGONS_FLAGS
GREEN_TILES_FLAGS = 0b000000000_0_000000000_0_011101010_0_0000010

number_suits = [0, 10, 20]
"A list of the values of the number suits (characters/dots/bamboos)."

honour_suit = 30
"The value of the honours suit."

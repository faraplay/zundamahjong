from collections.abc import Sequence

from ..tile import (
    ALL_TILES_FLAGS,
    ORPHANS_FLAGS,
    TileValue,
    TileValueFlags,
    orphans,
    MAX_TILE_VALUE,
)

from .suit_shanten_table import SUIT_SHANTEN_TABLE


def honours_shanten_data(tile_freqs: list[int]) -> list[list[int]]:
    # Expects values from 1 to 7 (need to subtract 30)
    data = [
        [0, 0b0000_000],
        [0, 0b0000_000],
        [0, 0b0000_000],
        [0, 0b0000_000],
        [0, 0b0000_000],
        [0, 0b0000_000],
        [0, 0b0000_000],
        [0, 0b0000_000],
        [0, 0b0000_000],
        [0, 0b0000_000],
    ]

    # remove triplets, keeping track of how many you remove
    triplet_count = 0
    current_tile = 0
    while current_tile < 7:
        if tile_freqs[current_tile] >= 3:
            triplet_count += 1
            tile_freqs[current_tile] -= 3
        else:
            current_tile += 1

    # get masks for the tiles with frequencies 1 and 2
    tile1_count = 0
    useful_tiles1 = 0b0000_000
    tile2_count = 0
    useful_tiles2 = 0b0000_000
    current_tile = 0
    while current_tile < 7:
        freq = tile_freqs[current_tile]
        if freq == 2:
            tile2_count += 1
            useful_tiles2 |= 0b1000_000 >> current_tile
        elif freq == 1:
            tile1_count += 1
            useful_tiles1 |= 0b1000_000 >> current_tile
        current_tile += 1

    meld_count = 0
    used_tile_count = 0
    useful_tiles = 0b0000_000
    # first we use complete triplets for our melds
    while meld_count < triplet_count:
        # there are still triplets left over so we can fill a pair
        data[meld_count * 2 + 1] = [used_tile_count + 2, useful_tiles]
        if meld_count >= 4:
            return data
        # use a triplet to fill a meld
        meld_count += 1
        used_tile_count += 3
        data[meld_count * 2] = [used_tile_count, useful_tiles]

    # next we use pairs for our melds
    while meld_count < triplet_count + tile2_count:
        # there are still pairs left over so we can fill a pair
        data[meld_count * 2 + 1] = [used_tile_count + 2, useful_tiles]
        if meld_count >= 4:
            return data
        # use a pair to fill a meld
        # now we have an incomplete meld so any tile with freq 2 is useful
        useful_tiles = useful_tiles2
        meld_count += 1
        used_tile_count += 2
        data[meld_count * 2] = [used_tile_count, useful_tiles]

    # next we use singles for our melds
    # we will have an incomplete meld using a single so any tile with
    # freq 1 or 2 is useful
    useful_tiles |= useful_tiles1
    while meld_count < triplet_count + tile2_count + tile1_count:
        data[meld_count * 2 + 1] = [used_tile_count + 1, useful_tiles]
        if meld_count >= 4:
            return data
        # use a single to fill a meld
        meld_count += 1
        used_tile_count += 1
        data[meld_count * 2] = [used_tile_count, useful_tiles]

    # we have no tiles left to fill melds
    # so any tile is useful
    useful_tiles = 0b1111_111
    while True:
        data[meld_count * 2 + 1] = [used_tile_count, useful_tiles]
        if meld_count >= 4:
            return data
        # add an empty meld
        meld_count += 1
        data[meld_count * 2] = [used_tile_count, useful_tiles]


def suit_shanten_data(
    tile_freqs: list[int],
    table: dict[tuple[int, ...], list[int]] | None = SUIT_SHANTEN_TABLE,
) -> list[list[int]]:
    # Given a list of tiles of a suit
    # return the number of tiles used in creating i melds and j pairs (0<=i<=4, 0<=j<=1)
    # and determine which tiles get you 1 closer
    data = _suit_shanten_data_inner(
        tile_freqs, max_meld_count=4, first_tile=0, table=table
    )
    return [[datum >> 9, datum & 0b111_111_111] for datum in data]


def _get_pair_datum(tile_freqs: list[int]) -> int:
    # Returns number of used tiles and bitflags of useful tiles for making a pair
    useful_tiles = 0b000_000_000
    current_tile = 0
    while current_tile < 9:
        freq = tile_freqs[current_tile]
        if freq >= 2:
            return 0b10_000_000_000
        if freq == 1:
            useful_tiles |= 0b100_000_000 >> current_tile
        current_tile += 1
    if useful_tiles:
        return 0b1_000_000_000 | useful_tiles
    else:
        return 0b111_111_111


def _combine_data(
    data: list[int],
    data_to_add: list[int],
    add_used_tile_count: int,
    add_useful_tiles: int,
) -> None:
    for row_index in range(8):
        used_tile_count = (data_to_add[row_index] >> 9) + add_used_tile_count
        useful_tiles = (data_to_add[row_index] | add_useful_tiles) & 0b111_111_111
        existing_used_tile_count = data[row_index + 2] >> 9
        if used_tile_count > existing_used_tile_count:
            data[row_index + 2] = (used_tile_count << 9) | useful_tiles
        elif used_tile_count == existing_used_tile_count:
            data[row_index + 2] |= useful_tiles


def _suit_shanten_data_inner(
    tile_freqs: list[int],
    max_meld_count: int,
    first_tile: int,
    table: dict[tuple[int, ...], list[int]] | None,
) -> list[int]:
    # - max_meld_count: the max meld count you actually care about.
    #     the first 2 * (max_meld_count+1) rows are accurate, everything else might not be
    # - first_tile: this function will try melds/partial melds whose lowest tile is at least first_tile.
    #     it may use other partial melds too.

    if table is not None:
        lookup_data = table.get(tuple(tile_freqs))
        if lookup_data is not None:
            return lookup_data

    pair_datum = _get_pair_datum(tile_freqs)
    higher_pair_datum = pair_datum | 0b111_111_111

    # initial data (if you don't make any melds)
    data = [
        0,
        pair_datum,
        0b111_111_111,
        higher_pair_datum,
        0b111_111_111,
        higher_pair_datum,
        0b111_111_111,
        higher_pair_datum,
        0b111_111_111,
        higher_pair_datum,
    ]

    if max_meld_count == 0:
        # first two rows are accurate
        return data

    for current_tile in range(first_tile, 9):
        # skip if we have none of current tile
        if tile_freqs[current_tile] == 0:
            continue

        # see if we have three of current_tile
        if tile_freqs[current_tile] >= 3:
            # no point trying two of the current tile if a third exists
            # so we only try the meld of three
            tile_freqs[current_tile] -= 3
            data_to_add = _suit_shanten_data_inner(
                tile_freqs, max_meld_count - 1, current_tile, table
            )
            _combine_data(data, data_to_add, 3, 0)
            tile_freqs[current_tile] += 3

            if (data[2 * max_meld_count + 1] >> 9) == 3 * max_meld_count + 2:
                # we have a full hand, no need to check further
                return data

        # see if we have two of current tile
        elif tile_freqs[current_tile] == 2:
            tile_freqs[current_tile] -= 2
            data_to_add = _suit_shanten_data_inner(
                tile_freqs, max_meld_count - 1, current_tile, table
            )
            _combine_data(data, data_to_add, 2, 0b100_000_000 >> current_tile)
            tile_freqs[current_tile] += 2

            if (data[2 * max_meld_count + 1] >> 9) == 3 * max_meld_count + 2:
                # we have a full hand, no need to check further
                return data

        # see if we have any of the nextnext tile
        if current_tile + 2 < 9 and tile_freqs[current_tile + 2] > 0:
            tile_freqs[current_tile] -= 1
            tile_freqs[current_tile + 2] -= 1
            # see if we have any of the next tile
            if tile_freqs[current_tile + 1] > 0:
                # no point trying (tile, tile+2) when tile+1 exists
                # just try using the meld tile, tile+1, tile+2
                tile_freqs[current_tile + 1] -= 1
                data_to_add = _suit_shanten_data_inner(
                    tile_freqs, max_meld_count - 1, current_tile, table
                )
                _combine_data(data, data_to_add, 3, 0)
                tile_freqs[current_tile + 1] += 1
            else:
                # try an incomplete meld with tile, tile + 2
                data_to_add = _suit_shanten_data_inner(
                    tile_freqs, max_meld_count - 1, current_tile, table
                )
                _combine_data(data, data_to_add, 2, 0b010_000_000 >> current_tile)
            tile_freqs[current_tile] += 1
            tile_freqs[current_tile + 2] += 1

            if (data[2 * max_meld_count + 1] >> 9) == 3 * max_meld_count + 2:
                # we have a full hand, no need to check further
                return data

        # see if we have any of the next tile
        if current_tile + 1 < 9 and tile_freqs[current_tile + 1] > 0:
            tile_freqs[current_tile] -= 1
            tile_freqs[current_tile + 1] -= 1
            # try an incomplete meld with tile, tile + 1
            data_to_add = _suit_shanten_data_inner(
                tile_freqs, max_meld_count - 1, current_tile, table
            )
            _combine_data(data, data_to_add, 2, 0b1_001_000_000 >> current_tile)
            tile_freqs[current_tile] += 1
            tile_freqs[current_tile + 1] += 1

            if (data[2 * max_meld_count + 1] >> 9) == 3 * max_meld_count + 2:
                # we have a full hand, no need to check further
                return data

        # try a incomplete meld with just 1 tile
        tile_freqs[current_tile] -= 1
        data_to_add = _suit_shanten_data_inner(
            tile_freqs, max_meld_count - 1, current_tile, table
        )
        _combine_data(data, data_to_add, 1, 0b11_111_000_000 >> current_tile)
        tile_freqs[current_tile] += 1

        if (data[2 * max_meld_count + 1] >> 9) == 3 * max_meld_count + 2:
            # we have a full hand, no need to check further
            return data

    # end for; we have tried all melds with lowest tile >= first_tile
    return data


COMBINE_DATA_INDICES = [
    [
        (k1, k2)
        for k1 in range(2 * meld_count + 2)
        for k2 in range(2 * meld_count + 2)
        if k1 + k2 < 2 * meld_count + 2 and (k1 & k2 & 1) == 0
    ]
    for meld_count in range(5)
]


def combine_data(
    data1: list[tuple[int, TileValueFlags]],
    data2: list[tuple[int, TileValueFlags]],
    meld_count: int,
) -> list[tuple[int, TileValueFlags]]:
    data: list[tuple[int, TileValueFlags]] = [(0, 0)] * 10
    for k1, k2 in COMBINE_DATA_INDICES[meld_count]:
        datum1 = data1[k1]
        datum2 = data2[k2]
        used_tile_count = datum1[0] + datum2[0]
        useful_tiles_set = datum1[1] | datum2[1]
        existing_datum = data[k1 + k2]
        if used_tile_count > existing_datum[0]:
            data[k1 + k2] = (used_tile_count, useful_tiles_set)
        elif used_tile_count == existing_datum[0]:
            data[k1 + k2] = (
                used_tile_count,
                existing_datum[1] | useful_tiles_set,
            )
    return data


def combine_data_get_datum(
    data1: list[tuple[int, TileValueFlags]],
    data2: list[tuple[int, TileValueFlags]],
    meld_count: int,
) -> tuple[int, TileValueFlags]:
    data: tuple[int, TileValueFlags] = (0, 0)
    for k1 in range(2 * meld_count + 2):
        datum1 = data1[k1]
        datum2 = data2[2 * meld_count + 1 - k1]
        used_tile_count = datum1[0] + datum2[0]
        useful_tiles_set = datum1[1] | datum2[1]
        if used_tile_count > data[0]:
            data = (used_tile_count, useful_tiles_set)
        elif used_tile_count == data[0]:
            data = (
                used_tile_count,
                data[1] | useful_tiles_set,
            )
    return data


SUIT_LAST_TILES = (9, 19, 29, 37)


def tile_freqs_by_suit(
    tile_freqs: list[int],
) -> tuple[list[int], list[int], list[int], list[int]]:
    return tile_freqs[1:10], tile_freqs[11:20], tile_freqs[21:30], tile_freqs[31:38]


def standard_shanten(
    tile_freqs: list[int], meld_count: int
) -> tuple[int, TileValueFlags]:
    suit_freqs = tile_freqs_by_suit(tile_freqs)
    suit0_data = [
        (datum[0], datum[1] << (MAX_TILE_VALUE - SUIT_LAST_TILES[0]))
        for datum in suit_shanten_data(suit_freqs[0])
    ]
    suit1_data = [
        (datum[0], datum[1] << (MAX_TILE_VALUE - SUIT_LAST_TILES[1]))
        for datum in suit_shanten_data(suit_freqs[1])
    ]
    suit2_data = [
        (datum[0], datum[1] << (MAX_TILE_VALUE - SUIT_LAST_TILES[2]))
        for datum in suit_shanten_data(suit_freqs[2])
    ]
    honours_data = [
        (datum[0], datum[1] << (MAX_TILE_VALUE - SUIT_LAST_TILES[3]))
        for datum in honours_shanten_data(suit_freqs[3])
    ]

    return combine_data_get_datum(
        combine_data(suit0_data, suit1_data, meld_count),
        combine_data(suit2_data, honours_data, meld_count),
        meld_count,
    )


def seven_pairs_shanten(tile_freqs: list[int]) -> tuple[int, TileValueFlags]:
    tiles2_flags = 0
    tiles2_count = 0
    tiles1_flags = 0
    tiles1_count = 0
    for tile, freq in enumerate(tile_freqs):
        if freq >= 2:
            tiles2_flags |= 1 << (MAX_TILE_VALUE - tile)
            tiles2_count += 1
        elif freq == 1:
            tiles1_flags |= 1 << (MAX_TILE_VALUE - tile)
            tiles1_count += 1

    if tiles2_count >= 7:
        return (14, 0)

    if tiles2_count + tiles1_count >= 7:
        return (7 + tiles2_count, tiles1_flags)

    return (tiles2_count * 2 + tiles1_count, ALL_TILES_FLAGS & ~tiles2_flags)


def thirteen_orphans_shanten(tile_freqs: list[int]) -> tuple[int, TileValueFlags]:
    orphans_flags = 0
    orphan_count = 0
    pair_orphan_count = 0
    for orphan in orphans:
        freq = tile_freqs[orphan]
        if freq >= 1:
            orphans_flags |= 1 << (MAX_TILE_VALUE - orphan)
            orphan_count += 1
        if freq >= 2:
            pair_orphan_count += 1
    if pair_orphan_count > 0:
        return (orphan_count + 1, ORPHANS_FLAGS & ~orphans_flags)
    else:
        return (orphan_count, ORPHANS_FLAGS)


def get_tile_freqs(tiles: Sequence[TileValue]) -> list[int]:
    tile_freqs = [0] * (MAX_TILE_VALUE + 1)
    for tile in tiles:
        if tile <= MAX_TILE_VALUE:
            tile_freqs[tile] += 1
    return tile_freqs


def _combine_datum(
    datum1: tuple[int, TileValueFlags],
    datum2: tuple[int, TileValueFlags],
) -> tuple[int, TileValueFlags]:
    if datum1[0] > datum2[0]:
        return datum1
    elif datum1[0] < datum2[0]:
        return datum2
    else:
        return (datum1[0], datum1[1] | datum2[1])


def check_special_shanten(
    standard_shanten_datum: tuple[int, TileValueFlags],
    tile_freqs: list[int],
) -> tuple[int, TileValueFlags]:
    return _combine_datum(
        standard_shanten_datum,
        _combine_datum(
            seven_pairs_shanten(tile_freqs), thirteen_orphans_shanten(tile_freqs)
        ),
    )


def datum_to_shanten(
    datum: tuple[int, TileValueFlags],
    meld_count: int,
    is_3player: bool,
) -> tuple[int, TileValueFlags]:
    if is_3player:
        datum = (datum[0], datum[1] & ~(0b011_111_110 << (MAX_TILE_VALUE - 9)))
    return (
        meld_count * 3 + 1 - datum[0],
        datum[1],
    )


def calculate_shanten(
    tiles: Sequence[TileValue], is_3player: bool = False
) -> tuple[int, TileValueFlags]:
    assert len(tiles) % 3 != 0
    meld_count = len(tiles) // 3
    tile_freqs = get_tile_freqs(tiles)

    datum = standard_shanten(tile_freqs, meld_count)
    if len(tiles) >= 13:
        datum = check_special_shanten(datum, tile_freqs)
    return datum_to_shanten(datum, meld_count, is_3player)

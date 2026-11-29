from collections.abc import Sequence
from typing import final

from ..mahjong.call import get_call_tiles, CallType
from ..mahjong.info import AllGameInfo
from ..mahjong.shanten.calculate_shanten import calculate_shanten
from ..mahjong.tile import (
    ORPHANS_FLAGS,
    TileId,
    TileValue,
    TileValueFlags,
    all_tiles,
    flags_contains_tile,
    get_tile_value,
    get_tile_values,
    tile_id_is_flower,
)


@final
class CalculatedGameInfo:
    def __init__(self, info: AllGameInfo) -> None:
        self.info = info
        self.unseen_frequencies = unseen_frequencies(info)
        self.is_closed_hand = is_closed(info)
        self.has_flowers = has_flowers(info)
        self.called_orphan = called_orphan(info)
        self.yakuhai_values = yakuhai_values(info)
        self.cached_shantens: dict[
            tuple[TileValue, ...], tuple[int, TileValueFlags]
        ] = {}

    def get_shanten(self, tiles: Sequence[TileId]) -> tuple[int, TileValueFlags]:
        tile_values = tuple(sorted(get_tile_values(tiles)))
        result = self.cached_shantens.get(tile_values)
        if result is not None:
            return result
        result = calculate_shanten(tile_values, self.info.player_count == 3)
        self.cached_shantens[tile_values] = result
        return result


def unseen_frequencies(info: AllGameInfo) -> dict[TileValue, int]:
    freqs = {tile_value: 4 for tile_value in all_tiles}

    for tile in info.round_info.dora:
        if not tile_id_is_flower(tile):
            freqs[get_tile_value(tile)] -= 1
    for tile in info.player_info.hand:
        if not tile_id_is_flower(tile):
            freqs[get_tile_value(tile)] -= 1
    for player_calls in info.round_info.calls:
        for call in player_calls:
            for tile in get_call_tiles(call):
                freqs[get_tile_value(tile)] -= 1
    for discard in info.round_info.discards:
        if (
            not discard.is_called
            and not discard.is_added_kan
            and not discard.is_closed_kan
        ):
            freqs[get_tile_value(discard.tile)] -= 1

    return freqs


def is_closed(info: AllGameInfo) -> bool:
    return all(
        call.call_type == CallType.CLOSED_KAN
        for call in info.round_info.calls[info.player_index]
    )


def has_flowers(info: AllGameInfo) -> bool:
    return any(tile_id_is_flower(tile) for tile in info.player_info.hand)


def called_orphan(info: AllGameInfo) -> bool:
    return any(
        flags_contains_tile(ORPHANS_FLAGS, tile)
        for call in info.round_info.calls[info.player_index]
        for tile in get_call_tiles(call)
    )


def yakuhai_values(info: AllGameInfo) -> frozenset[TileValue]:
    seat = (info.player_index - info.game_info.sub_round) % info.player_count
    values = {31 + seat, 31 + info.game_info.wind_round, 35, 36, 37}
    if info.player_count == 3:
        values.add(34)
    return frozenset(values)

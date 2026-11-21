from ..mahjong.call import get_call_tiles, CallType
from ..mahjong.info import AllGameInfo
from ..mahjong.tile import (
    TileValue,
    all_tiles,
    get_tile_value,
    tile_id_is_flower,
)


from typing import final


@final
class CalculatedGameInfo:
    def __init__(self, info: AllGameInfo) -> None:
        self.info = info
        self.unseen_frequencies = unseen_frequencies(info)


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

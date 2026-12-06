from ...mahjong.action import Action, ActionType
from ...mahjong.tile import (
    TileValue,
    flags_contains_tile_value,
    get_tile_value,
    is_flower,
    is_number,
)

from ..calculated_game_info import CalculatedGameInfo


def defend(action: Action, calculated_info: CalculatedGameInfo) -> int:
    if (
        action.action_type == ActionType.DISCARD
        or action.action_type == ActionType.RIICHI
        or action.action_type == ActionType.ADD_KAN
    ):
        tile = action.tile
    elif action.action_type == ActionType.CLOSED_KAN:
        tile = action.tiles[0]
    else:
        return 0
    return sum(
        calculated_info.progress_estimates[player]
        * defence_score_against_player(get_tile_value(tile), player, calculated_info)
        for player in range(calculated_info.info.player_count)
    )


def defence_score_against_player(
    tile: TileValue, player: int, calculated_info: CalculatedGameInfo
) -> int:
    if player == calculated_info.info.player_index:
        return 0
    if is_flower(tile):
        return 20
    furiten_tiles = calculated_info.player_furiten_tiles[player]
    if flags_contains_tile_value(furiten_tiles, tile):
        return 20
    if is_number(tile):
        rank = tile % 10
        if rank <= 3:
            if flags_contains_tile_value(furiten_tiles, tile + 3):
                return 12
            else:
                return 4 if rank == 1 else 0
        if rank >= 7:
            if flags_contains_tile_value(furiten_tiles, tile - 3):
                return 12
            else:
                return 4 if rank == 9 else 0
        return 6 * (
            int(flags_contains_tile_value(furiten_tiles, tile - 3))
            + int(flags_contains_tile_value(furiten_tiles, tile + 3))
        )
    return 5 * calculated_info.seen_frequencies[tile]

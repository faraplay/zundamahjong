from collections.abc import Sequence

from ...mahjong.action import Action, ActionType
from ...mahjong.shanten.calculate_shanten import calculate_shanten
from ...mahjong.tile import (
    TileId,
    get_tile_value,
    tile_id_is_flower,
)

from ..calculated_game_info import CalculatedGameInfo


def prefer_low_shanten_high_ukeire(
    action: Action, calculated_info: CalculatedGameInfo
) -> int:
    if any(tile_id_is_flower(tile) for tile in calculated_info.info.player_info.hand):
        return 0
    if (
        action.action_type == ActionType.DISCARD
        or action.action_type == ActionType.RIICHI
        or action.action_type == ActionType.ADD_KAN
    ):
        return remove_tile_get_shanten_score(
            action.tile,
            calculated_info.info.player_info.hand,
            calculated_info,
        )
    if action.action_type == ActionType.CLOSED_KAN:
        new_hand = [
            t for t in calculated_info.info.player_info.hand if t not in action.tiles
        ]
        return get_shanten_score(new_hand, calculated_info)
    if action.action_type == ActionType.PASS or action.action_type == ActionType.DRAW:
        return get_shanten_score(calculated_info.info.player_info.hand, calculated_info)
    if action.action_type == ActionType.CHII or action.action_type == ActionType.PON:
        new_hand = [
            t
            for t in calculated_info.info.player_info.hand
            if t not in action.other_tiles
        ]
        return get_best_shanten_score(new_hand, calculated_info)
    if action.action_type == ActionType.OPEN_KAN:
        new_hand = [
            t
            for t in calculated_info.info.player_info.hand
            if t not in action.other_tiles
        ]
        return get_shanten_score(new_hand, calculated_info)

    return 0


def get_shanten_score(
    hand: Sequence[TileId], calculated_info: CalculatedGameInfo
) -> int:
    (shanten, useful_tiles) = calculate_shanten(
        [get_tile_value(tile) for tile in hand],
        is_3player=(calculated_info.info.player_count == 3),
    )
    useful_tiles_count = sum(
        calculated_info.unseen_frequencies[tile_value] for tile_value in useful_tiles
    )
    return -100 * shanten + useful_tiles_count


def remove_tile_get_shanten_score(
    tile: TileId, hand: Sequence[TileId], calculated_info: CalculatedGameInfo
) -> int:
    new_hand = [t for t in hand if t != tile]
    return get_shanten_score(new_hand, calculated_info)


def get_best_shanten_score(
    hand: Sequence[TileId], calculated_info: CalculatedGameInfo
) -> int:
    return max(
        remove_tile_get_shanten_score(tile, hand, calculated_info) for tile in hand
    )

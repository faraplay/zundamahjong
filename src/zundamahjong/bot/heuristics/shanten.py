from collections.abc import Sequence

from ...mahjong.action import Action, ActionType
from ...mahjong.tile import TileId, flags_to_tiles

from ..calculated_game_info import CalculatedGameInfo


def prefer_low_shanten_high_ukeire(
    action: Action, calculated_info: CalculatedGameInfo
) -> int:
    if calculated_info.has_flowers:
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
    (shanten, useful_tiles) = calculated_info.get_shanten(hand)
    useful_tiles_count = sum(
        4 - calculated_info.seen_frequencies[tile_value]
        for tile_value in flags_to_tiles(useful_tiles)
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

from collections.abc import Sequence
from typing import Literal

from ...mahjong.action import Action, ActionType
from ...mahjong.call import (
    AddKanCall,
    Call,
    CallType,
    ClosedKanCall,
    OpenCall,
    OpenKanCall,
)
from ...mahjong.scoring import Scorer
from ...mahjong.tile import N, TileId, TileValue, flags_to_tiles
from ...mahjong.win import Win

from ..calculated_game_info import CalculatedGameInfo


def prefer_large_score(action: Action, calculated_info: CalculatedGameInfo) -> int:
    if calculated_info.has_flowers:
        return 0
    hand = calculated_info.info.player_info.hand
    calls = list(
        calculated_info.info.round_info.calls[calculated_info.info.player_index]
    )
    if (
        action.action_type == ActionType.DISCARD
        or action.action_type == ActionType.RIICHI
        or action.action_type == ActionType.ADD_KAN
    ):
        if action.action_type == ActionType.ADD_KAN:
            pon_call = action.pon_call
            call_index = calls.index(pon_call)
            calls[call_index] = AddKanCall(
                called_player_index=pon_call.called_player_index,
                called_tile=pon_call.called_tile,
                added_tile=action.tile,
                other_tiles=pon_call.other_tiles,
            )
        return remove_tile_get_score(
            action.tile,
            hand,
            calls,
            action.action_type == ActionType.RIICHI,
            calculated_info,
        )
    if action.action_type == ActionType.CLOSED_KAN:
        new_hand = [t for t in hand if t not in action.tiles]
        calls.append(ClosedKanCall(tiles=action.tiles))
        return get_total_score(new_hand, calls, False, calculated_info)
    if action.action_type == ActionType.PASS or action.action_type == ActionType.DRAW:
        return get_total_score(hand, calls, False, calculated_info)
    if action.action_type == ActionType.CHII or action.action_type == ActionType.PON:
        new_hand = [t for t in hand if t not in action.other_tiles]
        call_type: Literal[CallType.CHI, CallType.PON] = (
            CallType.CHI if action.action_type == ActionType.CHII else CallType.PON
        )
        calls.append(
            OpenCall(
                call_type=call_type,
                called_player_index=calculated_info.info.round_info.current_player,
                called_tile=calculated_info.info.round_info.discards[-1].tile,
                other_tiles=action.other_tiles,
            )
        )
        return get_best_score(new_hand, calls, calculated_info)
    if action.action_type == ActionType.OPEN_KAN:
        new_hand = [t for t in hand if t not in action.other_tiles]
        calls.append(
            OpenKanCall(
                called_player_index=calculated_info.info.round_info.current_player,
                called_tile=calculated_info.info.round_info.discards[-1].tile,
                other_tiles=action.other_tiles,
            )
        )
        return get_total_score(new_hand, calls, False, calculated_info)

    return 0


def get_score(
    hand: Sequence[TileId],
    winning_tile_value: TileValue,
    calls: list[Call],
    is_riichi_call: bool,
    calculated_info: CalculatedGameInfo,
) -> float:
    winning_tile = winning_tile_value * N
    player_index = calculated_info.info.player_index
    player_count = calculated_info.info.player_count
    is_riichi = (
        is_riichi_call
        or calculated_info.info.round_info.riichi_discard_indexes[player_index]
        is not None
    )
    win = Win(
        win_player=player_index,
        lose_player=(player_index + 1) % player_count,
        hand=[*hand, winning_tile],
        calls=calls,
        flowers=list(calculated_info.info.round_info.flowers[player_index]),
        player_count=player_count,
        wind_round=calculated_info.info.game_info.wind_round,
        sub_round=calculated_info.info.game_info.sub_round,
        draw_count=calculated_info.info.game_info.draw_count,
        dora=calculated_info.info.round_info.dora,
        is_riichi=is_riichi,
    )
    score = Scorer.score(win, calculated_info.options)
    if score is None:
        return 0.0
    return score.player_scores[player_index]


def get_total_score(
    hand: list[TileId],
    calls: list[Call],
    is_riichi_call: bool,
    calculated_info: CalculatedGameInfo,
) -> int:
    (shanten, useful_tiles) = calculated_info.get_shanten(hand)
    if shanten != 0:
        return 0
    return int(
        sum(
            (4 - calculated_info.seen_frequencies[tile_value])
            * get_score(hand, tile_value, calls, is_riichi_call, calculated_info)
            for tile_value in flags_to_tiles(useful_tiles)
            if calculated_info.seen_frequencies[tile_value] != 4
        )
        / 400
    )


def remove_tile_get_score(
    tile: TileId,
    hand: list[TileId],
    calls: list[Call],
    is_riichi_call: bool,
    calculated_info: CalculatedGameInfo,
) -> int:
    new_hand = [t for t in hand if t != tile]
    return get_total_score(new_hand, calls, is_riichi_call, calculated_info)


def get_best_score(
    hand: list[TileId], calls: list[Call], calculated_info: CalculatedGameInfo
) -> int:
    return max(
        remove_tile_get_score(tile, hand, calls, False, calculated_info)
        for tile in hand
    )

from ...mahjong.action import Action, ActionType
from ...mahjong.tile import get_tile_value
from ..calculated_game_info import CalculatedGameInfo


def call_yakuhai(action: Action, calculated_info: CalculatedGameInfo) -> int:
    return (
        300
        if (
            action.action_type == ActionType.PON
            or action.action_type == ActionType.OPEN_KAN
        )
        and get_tile_value(action.other_tiles[0]) in calculated_info.yakuhai_values
        else 0
    )

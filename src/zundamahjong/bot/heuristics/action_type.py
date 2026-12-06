from ...mahjong.action import Action, ActionType
from ..calculated_game_info import CalculatedGameInfo


def win_if_possible(action: Action, calculated_info: CalculatedGameInfo) -> int:
    return (
        100000
        if action.action_type == ActionType.RON
        or action.action_type == ActionType.TSUMO
        else 0
    )


def flower_if_possible(action: Action, calculated_info: CalculatedGameInfo) -> int:
    return 100000 if action.action_type == ActionType.FLOWER else 0


def discourage_riichi(action: Action, calculated_info: CalculatedGameInfo) -> int:
    return -1 if action.action_type == ActionType.RIICHI else 0


def prefer_closed_hand(action: Action, calculated_info: CalculatedGameInfo) -> int:
    return (
        -200
        if calculated_info.is_closed_hand
        and (
            action.action_type == ActionType.CHII
            or action.action_type == ActionType.PON
            or action.action_type == ActionType.OPEN_KAN
        )
        else 0
    )

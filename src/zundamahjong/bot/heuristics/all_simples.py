from ...mahjong.action import Action, ActionType
from ...mahjong.tile import (
    get_tile_value,
    orphans,
)
from ..calculated_game_info import CalculatedGameInfo


def prefer_discarding_orphans(
    action: Action, calculated_info: CalculatedGameInfo
) -> int:
    return (
        30
        if not calculated_info.called_orphan
        and (
            action.action_type == ActionType.DISCARD
            or action.action_type == ActionType.RIICHI
        )
        and get_tile_value(action.tile) in orphans
        else 0
    )

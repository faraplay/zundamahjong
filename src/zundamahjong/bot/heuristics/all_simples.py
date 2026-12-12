from ...mahjong.action import Action, ActionType
from ...mahjong.tile import (
    ORPHANS_FLAGS,
    flags_contains_tile,
    tile_id_is_flower,
)
from ..calculated_game_info import CalculatedGameInfo


def discourage_discarding_simples(
    action: Action, calculated_info: CalculatedGameInfo
) -> int:
    return (
        -30
        if not calculated_info.called_orphan
        and (
            action.action_type == ActionType.DISCARD
            or action.action_type == ActionType.RIICHI
        )
        and not tile_id_is_flower(action.tile)
        and not flags_contains_tile(ORPHANS_FLAGS, action.tile)
        else 0
    )

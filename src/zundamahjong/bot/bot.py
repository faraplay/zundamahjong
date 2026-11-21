from ..mahjong.action import Action
from ..mahjong.info import AllGameInfo
from .calculated_game_info import CalculatedGameInfo
from .heuristics.action_type import (
    win_if_possible,
    flower_if_possible,
    prefer_riichi,
    prefer_closed_hand,
)
from .heuristics.all_simples import prefer_discarding_orphans
from .heuristics.shanten import prefer_low_shanten_high_ukeire
from .heuristics.yakuhai import call_yakuhai


HEURISTICS = [
    win_if_possible,
    flower_if_possible,
    prefer_low_shanten_high_ukeire,
    prefer_closed_hand,
    prefer_riichi,
    call_yakuhai,
    prefer_discarding_orphans,
]


def calculate_bot_action(info: AllGameInfo) -> Action:
    """
    Given info on the bot's view of the game state,
    returns the action the bot chooses.

    :param info: An object with the info of the game state from the bot's point of view.
    """

    if len(info.player_info.actions) == 1:
        return info.player_info.actions[0]

    calculated_info = CalculatedGameInfo(info)
    action_scores = {action: 0 for action in info.player_info.actions}

    for action in action_scores:
        for heuristic in HEURISTICS:
            action_scores[action] += heuristic(action, calculated_info)

    best_action, _ = max(action_scores.items(), key=lambda a: a[1])
    return best_action

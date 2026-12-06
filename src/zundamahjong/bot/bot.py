from ..mahjong.action import Action
from ..mahjong.game_options import GameOptions
from ..mahjong.info import AllGameInfo
from .calculated_game_info import CalculatedGameInfo
from .heuristics.action_type import (
    win_if_possible,
    flower_if_possible,
    discourage_riichi,
    prefer_closed_hand,
)
from .heuristics.all_simples import discourage_discarding_simples
from .heuristics.defend import defend
from .heuristics.large_score import prefer_large_score
from .heuristics.shanten import prefer_low_shanten_high_ukeire
from .heuristics.yakuhai import call_yakuhai


HEURISTICS = [
    win_if_possible,
    flower_if_possible,
    prefer_low_shanten_high_ukeire,
    prefer_closed_hand,
    discourage_riichi,
    call_yakuhai,
    discourage_discarding_simples,
    defend,
    prefer_large_score,
]


def calculate_bot_action(options: GameOptions, info: AllGameInfo) -> Action:
    """
    Given info on the bot's view of the game state,
    returns the action the bot chooses.

    :param info: An object with the info of the game state from the bot's point of view.
    """

    if len(info.player_info.actions) == 1:
        return info.player_info.actions[0]

    calculated_info = CalculatedGameInfo(options, info)

    return max(
        info.player_info.actions,
        key=lambda action: sum(
            heuristic(action, calculated_info) for heuristic in HEURISTICS
        ),
    )

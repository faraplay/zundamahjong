from tests.decks import test_deck1
from zundamahjong.mahjong.action import (
    ActionType,
    AddKanAction,
    HandTileAction,
    OpenCallAction,
    SimpleAction,
)
from zundamahjong.bot.calculated_game_info import seen_frequencies
from zundamahjong.mahjong.call import CallType, OpenCall
from zundamahjong.mahjong.game import Game


class TestBot:
    def test_unseen_freqs(self) -> None:
        game = Game(first_deck_tiles=test_deck1)
        round = game.round
        round.do_action(0, HandTileAction(action_type=ActionType.DISCARD, tile=170))
        info = game.info(0)
        freqs = seen_frequencies(info)
        assert freqs == (
            [0, 2, 1, 1, 1, 1, 1, 1, 1, 1]
            + [0, 0, 0, 0, 0, 0, 0, 1, 0, 0]
            + [0, 3, 0, 0, 0, 0, 0, 0, 0, 0]
            + [0, 0, 0, 1, 0, 0, 0, 0]
        )

    def test_unseen_freqs_call(self) -> None:
        game = Game(first_deck_tiles=test_deck1)
        round = game.round
        round.do_action(0, HandTileAction(action_type=ActionType.DISCARD, tile=50))
        round.do_action(
            1,
            OpenCallAction(action_type=ActionType.CHII, other_tiles=(61, 71)),
        )
        info = game.info(0)
        freqs = seen_frequencies(info)
        assert freqs == (
            [0, 2, 1, 1, 1, 1, 2, 2, 1, 1]
            + [0, 0, 0, 0, 0, 0, 0, 1, 0, 0]
            + [0, 3, 0, 0, 0, 0, 0, 0, 0, 0]
            + [0, 0, 0, 1, 0, 0, 0, 0]
        )

    def test_unseen_freqs_add_kan(self) -> None:
        game = Game(first_deck_tiles=test_deck1)
        round = game.round
        round.do_action(0, HandTileAction(action_type=ActionType.DISCARD, tile=90))
        round.do_action(
            1, OpenCallAction(action_type=ActionType.PON, other_tiles=(91, 92))
        )
        round.do_action(1, HandTileAction(action_type=ActionType.DISCARD, tile=213))
        round.do_action(
            0, OpenCallAction(action_type=ActionType.PON, other_tiles=(210, 211))
        )
        round.do_action(0, HandTileAction(action_type=ActionType.DISCARD, tile=10))
        round.do_action(1, SimpleAction(action_type=ActionType.DRAW))
        round.do_action(
            1,
            AddKanAction(
                tile=93,
                pon_call=OpenCall(
                    call_type=CallType.PON,
                    called_player_index=0,
                    called_tile=90,
                    other_tiles=(91, 92),
                ),
            ),
        )
        info = game.info(0)
        freqs = seen_frequencies(info)
        assert freqs == (
            [0, 2, 1, 1, 1, 1, 1, 1, 1, 4]
            + [0, 0, 0, 0, 0, 0, 0, 1, 0, 0]
            + [0, 4, 0, 0, 0, 0, 0, 0, 0, 0]
            + [0, 0, 1, 1, 0, 0, 0, 0]
        )

# pyright: reportPrivateUsage=false

from tests.decks import test_deck_furiten
from zundamahjong.mahjong.action import (
    ActionType,
    AddKanAction,
    ClosedKanAction,
    HandTileAction,
    OpenCallAction,
    SimpleAction,
)
from zundamahjong.mahjong.call import (
    CallType,
    OpenCall,
)
from zundamahjong.mahjong.game_options import GameOptions
from zundamahjong.mahjong.round import Round
from zundamahjong.mahjong.tile import tiles_to_flags


class TestTemporaryFuriten:
    def test_furiten_deck_hands(self) -> None:
        round = Round(tiles=test_deck_furiten)
        assert round.get_hand(0) == [
            40,
            41,
            42,
            50,
            60,
            70,
            71,
            72,
            73,
            110,
            111,
            112,
            190,
            191,
        ]
        assert round.get_hand(1) == [
            43,
            80,
            90,
            212,
            213,
            220,
            221,
            232,
            233,
            240,
            241,
            252,
            310,
        ]
        assert round.get_hand(2) == [
            51,
            61,
            130,
            131,
            132,
            140,
            141,
            142,
            150,
            151,
            152,
            192,
            193,
        ]
        assert round.get_hand(3) == [
            210,
            211,
            222,
            223,
            230,
            231,
            242,
            243,
            250,
            251,
            253,
            311,
            312,
        ]

    def test_temp_no_furiten_on_discard(self) -> None:
        round = Round(tiles=test_deck_furiten)
        round.do_action(0, HandTileAction(action_type=ActionType.DISCARD, tile=70))
        assert round._hands[2].waits == tiles_to_flags([4, 7])
        assert not round._hands[2].is_temporary_furiten

    def test_temp_furiten_after_discard(self) -> None:
        round = Round(tiles=test_deck_furiten)
        round.do_action(0, HandTileAction(action_type=ActionType.DISCARD, tile=70))
        round.do_action(1, SimpleAction(action_type=ActionType.DRAW))
        assert round._hands[2].waits == tiles_to_flags([4, 7])
        assert round._hands[2].is_temporary_furiten

    def test_temp_furiten_after_second_discard(self) -> None:
        round = Round(tiles=test_deck_furiten)
        round.do_action(0, HandTileAction(action_type=ActionType.DISCARD, tile=70))
        round.do_action(1, SimpleAction(action_type=ActionType.DRAW))
        round.do_action(1, HandTileAction(action_type=ActionType.DISCARD, tile=43))
        assert round._hands[2].waits == tiles_to_flags([4, 7])
        assert round._hands[2].is_temporary_furiten

    def test_temp_no_furiten_after_own_nonwait_discard(self) -> None:
        round = Round(tiles=test_deck_furiten)
        round.do_action(0, HandTileAction(action_type=ActionType.DISCARD, tile=70))
        round.do_action(1, SimpleAction(action_type=ActionType.DRAW))
        round.do_action(1, HandTileAction(action_type=ActionType.DISCARD, tile=43))
        round.do_action(2, SimpleAction(action_type=ActionType.DRAW))
        round.do_action(2, HandTileAction(action_type=ActionType.DISCARD, tile=30))
        assert round._hands[2].waits == tiles_to_flags([4, 7])
        assert not round._hands[2].is_temporary_furiten

    def test_temp_furiten_on_own_wait_discard(self) -> None:
        round = Round(tiles=test_deck_furiten)
        round.do_action(0, HandTileAction(action_type=ActionType.DISCARD, tile=70))
        round.do_action(1, SimpleAction(action_type=ActionType.DRAW))
        round.do_action(1, HandTileAction(action_type=ActionType.DISCARD, tile=43))
        round.do_action(
            2, OpenCallAction(action_type=ActionType.CHII, other_tiles=(51, 61))
        )
        round.do_action(2, HandTileAction(action_type=ActionType.DISCARD, tile=192))
        assert round._hands[2].waits == tiles_to_flags([19])
        assert round._hands[2].is_temporary_furiten

    def test_temp_furiten_after_call(self) -> None:
        round = Round(tiles=test_deck_furiten)
        round.do_action(0, HandTileAction(action_type=ActionType.DISCARD, tile=70))
        round.do_action(
            1, OpenCallAction(action_type=ActionType.CHII, other_tiles=(80, 90))
        )
        assert round._hands[2].waits == tiles_to_flags([4, 7])
        assert round._hands[2].is_temporary_furiten
        round.do_action(1, HandTileAction(action_type=ActionType.DISCARD, tile=43))
        assert round._hands[2].waits == tiles_to_flags([4, 7])
        assert round._hands[2].is_temporary_furiten

    def test_temp_no_furiten_after_closed_kan(self) -> None:
        round = Round(tiles=test_deck_furiten)
        round.do_action(0, ClosedKanAction(tiles=(70, 71, 72, 73)))
        assert round._hands[2].waits == tiles_to_flags([4, 7])
        assert not round._hands[2].is_temporary_furiten
        round.do_action(0, SimpleAction(action_type=ActionType.CONTINUE))
        assert round._hands[2].waits == tiles_to_flags([4, 7])
        assert not round._hands[2].is_temporary_furiten

    def test_temp_furiten_after_added_kan(self) -> None:
        round = Round(tiles=test_deck_furiten)
        round.do_action(0, HandTileAction(action_type=ActionType.DISCARD, tile=70))
        round.do_action(1, SimpleAction(action_type=ActionType.DRAW))
        round.do_action(1, HandTileAction(action_type=ActionType.DISCARD, tile=43))
        round.do_action(
            0, OpenCallAction(action_type=ActionType.PON, other_tiles=(40, 41))
        )
        round.do_action(0, HandTileAction(action_type=ActionType.DISCARD, tile=50))
        round.do_action(1, SimpleAction(action_type=ActionType.DRAW))
        round.do_action(1, HandTileAction(action_type=ActionType.DISCARD, tile=30))
        round.do_action(2, SimpleAction(action_type=ActionType.DRAW))
        round.do_action(2, HandTileAction(action_type=ActionType.DISCARD, tile=261))
        round.do_action(3, SimpleAction(action_type=ActionType.DRAW))
        round.do_action(3, HandTileAction(action_type=ActionType.DISCARD, tile=262))
        round.do_action(0, SimpleAction(action_type=ActionType.DRAW))
        round.do_action(
            0,
            AddKanAction(
                tile=42,
                pon_call=OpenCall(
                    call_type=CallType.PON,
                    called_player_index=1,
                    called_tile=43,
                    other_tiles=(40, 41),
                ),
            ),
        )
        assert round._hands[2].waits == tiles_to_flags([4, 7])
        assert not round._hands[2].is_temporary_furiten
        round.do_action(0, SimpleAction(action_type=ActionType.CONTINUE))
        assert round._hands[2].waits == tiles_to_flags([4, 7])
        assert round._hands[2].is_temporary_furiten


class TestRiichiFuriten:
    def start_round_and_riichi(self) -> Round:
        round = Round(tiles=test_deck_furiten, options=GameOptions(allow_riichi=True))
        round.do_action(0, HandTileAction(action_type=ActionType.DISCARD, tile=191))
        round.do_action(1, SimpleAction(action_type=ActionType.DRAW))
        round.do_action(1, HandTileAction(action_type=ActionType.DISCARD, tile=260))
        round.do_action(2, SimpleAction(action_type=ActionType.DRAW))
        round.do_action(2, HandTileAction(action_type=ActionType.RIICHI, tile=30))
        round.do_action(3, SimpleAction(action_type=ActionType.DRAW))
        round.do_action(3, HandTileAction(action_type=ActionType.DISCARD, tile=261))
        round.do_action(0, SimpleAction(action_type=ActionType.DRAW))
        return round

    def test_riichi_no_furiten_on_discard(self) -> None:
        round = self.start_round_and_riichi()
        round.do_action(0, HandTileAction(action_type=ActionType.DISCARD, tile=70))
        assert round._hands[2].waits == tiles_to_flags([4, 7])
        assert not round._hands[2].is_riichi_furiten

    def test_riichi_furiten_after_discard(self) -> None:
        round = self.start_round_and_riichi()
        round.do_action(0, HandTileAction(action_type=ActionType.DISCARD, tile=70))
        round.do_action(1, SimpleAction(action_type=ActionType.DRAW))
        assert round._hands[2].is_riichi_furiten

    def test_riichi_furiten_after_second_discard(self) -> None:
        round = self.start_round_and_riichi()
        round.do_action(0, HandTileAction(action_type=ActionType.DISCARD, tile=70))
        round.do_action(1, SimpleAction(action_type=ActionType.DRAW))
        round.do_action(1, HandTileAction(action_type=ActionType.DISCARD, tile=43))
        assert round._hands[2].is_riichi_furiten

    def test_riichi_furiten_after_own_nonwait_discard(self) -> None:
        round = self.start_round_and_riichi()
        round.do_action(0, HandTileAction(action_type=ActionType.DISCARD, tile=70))
        round.do_action(1, SimpleAction(action_type=ActionType.DRAW))
        round.do_action(1, HandTileAction(action_type=ActionType.DISCARD, tile=43))
        round.do_action(2, SimpleAction(action_type=ActionType.DRAW))
        round.do_action(2, HandTileAction(action_type=ActionType.DISCARD, tile=270))
        assert round._hands[2].is_riichi_furiten

    def test_riichi_furiten_on_own_wait_discard(self) -> None:
        round = Round(tiles=test_deck_furiten, options=GameOptions(allow_riichi=True))
        round.do_action(0, HandTileAction(action_type=ActionType.RIICHI, tile=190))
        assert round._hands[0].waits == tiles_to_flags([19])
        assert round._hands[0].is_riichi_furiten

    def test_riichi_furiten_after_call(self) -> None:
        round = self.start_round_and_riichi()
        round.do_action(0, HandTileAction(action_type=ActionType.DISCARD, tile=70))
        round.do_action(
            1, OpenCallAction(action_type=ActionType.CHII, other_tiles=(80, 90))
        )
        assert round._hands[2].is_riichi_furiten
        round.do_action(1, HandTileAction(action_type=ActionType.DISCARD, tile=43))
        assert round._hands[2].is_riichi_furiten

    def test_riichi_no_furiten_after_closed_kan(self) -> None:
        round = self.start_round_and_riichi()
        round.do_action(0, ClosedKanAction(tiles=(70, 71, 72, 73)))
        assert not round._hands[2].is_riichi_furiten
        round.do_action(0, SimpleAction(action_type=ActionType.CONTINUE))
        assert not round._hands[2].is_riichi_furiten

    def test_riichi_furiten_after_added_kan(self) -> None:
        round = Round(tiles=test_deck_furiten, options=GameOptions(allow_riichi=True))
        round.do_action(0, HandTileAction(action_type=ActionType.DISCARD, tile=70))
        round.do_action(1, SimpleAction(action_type=ActionType.DRAW))
        round.do_action(1, HandTileAction(action_type=ActionType.DISCARD, tile=43))
        round.do_action(
            0, OpenCallAction(action_type=ActionType.PON, other_tiles=(40, 41))
        )
        round.do_action(0, HandTileAction(action_type=ActionType.DISCARD, tile=50))
        round.do_action(1, SimpleAction(action_type=ActionType.DRAW))
        round.do_action(1, HandTileAction(action_type=ActionType.DISCARD, tile=30))
        round.do_action(2, SimpleAction(action_type=ActionType.DRAW))
        round.do_action(2, HandTileAction(action_type=ActionType.RIICHI, tile=261))
        round.do_action(3, SimpleAction(action_type=ActionType.DRAW))
        round.do_action(3, HandTileAction(action_type=ActionType.DISCARD, tile=262))
        round.do_action(0, SimpleAction(action_type=ActionType.DRAW))
        round.do_action(
            0,
            AddKanAction(
                tile=42,
                pon_call=OpenCall(
                    call_type=CallType.PON,
                    called_player_index=1,
                    called_tile=43,
                    other_tiles=(40, 41),
                ),
            ),
        )
        assert round._hands[2].waits == tiles_to_flags([4, 7])
        assert not round._hands[2].is_riichi_furiten
        round.do_action(0, SimpleAction(action_type=ActionType.CONTINUE))
        assert round._hands[2].waits == tiles_to_flags([4, 7])
        assert round._hands[2].is_riichi_furiten


class TestOwnDiscardFuriten:
    def test_own_discard_no_furiten_on_discard(self) -> None:
        round = Round(tiles=test_deck_furiten)
        round.do_action(0, HandTileAction(action_type=ActionType.DISCARD, tile=70))
        round.do_action(1, SimpleAction(action_type=ActionType.DRAW))
        round.do_action(1, HandTileAction(action_type=ActionType.DISCARD, tile=43))
        round.do_action(2, SimpleAction(action_type=ActionType.DRAW))
        round.do_action(2, HandTileAction(action_type=ActionType.DISCARD, tile=30))
        assert round._hands[2].waits == tiles_to_flags([4, 7])
        assert not round._hands[2].is_own_discard_furiten

    def test_own_discard_furiten_on_discard(self) -> None:
        round = Round(tiles=test_deck_furiten)
        round.do_action(0, HandTileAction(action_type=ActionType.DISCARD, tile=70))
        assert round._hands[0].waits == tiles_to_flags([4, 7, 19])
        assert round._hands[0].is_own_discard_furiten

    def test_own_discard_furiten_after_discard(self) -> None:
        round = Round(tiles=test_deck_furiten)
        round.do_action(0, HandTileAction(action_type=ActionType.DISCARD, tile=70))
        round.do_action(1, SimpleAction(action_type=ActionType.DRAW))
        assert round._hands[0].waits == tiles_to_flags([4, 7, 19])
        assert round._hands[0].is_own_discard_furiten

    def test_own_discard_furiten_after_call(self) -> None:
        round = Round(tiles=test_deck_furiten)
        round.do_action(0, HandTileAction(action_type=ActionType.DISCARD, tile=70))
        round.do_action(
            1, OpenCallAction(action_type=ActionType.CHII, other_tiles=(80, 90))
        )
        round.do_action(1, HandTileAction(action_type=ActionType.DISCARD, tile=43))
        assert round._hands[0].waits == tiles_to_flags([4, 7, 19])
        assert round._hands[0].is_own_discard_furiten

    def test_own_discard_no_furiten_after_closed_kan(self) -> None:
        round = Round(tiles=test_deck_furiten)
        round.do_action(0, ClosedKanAction(tiles=(70, 71, 72, 73)))
        round.do_action(0, SimpleAction(action_type=ActionType.CONTINUE))
        round.do_action(0, HandTileAction(action_type=ActionType.DISCARD, tile=20))
        assert round._hands[0].waits == tiles_to_flags([4, 19])
        assert not round._hands[0].is_own_discard_furiten

    def test_own_discard_no_furiten_after_added_kan(self) -> None:
        round = Round(tiles=test_deck_furiten)
        round.do_action(0, HandTileAction(action_type=ActionType.DISCARD, tile=70))
        round.do_action(
            1, OpenCallAction(action_type=ActionType.CHII, other_tiles=(80, 90))
        )
        round.do_action(1, HandTileAction(action_type=ActionType.DISCARD, tile=43))
        round.do_action(
            0, OpenCallAction(action_type=ActionType.PON, other_tiles=(40, 41))
        )
        round.do_action(0, HandTileAction(action_type=ActionType.DISCARD, tile=50))
        round.do_action(1, SimpleAction(action_type=ActionType.DRAW))
        round.do_action(1, HandTileAction(action_type=ActionType.DISCARD, tile=310))
        round.do_action(
            3, OpenCallAction(action_type=ActionType.PON, other_tiles=(311, 312))
        )
        round.do_action(3, HandTileAction(action_type=ActionType.DISCARD, tile=210))
        round.do_action(0, SimpleAction(action_type=ActionType.DRAW))
        round.do_action(
            0,
            AddKanAction(
                tile=42,
                pon_call=OpenCall(
                    call_type=CallType.PON,
                    called_player_index=1,
                    called_tile=43,
                    other_tiles=(40, 41),
                ),
            ),
        )
        round.do_action(0, SimpleAction(action_type=ActionType.CONTINUE))
        round.do_action(0, HandTileAction(action_type=ActionType.DISCARD, tile=60))
        round.display_info()
        assert round._hands[0].waits == tiles_to_flags([1])
        assert not round._hands[0].is_own_discard_furiten

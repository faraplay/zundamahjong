from collections.abc import Sequence
from typing import final

from ..mahjong.call import get_call_tiles, CallType
from ..mahjong.game_options import GameOptions
from ..mahjong.info import AllGameInfo
from ..mahjong.shanten.calculate_shanten import (
    calculate_shanten,
    combine_data,
    combine_data_get_datum,
    check_special_shanten,
    datum_to_shanten,
    get_tile_freqs,
    honours_shanten_data,
    suit_shanten_data,
    tile_freqs_by_suit,
)
from ..mahjong.tile import (
    MAX_TILE_VALUE,
    ORPHANS_FLAGS,
    TileId,
    TileValue,
    TileValueFlags,
    flags_contains_tile,
    get_tile_value,
    get_tile_values,
    tile_id_is_flower,
    tile_to_flags,
)


@final
class CalculatedGameInfo:
    def __init__(self, options: GameOptions, info: AllGameInfo) -> None:
        self.options = options
        self.info = info
        self.seen_frequencies = seen_frequencies(info)
        self.is_closed_hand = is_closed(info)
        self.has_flowers = has_flowers(info)
        self.called_orphan = called_orphan(info)
        self.yakuhai_values = yakuhai_values(info)
        self.hand_target_meld_count = hand_target_meld_count(info)
        self.hand_suit_freqs = hand_suit_freqs(info)

        self.progress_estimates = [
            progress_estimate(info, player) for player in range(info.player_count)
        ]
        self.player_furiten_tiles = [
            furiten_tiles(info, player) for player in range(info.player_count)
        ]

        self._cached_shantens: dict[
            tuple[TileValue, ...], tuple[int, TileValueFlags]
        ] = {}
        self._shanten_data_1_suit: list[list[tuple[int, TileValueFlags]] | None] = [
            None,
            None,
            None,
            None,
        ]
        self._shanten_data_2_suit: list[list[tuple[int, TileValueFlags]] | None] = [
            None,
            None,
        ]
        self._shanten_data_3_suit: list[list[tuple[int, TileValueFlags]] | None] = [
            None,
            None,
            None,
            None,
        ]

    def _get_shanten_data_1_suit(self, suit: int) -> list[tuple[int, TileValueFlags]]:
        result = self._shanten_data_1_suit[suit]
        if result is not None:
            return result
        result = calculate_suit_shanten_data(suit, self.hand_suit_freqs[suit])
        self._shanten_data_1_suit[suit] = result
        return result

    def _get_shanten_data_2_suit(self, suit: int) -> list[tuple[int, TileValueFlags]]:
        suit_last_bit = suit & 1
        result = self._shanten_data_2_suit[suit_last_bit]
        if result is not None:
            return result
        result = combine_data(
            self._get_shanten_data_1_suit(suit_last_bit),
            self._get_shanten_data_1_suit(suit_last_bit | 2),
            self.hand_target_meld_count,
        )
        self._shanten_data_2_suit[suit_last_bit] = result
        return result

    def _get_shanten_data_3_suit(
        self, missing_suit: int
    ) -> list[tuple[int, TileValueFlags]]:
        result = self._shanten_data_3_suit[missing_suit]
        if result is not None:
            return result
        result = combine_data(
            self._get_shanten_data_2_suit(missing_suit ^ 1),
            self._get_shanten_data_1_suit(missing_suit ^ 2),
            self.hand_target_meld_count,
        )
        self._shanten_data_3_suit[missing_suit] = result
        return result

    def _get_shanten_data_4_suit(self) -> tuple[int, TileValueFlags]:
        return combine_data_get_datum(
            self._get_shanten_data_2_suit(0),
            self._get_shanten_data_2_suit(1),
            self.hand_target_meld_count,
        )

    def get_shanten(self, tiles: Sequence[TileId]) -> tuple[int, TileValueFlags]:
        tiles_count = len(tiles)
        meld_count = tiles_count // 3
        tile_values = tuple(sorted(get_tile_values(tiles)))
        result = self._cached_shantens.get(tile_values)
        if result is not None:
            return result

        tile_freqs = get_tile_freqs(tile_values)
        suit_freqs = tile_freqs_by_suit(tile_freqs)
        missing_suits_indicator = sum(
            4 + suit
            for suit in range(4)
            if suit_freqs[suit] != self.hand_suit_freqs[suit]
        )
        if missing_suits_indicator >= 8:
            result = calculate_shanten(tile_values, self.info.player_count == 3)
            self._cached_shantens[tile_values] = result
            return result

        if missing_suits_indicator == 0:
            datum = self._get_shanten_data_4_suit()
        else:
            missing_suit = missing_suits_indicator - 4
            datum = combine_data_get_datum(
                calculate_suit_shanten_data(missing_suit, suit_freqs[missing_suit]),
                self._get_shanten_data_3_suit(missing_suit),
                meld_count,
            )

        if tiles_count >= 13:
            datum = check_special_shanten(datum, tile_freqs)
        result = datum_to_shanten(datum, meld_count, self.info.player_count == 3)
        self._cached_shantens[tile_values] = result
        return result


def seen_frequencies(info: AllGameInfo) -> list[int]:
    freqs = [0] * (MAX_TILE_VALUE + 1)

    for tile in info.round_info.dora:
        if not tile_id_is_flower(tile):
            freqs[get_tile_value(tile)] += 1
    for tile in info.player_info.hand:
        if not tile_id_is_flower(tile):
            freqs[get_tile_value(tile)] += 1
    for player_calls in info.round_info.calls:
        for call in player_calls:
            for tile in get_call_tiles(call):
                freqs[get_tile_value(tile)] += 1
    for discard in info.round_info.discards:
        if (
            not discard.is_called
            and not discard.is_added_kan
            and not discard.is_closed_kan
        ):
            freqs[get_tile_value(discard.tile)] += 1

    return freqs


def is_closed(info: AllGameInfo) -> bool:
    return all(
        call.call_type == CallType.CLOSED_KAN
        for call in info.round_info.calls[info.player_index]
    )


def has_flowers(info: AllGameInfo) -> bool:
    return any(tile_id_is_flower(tile) for tile in info.player_info.hand)


def called_orphan(info: AllGameInfo) -> bool:
    return any(
        flags_contains_tile(ORPHANS_FLAGS, tile)
        for call in info.round_info.calls[info.player_index]
        for tile in get_call_tiles(call)
    )


def yakuhai_values(info: AllGameInfo) -> frozenset[TileValue]:
    seat = (info.player_index - info.game_info.sub_round) % info.player_count
    values = {31 + seat, 31 + info.game_info.wind_round, 35, 36, 37}
    if info.player_count == 3:
        values.add(34)
    return frozenset(values)


def progress_estimate(info: AllGameInfo, player: int) -> int:
    if player == info.player_index:
        return 0
    return 12 if info.round_info.riichi_discard_indexes[player] is not None else 0


def furiten_tiles(info: AllGameInfo, player: int) -> TileValueFlags:
    if player == info.player_index:
        return 0
    flags = 0
    for discard in reversed(info.round_info.discards):
        if discard.is_new:
            continue
        if discard.is_closed_kan:
            continue
        if tile_id_is_flower(discard.tile):
            continue
        flags |= tile_to_flags(discard.tile)
        if discard.player == player:
            break

    for discard in info.round_info.discards:
        if (
            discard.player == player
            and not discard.is_added_kan
            and not discard.is_closed_kan
            and not tile_id_is_flower(discard.tile)
        ):
            flags |= tile_to_flags(discard.tile)

    riichi_discard_index = info.round_info.riichi_discard_indexes[player]
    if riichi_discard_index is None:
        return flags

    for discard in reversed(info.round_info.discards[riichi_discard_index:]):
        if (
            not discard.is_new
            and not discard.is_closed_kan
            and not tile_id_is_flower(discard.tile)
        ):
            flags |= tile_to_flags(discard.tile)

    return flags


def hand_target_meld_count(info: AllGameInfo) -> int:
    return len(info.player_info.hand) // 3


def hand_suit_freqs(
    info: AllGameInfo,
) -> tuple[list[int], list[int], list[int], list[int]]:
    return tile_freqs_by_suit(get_tile_freqs(get_tile_values(info.player_info.hand)))


def calculate_suit_shanten_data(
    suit: int, suit_freqs: list[int]
) -> list[tuple[int, TileValueFlags]]:
    if suit == 3:
        return honours_shanten_data(suit_freqs)
    else:
        return suit_shanten_data(suit, suit_freqs)

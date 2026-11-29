from ..tile import honour_suit, tile_value_to_flag, DRAGONS_FLAGS, WINDS_FLAGS
from .pattern_calculator import PatternCalculator, register_pattern


@register_pattern(
    "LITTLE_THREE_DRAGONS",
    display_name="Little Three Dragons",
    yaku=5,
)
def little_three_dragons(self: PatternCalculator) -> int:
    """
    The hand contains two triplets or quads of dragons,
    and a pair of the third dragon.
    """
    non_triplet_dragons = DRAGONS_FLAGS & ~self.triplet_tiles
    return int(non_triplet_dragons == tile_value_to_flag(self.pair_tile))


@register_pattern(
    "BIG_THREE_DRAGONS",
    display_name="Big Three Dragons",
    yaku=8,
)
def big_three_dragons(self: PatternCalculator) -> int:
    """
    The hand contains three triplets or quads of dragons.
    """
    return int(DRAGONS_FLAGS & ~self.triplet_tiles == 0)


@register_pattern(
    "FOUR_LITTLE_WINDS",
    display_name="Four Little Winds",
    yaku=12,
)
def four_little_winds(self: PatternCalculator) -> int:
    """
    The hand contains three triplets or quads of winds,
    and a pair of the fourth wind.
    """
    non_triplet_winds = WINDS_FLAGS & ~self.triplet_tiles
    return int(non_triplet_winds == tile_value_to_flag(self.pair_tile))


@register_pattern(
    "FOUR_BIG_WINDS",
    display_name="Four Big Winds",
    yaku=16,
)
def four_big_winds(self: PatternCalculator) -> int:
    """
    The hand contains four triplets or quads of winds.
    """
    return int(WINDS_FLAGS & ~self.triplet_tiles == 0)


@register_pattern(
    "ALL_HONOURS",
    display_name="All Honours",
    yaku=10,
)
def all_honours(self: PatternCalculator) -> int:
    """
    Every tile is an honour tile.
    """
    return int(self.used_suits == {honour_suit})

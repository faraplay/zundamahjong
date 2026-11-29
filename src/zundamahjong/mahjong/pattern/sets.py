from ..tile import NINES_FLAGS

from .pattern_calculator import PatternCalculator, register_pattern
from .wait_pattern import WaitPattern


@register_pattern(
    "ALL_TRIPLETS",
    display_name="All Triplets",
    yaku=3,
)
def all_triplets(self: PatternCalculator) -> int:
    """
    All four melds are triplets or quads.
    """
    return int(self.triplet_tiles.bit_count() == 4)


@register_pattern(
    "TRIPLE_TRIPLETS",
    display_name="Triple Triplets",
    yaku=4,
)
def triple_triplets(self: PatternCalculator) -> int:
    """
    The hand has three triplets or quads of the same number in different suits.
    """
    return int(any((NINES_FLAGS << i) & ~self.triplet_tiles == 0 for i in range(9)))


@register_pattern(
    "THREE_CONCEALED_TRIPLETS",
    display_name="Three Concealed Triplets",
    yaku=3,
)
def three_concealed_triplets(self: PatternCalculator) -> int:
    """
    The hand contains three closed triplets or quads.
    """
    return int(self.concealed_triplets == 3)


@register_pattern(
    "FOUR_CONCEALED_TRIPLETS",
    display_name="Four Concealed Triplets",
    yaku=12,
)
def four_concealed_triplets(self: PatternCalculator) -> int:
    """
    The hand contains four closed triplets or quads, and the winning tile
    is not part of the pair.
    """
    return int(
        self.concealed_triplets == 4 and self.wait_pattern == WaitPattern.SHANPON
    )


@register_pattern(
    "FOUR_CONCEALED_TRIPLETS_1_SIDED_WAIT",
    display_name="Four Concealed Triplets 1-sided Wait",
    yaku=12,
)
def four_concealed_triplets_1_sided_wait(self: PatternCalculator) -> int:
    """
    The hand contains four closed triplets or quads, and the winning tile
    is part of the pair.
    """
    return int(self.concealed_triplets == 4 and self.wait_pattern == WaitPattern.TANKI)


@register_pattern(
    "THREE_QUADS",
    display_name="Three Quads",
    yaku=4,
)
def three_quads(self: PatternCalculator) -> int:
    """
    The hand contains three quads.
    """
    return int(self.quads == 3)


@register_pattern(
    "FOUR_QUADS",
    display_name="Four Quads",
    yaku=18,
)
def four_quads(self: PatternCalculator) -> int:
    """
    The hand contains four quads.
    """
    return int(self.quads == 4)

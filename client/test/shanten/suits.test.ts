import { expect, test } from "vitest";
import { suit_shanten_data } from "../../src/shanten";

test("Test suit_shanten_1", () => {
  expect(suit_shanten_data([1, 0, 0, 0, 0, 0, 0, 0, 0])).toEqual([
    [0, 0b000_000_000],
    [1, 0b100_000_000],
    [1, 0b111_000_000],
    [1, 0b111_111_111],
    [1, 0b111_111_111],
    [1, 0b111_111_111],
    [1, 0b111_111_111],
    [1, 0b111_111_111],
    [1, 0b111_111_111],
    [1, 0b111_111_111],
  ]);
});

test("Test suit_shanten_5", () => {
  expect(suit_shanten_data([0, 0, 0, 0, 1, 0, 0, 0, 0])).toEqual([
    [0, 0b000_000_000],
    [1, 0b000_010_000],
    [1, 0b001_111_100],
    [1, 0b111_111_111],
    [1, 0b111_111_111],
    [1, 0b111_111_111],
    [1, 0b111_111_111],
    [1, 0b111_111_111],
    [1, 0b111_111_111],
    [1, 0b111_111_111],
  ]);
});

test("Test suit_shanten_34", () => {
  expect(suit_shanten_data([0, 0, 1, 1, 0, 0, 0, 0, 0])).toEqual([
    [0, 0b000_000_000],
    [1, 0b001_100_000],
    [2, 0b010_010_000],
    [2, 0b111_111_111],
    [2, 0b111_111_111],
    [2, 0b111_111_111],
    [2, 0b111_111_111],
    [2, 0b111_111_111],
    [2, 0b111_111_111],
    [2, 0b111_111_111],
  ]);
});

test("Test suit_shanten_2344", () => {
  expect(suit_shanten_data([0, 1, 1, 2, 0, 0, 0, 0, 0])).toEqual([
    [0, 0b000_000_000],
    [2, 0b000_000_000],
    [3, 0b000_000_000],
    [4, 0b100_100_000],
    [4, 0b111_111_000],
    [4, 0b111_111_111],
    [4, 0b111_111_111],
    [4, 0b111_111_111],
    [4, 0b111_111_111],
    [4, 0b111_111_111],
  ]);
});

test("Test suit_shanten_233444556", () => {
  expect(suit_shanten_data([0, 1, 2, 3, 2, 1, 0, 0, 0])).toEqual([
    [0, 0b000_000_000],
    [2, 0b000_000_000],
    [3, 0b000_000_000],
    [5, 0b000_000_000],
    [6, 0b000_000_000],
    [7, 0b111_111_100],
    [9, 0b000_000_000],
    [9, 0b111_111_111],
    [9, 0b111_111_111],
    [9, 0b111_111_111],
  ]);
});

test("Test suit_shanten_times_1000", () => {
  for (let i = 0; i++; i < 1000) {
    suit_shanten_data([0, 1, 2, 3, 2, 1, 0, 0, 0]);
  }
});

test("Test suit_shanten_long_times_1000", () => {
  for (let i = 0; i++; i < 1000) {
    suit_shanten_data([0, 1, 2, 3, 2, 4, 3, 1, 3]);
  }
});

test("Test suit_shanten_all", () => {
  function hand_from_code(hand_code: number) {
    const hand = [];
    for (let i = 0; i < 9; i++) {
      hand.push(hand_code % 5);
      hand_code = Math.trunc(hand_code / 5);
    }
    return hand;
  }

  const limit = 5 * 5 * 5 * 5 * 5 * 5;
  const datas = [];
  for (let hand_code = 0; hand_code < limit; hand_code++) {
    const hand = hand_from_code(hand_code);
    datas.push(suit_shanten_data(hand));
  }

  for (const [hand_code, data] of datas.entries()) {
    for (let tile = 0; tile < 9; tile++) {
      if (hand_from_code(hand_code)[tile] == 4) {
        continue;
      }
      const mask = 0b100_000_000 >> tile;
      const added_hand_code = hand_code + 5 ** tile;
      if (added_hand_code >= limit) {
        break;
      }
      for (let k = 0; k < 10; k++) {
        if (data[k][1] & mask) {
          expect(data[k][0] + 1).toEqual(datas[added_hand_code][k][0]);
        } else {
          expect(data[k][0]).toEqual(datas[added_hand_code][k][0]);
        }
      }
    }
  }
}, 60_000);

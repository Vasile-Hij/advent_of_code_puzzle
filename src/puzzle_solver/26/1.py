from math import prod
from collections import Counter

title = "--- Day 1: Dusty Shed ---"


class PuzzleSolver:
    @classmethod
    def helper(cls, puzzle_input, calculate_items):
        items = Counter(puzzle_input).most_common()[calculate_items]
        return prod(int(item) for item, _ in items)

    @classmethod
    def part_a(cls, puzzle_input):
        return cls.helper(puzzle_input, slice(3))

    @classmethod
    def part_b(cls, puzzle_input):
        return cls.helper(puzzle_input, slice(-3, None))

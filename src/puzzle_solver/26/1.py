from math import prod
from collections import Counter

title = "--- Day 1: Dusty Shed ---"


class PuzzleSolver:
    @classmethod
    def helper(cls, puzzle_input):
        return Counter(puzzle_input).most_common()

    @classmethod
    def part_a(cls, puzzle_input):
        return prod(int(item) for item, _ in cls.helper(puzzle_input)[:3])

    @classmethod
    def part_b(cls, puzzle_input):
        return prod(int(item) for item, _ in Counter(puzzle_input).most_common()[-3:])

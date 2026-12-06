from itertools import combinations
from utils import SolverBase

title = "--- Day 3: Foggy Forest ---"


class PuzzleSolver(SolverBase):
    @classmethod
    def helper(cls, puzzle_input):
        return cls.matrix_2d(grid=puzzle_input, skip=".")

    @classmethod
    def part_a(cls, puzzle_input):
        trees = cls.helper(puzzle_input)
        top_down = sorted(trees, key=lambda tree: (tree[0], tree[1]))

        counter = 0
        for (left_col, left_row), (right_col, right_row) in combinations(top_down, 2):
            if left_row == right_row:
                side = right_col - left_col
                counter += (left_col, left_row + side) in trees and (
                    right_col,
                    right_row + side,
                ) in trees
        return counter

    @classmethod
    def part_b(cls, puzzle_input):
        return

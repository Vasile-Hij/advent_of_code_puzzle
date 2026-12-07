from itertools import combinations

from utils import SolverBase

title = "--- Day 3: Foggy Forest ---"


class PuzzleSolver(SolverBase):
    @classmethod
    def helper(cls, puzzle_input):
        return cls.matrix_2d(grid=puzzle_input, skip=".")

    @classmethod
    def count_squares(cls, trees, lined_up_only):
        found = 0

        for (left_col, left_row), (right_col, right_row) in combinations(trees, 2):
            step_col, step_row = right_col - left_col, right_row - left_row
            if lined_up_only and step_col and step_row:
                continue
            for turn in (1, -1):
                found += (
                    left_col - turn * step_row,
                    left_row + turn * step_col,
                ) in trees and (
                    right_col - turn * step_row,
                    right_row + turn * step_col,
                ) in trees
        return found // 4

    @classmethod
    def part_a(cls, puzzle_input):
        return cls.count_squares(cls.helper(puzzle_input), lined_up_only=True)

    @classmethod
    def part_b(cls, puzzle_input):
        return cls.count_squares(cls.helper(puzzle_input), lined_up_only=False)

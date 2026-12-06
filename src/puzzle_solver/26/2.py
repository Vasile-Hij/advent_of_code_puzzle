title = "--- Day 2: Fulminating Farmland ---"


class PuzzleSolver:
    @classmethod
    def helper(cls, puzzle_input):
        return list(puzzle_input[0])

    @classmethod
    def part_a(cls, puzzle_input):
        waypoints = cls.helper(puzzle_input)
        pattern = "roygbv"

        pattern_length = len(pattern)
        doubled_pattern = pattern + pattern

        position = 0
        total_distance = 0

        for color in waypoints:
            if color not in pattern:
                continue
            position_in_pattern = position % pattern_length
            next_waypoint = doubled_pattern.index(color, position_in_pattern + 1)
            distance = next_waypoint - position_in_pattern

            total_distance += distance
            position += distance

        return total_distance

    @classmethod
    def part_b(cls, puzzle_input):
        waypoints = cls.helper(puzzle_input)
        return len(waypoints) * 6 - 5  # all letters becoming r (6) except 5 times

title = "--- Day 4: Perilous Pier ---"


class PuzzleSolver:
    @classmethod
    def calculate_cheapest_barcode(cls, elements, length):
        if length == 1:
            return 1

        for item in range(1, length + 1):
            pattern = {(index % item, elem) for index, elem in elements}
            if len(pattern) == len({index % item for index, _ in pattern}):
                return item

        return length

    @classmethod
    def find_string(cls, line):
        length = len(line)
        elements = {(index, elem) for index, elem in enumerate(line) if elem != "?"}
        return elements, length

    @classmethod
    def calculate(cls, line):
        elements, length = cls.find_string(line)
        return cls.calculate_cheapest_barcode(elements, length)

    @classmethod
    def part_a(cls, puzzle_input):
        lines = puzzle_input

        counter = 0
        for line in lines:
            counter += cls.calculate(line)
        return counter

    @classmethod
    def part_b(cls, puzzle_input):
        return cls.calculate("".join(line.strip() for line in puzzle_input))

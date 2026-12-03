import argparse

from file import FileReader

type Grid = dict[tuple[int, int], str]
type Dim = tuple[int, int]


def create_grid(rows: list[str]) -> tuple[set, Dim]:
    grid = set()
    for i, row in enumerate(rows):
        for j, col in enumerate(row):
            if col == "#":
                grid.add((i, j))
    row_count = len(rows)
    col_count = len(rows[0])
    return grid, (row_count, col_count)


def count_squares(grid: set, dim: Dim):
    coords = set()
    count = 0
    max_row, max_col = dim
    for coord in grid:
        row, col = coord
        for i in range(row + 1, max_row):
            down = (i, col)
            dist = i - row
            top_right = (row, col + dist)
            bottom_right = (i, col + dist)
            if down in grid and top_right in grid and bottom_right in grid:
                count += 1

    print(count)


def main(path="01.txt"):
    file = FileReader()
    text = file.read(path)

    grid, dim = create_grid(text)
    print(grid)
    count_squares(grid, dim)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("-f", "--file", help="filename")
    args = parser.parse_args()
    main(args.file)

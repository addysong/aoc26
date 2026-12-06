import sys


def get_bottom_right_squares(r: int, c: int, grid: list[list[bool]]) -> int:
    count = 0

    for i in range(1, min(r, c) + 1):
        if grid[r][c - i] and grid[r - i][c] and grid[r - i][c - i]:
            count += 1

    return count


if __name__ == "__main__":
    grid = []
    squares = 0

    with open(sys.argv[1]) as file:
        for i, line in enumerate(file):
            line = line.rstrip()

            grid.append([False] * len(line))
            for j, c in enumerate(line):
                if c == "#":
                    grid[i][j] = True
                    squares += get_bottom_right_squares(i, j, grid)

    print(squares)

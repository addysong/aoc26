import sys

# Define the "anchor" of a square as the bottom vertex, bottom-right vertex for grid
# aligned squares. For each tree count each square where that tree is the anchor.


def get_bottom_right_squares(r: int, c: int, grid: set[tuple[int, int]]) -> int:
    count = 0

    for i in range(r):
        for j in range(c + 1):
            if (i, j) not in grid:
                continue

            diff = (i - r, j - c)

            vertex3 = (i - diff[1], j + diff[0])
            if vertex3 not in grid:
                continue

            if (vertex3[0] - diff[0], vertex3[1] - diff[1]) in grid:
                count += 1

    return count


if __name__ == "__main__":
    grid = set()
    squares = 0

    with open(sys.argv[1]) as file:
        for i, line in enumerate(file):
            line = line.rstrip()

            for j, c in enumerate(line):
                if c == "#":
                    grid.add((j, i))
                    squares += get_bottom_right_squares(j, i, grid)

    print(squares)

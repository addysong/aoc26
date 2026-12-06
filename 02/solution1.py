import sys

COLORS = {c: i for i, c in enumerate("roygbv")}
NUM_COLORS = len(COLORS)

if __name__ == "__main__":
    instructions = ""
    with open(sys.argv[1]) as f:
        instructions = f.read().rstrip()

    prev_color = 0
    distance = 0
    for instruction in instructions:
        color = COLORS[instruction]
        distance += color - prev_color
        if color <= prev_color:
            distance += NUM_COLORS

        prev_color = color

    print(distance)

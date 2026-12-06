import sys

COLORS = {c: i for i, c in enumerate("roygbv")}
NUM_COLORS = len(COLORS)

if __name__ == "__main__":
    instructions = ""
    with open(sys.argv[1]) as f:
        instructions = f.read().rstrip()

    highest = NUM_COLORS - 1
    lowest = NUM_COLORS - 1
    for instruction in instructions:
        index = (COLORS[instruction] - 1) % NUM_COLORS
        lowest = min(lowest, index)

    distance = len(instructions) * NUM_COLORS - (highest - lowest)
    print(distance)

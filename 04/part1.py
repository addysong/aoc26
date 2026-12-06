import sys


def is_encodable(barcode: str, n: int) -> bool:
    instructions = [None] * len(barcode)

    for i, color in enumerate(barcode):
        if color == "?":
            continue

        if instructions[i % n] is None:
            instructions[i % n] = color
        elif instructions[i % n] != color:
            return False

    return True


def find_min_instructions(barcode: str) -> int:
    for i in range(1, len(barcode) + 1):
        if is_encodable(barcode, i):
            return i

    assert False


if __name__ == "__main__":
    with open(sys.argv[1]) as file:
        total = 0
        for line in file:
            line = line.rstrip()

            total += find_min_instructions(line)

        print(total)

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
        barcode = file.read().replace("\n", "")

        min_instructions = find_min_instructions(barcode)

        print(min_instructions)

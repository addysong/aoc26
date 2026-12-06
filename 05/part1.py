import re
import sys
from collections import deque

MAX_OPERATIONS = 3


def operate(current: int, button: str) -> int:
    if button.startswith("*"):
        a = int(button[1:])
        return current * a

    if button.startswith("/"):
        a = int(button[1:])
        return current // a

    if button.find("->", 1) >= 0:
        a, b = button.split("->")
        result = str(current).replace(a, b)
        return int(result)

    if button == "oct":
        result = oct(current)[2:]
        return int(result)

    if button == "bksp":
        return current // 10

    return current * 10 + int(button)


if __name__ == "__main__":
    results = set()

    button_pattern = re.compile(r"\[(.*?)\]")
    buttons = None
    with open(sys.argv[1]) as file:
        buttons = button_pattern.findall(file.read().rstrip())

    queue = deque()
    queue.append((0, 1))
    while queue:
        current, num_operations = queue.popleft()

        for button in buttons:
            result = operate(current, button)

            if result not in results and num_operations < MAX_OPERATIONS:
                queue.append((result, num_operations + 1))

            results.add(result)

    print(sum(results))

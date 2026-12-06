import sys

NUM_COMMON_IDS = 3

if __name__ == "__main__":
    totals = {}
    with open(sys.argv[1]) as file:
        for line in file:
            line = line.rstrip()
            num = int(line)
            if num not in totals:
                totals[num] = 0
            totals[num] += 1

    total_tuples = [(totals[k], k) for k in totals]
    total_tuples.sort(reverse=True)

    solution = 1
    for i in range(NUM_COMMON_IDS):
        solution *= total_tuples[i][1]

    print(solution)

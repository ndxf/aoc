with open("input1.txt") as f:
    sections = f.read().strip().split("\n\n")

ranges = [tuple(map(int, line.split("-"))) for line in sections[0].splitlines()]
numbers = [int(line) for line in sections[1].splitlines()]

in_range_count = 0

# for r in ranges:
#     print(f"Range: {r[0]}, {r[1]}")

for n in numbers:
    # print(f"Number: {n}")
    double_count_protected = False
    for r in ranges:
        if r[0] <= n and n <= r[1] and not double_count_protected:
            in_range_count += 1
            double_count_protected = True


print(in_range_count)
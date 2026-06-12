def does_overlap(r1, r2):
    return r1[0] <= r2[1] and r2[0] <= r1[1]

def does_overlap(r1, r2):
    return r1[0] <= r2[1] and r2[0] <= r1[1]

def merge_ranges(ranges):
    sorted_ranges = sorted(ranges, key=lambda r: r[0])
    merged = [sorted_ranges[0]]
    for current in sorted_ranges[1:]:
        last = merged[-1]
        if does_overlap(last, current):
            merged[-1] = (min(last[0], current[0]), max(last[1], current[1]))
        else:
            merged.append(current)
    return merged

with open("input1.txt") as f:
    sections = f.read().strip().split("\n\n")

ranges = [tuple(map(int, line.split("-"))) for line in sections[0].splitlines()]

total_in_range = 0

# for r in ranges:
#     print(f"Range: {r[0]}, {r[1]}")

# for i, j in ranges:
#     for k, l in ranges:
#         if (i, j) != (k, l):
#             if does_overlap((i, j), (k, l)):
#                 print(f"Overlap: {i}-{j} and {k}-{l}")
    


# print(total_in_range)


ranges = [tuple(map(int, line.split("-"))) for line in sections[0].splitlines()]
ranges = merge_ranges(ranges)

total_in_range = 0
# print("Merged Ranges:")
for r in ranges:
    # print(f"Range: {r[0]}, {r[1]}")
    total_in_range += r[1] - r[0] + 1

print(total_in_range)

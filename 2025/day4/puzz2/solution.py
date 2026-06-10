def print_grid(grid):
    for i in range(len(grid)):
        for j in range(len(grid[i])):
            print(grid[i][j], end="")
        print()
    return

def neighbour_char_count(grid, i, j, char):
    count = 0
    for x in range(i - 1, i + 2):
        for y in range(j - 1, j + 2):
            if x < 0 or y < 0 or x >= len(grid) or y >= len(grid[i]):
                continue
            if grid[x][y] == char:
                count += 1
    return count

grid = []

with open("input.txt", "r") as f:
    l = 0
    for line in f:
        grid.append([0] * len(line))
        line = line.strip()
        if not line:
            continue
        for i in range(len(line)):
            grid[l][i] = line[i]
        l += 1
count_removed = 0
threshold = 4
count_removed_per_iteration = -1
while count_removed_per_iteration != 0:
    count_removed_per_iteration = 0
    for i in range(len(grid)):
        for j in range(len(grid[i])):
            if grid[i][j] == "@":
                count = neighbour_char_count(grid, i, j, "@")
                if count <= threshold:
                    count_removed += 1
                    grid[i][j] = "x"
                    count_removed_per_iteration += 1

# for i in range(len(grid)):
#     for j in range(len(grid[i])):
#         if grid[i][j] == "@":
#             count = neighbour_char_count(grid, i, j, "@")
#             if count <= threshold:
#                 count_removed += 1
#                 grid[i][j] = "x"
#             if i > 0:
#                 i = i - 1

print(count_removed)

# print(grid)
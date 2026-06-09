def check_if_invalid(num):
    num_str = str(num)
    if num_str[0:len(num_str)//2] == num_str[len(num_str)//2:]:
        return True
    return False

total = 0
ranges = []
with open("input.txt", "r") as f:
    for line in f:
        ranges_raw = line.split(",")
        for ran in ranges_raw:
            ran = ran.split("-")
            ranges.append((int(ran[0]), int(ran[1])))

for i in range(len(ranges)):
    start, end = ranges[i]
    for j in range(start, end + 1):
        is_invalid = check_if_invalid(j)
        if is_invalid:
            total += j

print(total)

# print(check_if_invalid(11))
# print(check_if_invalid(1010))
# print(check_if_invalid(1188511885))
# print(check_if_invalid(446446))
# print(check_if_invalid(101))

# print(sum)
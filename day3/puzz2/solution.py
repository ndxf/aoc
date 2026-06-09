def check_substring(num_str, substr):
    if len(num_str) % len(substr) != 0:
        return False
    times = len(num_str) // len(substr)
    for i in range(times):
        if num_str[i*len(substr):(i+1)*len(substr)] != substr:
            print("----------------: " + num_str[i*len(substr):(i+1)*len(substr)])
            return False
        else:
            print("++++++++++++++++: " + num_str[i*len(substr):(i+1)*len(substr)])
            pass
    return True

def check_if_invalid(num):
    num_str = str(num)
    substr = ""
    init_char = num_str[0]
    sub_found = False
    for i in range(len(num_str)):
        print(substr)
        if i == 0:
            substr += num_str[i]
        elif num_str[i] is not init_char:
            substr += num_str[i]
        else:
            sub_found = check_substring(num_str, substr)
            if sub_found:
                return True
            substr += num_str[i]
    return False

# total = 0
# ranges = []
# with open("input.txt", "r") as f:
#     for line in f:
#         ranges_raw = line.split(",")
#         for ran in ranges_raw:
#             ran = ran.split("-")
#             ranges.append((int(ran[0]), int(ran[1])))

# for i in range(len(ranges)):
#     start, end = ranges[i]
#     for j in range(start, end + 1):
#         is_invalid = check_if_invalid(j)
#         if is_invalid:
#             total += j

# print(total)

# print(check_if_invalid(11))
# print(check_if_invalid(1010))
# print(check_if_invalid(1188511885))
# print(check_if_invalid(446446))
# print(check_if_invalid(101))
# print(check_if_invalid(123123123))
# print(check_if_invalid(123123124))
print(check_if_invalid(123121231212312))
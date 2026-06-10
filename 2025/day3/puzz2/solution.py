# def get_joltage(num_str, size_left):
#     max_i = max(range(len(num_str)), key=lambda i: num_str[i])
#     if max_i == len(num_str) - 1:
#         return get_joltage(num_str[:max_i], size_left - 1) + num_str[max_i]
#     suffix = num_str[max_i + 1:]
#     if len(suffix) >= size_left-1:
#         return num_str[max_i:]
#     else:
#         return get_joltage(num_str[:max_i], size_left - len(suffix)) + num_str[max_i:]

def get_joltage(num_str, size_left):
    if not num_str or size_left == 0:
        return ""
    # print(f"============num_str: {num_str}, size_left: {size_left}")
    
    max_i = max(range(len(num_str)), key=lambda i: num_str[i])
    # # max rightmost digit
    # max_i = max(range(len(num_str)), key=lambda i: (num_str[i], i))
    
    if max_i == len(num_str) - 1:
        # print("max_i is at the end")
        # print(f"num_str[:max_i]: {num_str[:max_i]}, size_left - 1: {size_left - 1}", f"num_str[max_i]: {num_str[max_i]}")
        return get_joltage(num_str[:max_i], size_left - 1) + num_str[max_i]
    
    suffix = num_str[max_i + 1:]
    if len(suffix) == size_left - 1:
        # print("suffix is long enough")
        return num_str[max_i:]
    elif len(suffix) > size_left - 1:
        # print("suffix is longer than needed")
        # print(f"num_str[:max_i]: {num_str[:max_i]}, size_left - (len(suffix) + 1): {size_left - (len(suffix) + 1)}, num_str[max_i]: {num_str[max_i:]}")
        return num_str[max_i] + get_joltage(num_str[max_i:], size_left - 1)
    else:
        # print("suffix is not long enough")
        # print(f"num_str[:max_i]: {num_str[:max_i]}, size_left - (len(suffix) + 1): {size_left - (len(suffix) + 1)}, num_str[max_i]: {num_str[max_i:]}")
        return get_joltage(num_str[:max_i], size_left - (len(suffix) + 1)) + num_str[max_i:]

# joltage = 0
# j_size = 12

# with open("input.txt", "r") as f:
#     for line in f:
#         num_str = line.strip()
#         if not num_str:
#             continue
#         joltage += int(get_joltage(num_str, j_size))

# print(joltage)

print(get_joltage("987654321111111", 12))
print(get_joltage("811111111111119", 12))
print(get_joltage("234234234234278", 12))
print(get_joltage("818181911112111", 12))

# print(get_joltage("123456798", 3))
# print(get_joltage("818181911112111", 12))

# print(get_largest_three_indices("789"))
# print(get_largest_three_indices("798"))
# print(get_largest_three_indices("879"))
# print(get_largest_three_indices("897"))

# num_str = "818181"
# max_i = max(range(len(num_str)), key=lambda i: (num_str[i], i))
# print(max_i)  # → 4
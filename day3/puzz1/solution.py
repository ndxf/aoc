def get_largest_three_indices(num_str):
    digits = [(int(digit), index) for index, digit in enumerate(num_str)]
    sorted_digits = sorted(digits, key=lambda x: x[0], reverse=True)
    return [i for _, i in sorted_digits[:3]]

joltage = 0

with open("input.txt", "r") as f:
    for line in f:
        num_str = line.strip()
        if not num_str:
            continue
        ltdwi = get_largest_three_indices(num_str)
        first = ltdwi[0]
        second = ltdwi[1]
        third = ltdwi[2]
        largest = len(num_str) - 1
        if first == largest:
            # print("first is largest")
            jolt_num = int(num_str[second] + num_str[first])
        elif first < second:
            # print("first is smaller than second")
            jolt_num = int(num_str[first] + num_str[second])
        elif first > third and first > second:
            # print("first is larger than second and third")
            gogo = num_str[first+1:]
            gaga = get_largest_three_indices(gogo)
            # print(gaga[0])
            jolt_num = int(num_str[first] + gogo[gaga[0]])
        else:
            # print("first is in the middle")
            jolt_num = int(num_str[first] + num_str[third])
        # print(f"num_str: {num_str}, largest: {largest}, first: {first}, second: {second}, third: {third}, jolt_num: {jolt_num}")
        joltage += jolt_num

print(joltage)

# print(get_largest_three_indices("789"))
# print(get_largest_three_indices("798"))
# print(get_largest_three_indices("879"))
# print(get_largest_three_indices("897"))
from math import prod

with open("input1.txt") as f:
    inputs = [line.split() for line in f.read().strip().splitlines()]

total = 0
for row in zip(*inputs):
    *nums, operand = row
    values = list(map(int, nums))
    if operand == "+":
        total += sum(values)
    elif operand == "*":
        total += prod(values)

print(total)
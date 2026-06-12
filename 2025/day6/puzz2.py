def get_column_widths(inputs: list[str]) -> list[int]:
    widths = []
    for row in inputs:
        values = list(map(int, row.strip().split()))
        if not widths:
            widths = [len(str(v)) for v in values]
        else:
            widths = [max(w, len(str(v))) for w, v in zip(widths, values)]
    return widths

with open("input1.txt") as f:
    all_lines = [line.rstrip("\n") for line in f]

inputs = all_lines[:-1]
col_widths = get_column_widths(inputs)
transposed = ["".join(col) for col in zip(*all_lines)]

pointer = 0
pointers = []
for w in col_widths:
    pointers.append(pointer)
    pointer += w + 1

operands = [transposed[p][-1] for p in pointers]
answers = [0 if op == "+" else 1 for op in operands]
skip_cols = {p - 1 for p in pointers}

op_count = 0
for i in range(len(all_lines[0])):
    if i in skip_cols and i != 0:
        op_count += 1
    elif transposed[i][:-1].strip() == "":
        continue
    else:
        num = int(transposed[i][:-1].strip())
        if operands[op_count] == "+":
            answers[op_count] += num
        elif operands[op_count] == "*":
            answers[op_count] *= num

print(sum(answers))
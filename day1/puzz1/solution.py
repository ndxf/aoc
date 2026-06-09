start = 50
password = 0

with open("input.txt", "r") as f:
    for line in f:
        word = line.strip()
        if not word:
            continue

        action = word[0]
        argum = word[1:]

        if action == "L":
            start = (start - int(argum)) % 100
        elif action == "R":
            start = (start + int(argum)) % 100

        if start == 0:
            password += 1

print(password)
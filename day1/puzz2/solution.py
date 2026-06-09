start = 50
password = 0

with open("input.txt", "r") as f:
    for line in f:
        word = line.strip()
        if not word:
            continue

        action = word[0]
        argum = int(word[1:])

        if action == "L":
            password += (start) // 100 - (start - argum) // 100
        elif action == "R":
            password += (start + argum - 1) // 100 - (start - 1) // 100

        start = (start + (argum if action == "R" else -argum)) % 100

print(password)
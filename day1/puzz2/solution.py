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
            if start < argum:
                pass
            elif start == argum:
                password += 1
            else:
                password += (argum +100) // 100
            start = (start - int(argum)) % 100
        elif action == "R":
            if start + argum < 100:
                pass
            else:
                password += (argum + 100) // 100
            start = (start + int(argum)) % 100
 
print(password)
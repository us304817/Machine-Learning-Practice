# 1. For loop
for i in range(1, 6):
    print(i)

# 2. For loop with step
for i in range(2, 11, 2):
    print(i)

# 3. While loop
i = 1
while i <= 5:
    print(i)
    i += 1

# 4. Break: loop ko stop karta hai
for i in range(1, 6):
    if i == 3:
        break
    print(i)

# 5. Continue: current iteration skip karta hai
for i in range(1, 6):
    if i == 3:
        continue
    print(i)

# 6. Pass: placeholder hai, kuch nahi karta
for i in range(3):
    pass

# 7. Nested loop
for i in range(1, 4):
    for j in range(1, 4):
        print(i, j)
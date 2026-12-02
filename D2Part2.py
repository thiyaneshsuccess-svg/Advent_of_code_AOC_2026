
program = input().strip()

colors = "roygbv"

# Count each colour
count = {}

for c in colors:
    count[c] = program.count(c)

position = 0
total = 0

# Use all instructions
for i in range(len(program)):

    best_color = ""
    best_distance = -1

    # Find the best available colour
    for c in colors:

        if count[c] > 0:

            target = colors.index(c)

            distance = (target - position) % 6

            if distance == 0:
                distance = 6

            if distance > best_distance:
                best_distance = distance
                best_color = c

    # Update robot and available instructions
    total += best_distance
    position = colors.index(best_color)
    count[best_color] -= 1

print(total)

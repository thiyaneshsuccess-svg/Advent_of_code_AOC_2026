
program = input().strip()

colors = "roygbv"
position = 0
total_distance = 0

for instruction in program:
    target = colors.index(instruction)

    distance = (target - position) % 6

    if distance == 0:
        distance = 6

    total_distance += distance
    position = target

print(total_distance)

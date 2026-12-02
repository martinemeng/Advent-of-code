with open("puzzle.txt", "r") as f:
    program = f.read().strip()

colors = "roygbv"

position = 0
total_distance = 0

for instruction in program:
    next_position = colors.index(instruction)
    # starting from r = 6, o = 1, y = 2, g = 3, b = 4, v = 5 
    distance = (next_position - position) % 6

    if distance == 0:
        distance = 6

    total_distance += distance

    position = next_position
print(total_distance)
from collections import Counter

with open("puzzle.txt", "r") as f:
    program = f.read().strip()

colors = "roygbv"

counts = Counter(colors.index(c) for c in program) # keep track of number of colors left

position = 0
total_distance = 0

# Part 1
# for instruction in program:
#     next_position = colors.index(instruction)
#     # starting from r = 6, o = 1, y = 2, g = 3, b = 4, v = 5 
#     distance = (next_position - position) % 6

#     if distance == 0:
#         distance = 6

#     total_distance += distance

#     position = next_position
# print(total_distance)

# Part 2
for _ in range (len(program)):
    for i in range(6):
        candidate = (position - i) % 6
        # counter > 0
        if counts[candidate] > 0:
            counts[candidate] -= 1
            total_distance += 6 - i
            position = candidate
            break

print(total_distance)
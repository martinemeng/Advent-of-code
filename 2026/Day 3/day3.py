with open("map.txt", "r") as f: 
    grid = f.read().strip().splitlines()


rows = len(grid)
cols = len(grid[0])

count = 0

# Part 1
# for r in range(rows):
#     trees = []

#     # num of trees in row
#     for c in range(cols):
#         if grid[r][c] == "#":
#             trees.append(c)

#     # check pair of trees in row
#     for i in range(len(trees)):
#         for j in range(i+1, len(trees)):
#             c1 = trees[i]
#             c2 = trees[j]

#             # distance between trees
#             side = c2 - c1

#             r2 = r + side

#             # if not square
#             if r2 >= rows:
#                 continue

#             # check bottom corners
#             if grid[r2][c1] == "#" and grid[r2][c2] == "#":
#                 count += 1

# print(count)

# Part 2

trees = []
for r in range(rows):
    for c in range(cols):
        if grid[r][c] == "#":
            trees.append((r, c))

tree_set = set(trees)

for (r1, c1) in trees:
    for (r2, c2) in trees: 
        dr = r2 - r1
        dc = c2 - c1

        if not (dc > 0 and dr >=0):
            continue

        r3 = r2 + dc
        c3 = c2 - dr

        r4 = r1 + dc
        c4 = c1 - dr

        if (r3, c3) in tree_set and (r4,c4) in tree_set:
            count += 1

print(count)
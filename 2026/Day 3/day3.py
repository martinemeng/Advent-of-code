with open("map.txt", "r") as f: 
    grid = f.read().strip().splitlines()


rows = len(grid)
cols = len(grid[0])

count = 0

for r in range(rows):
    trees = []

    # num of trees in row
    for c in range(cols):
        if grid[r][c] == "#":
            trees.append(c)

    # check pair of trees in row
    for i in range(len(trees)):
        for j in range(i+1, len(trees)):
            c1 = trees[i]
            c2 = trees[j]

            # distance between trees
            side = c2 - c1

            r2 = r + side

            # if not square
            if r2 >= rows:
                continue

            # check bottom corners
            if grid[r2][c1] == "#" and grid[r2][c2] == "#":
                count += 1

print(count)
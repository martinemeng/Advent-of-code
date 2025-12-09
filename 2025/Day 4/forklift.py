DIRECTIONS = [
        (-1,-1), (-1,0), (-1,1),
        (0,-1),          (0,1),
        (1,-1),   (1,0),  (1,1)
    ]

def load_grid(filename):
    grid = []
    with open(filename, 'r', encoding = 'utf-8') as f:
        for line in f:
            grid.append(list(line.strip()))

    return grid


def count_neighbors(grid, r, c):
    rows = len(grid)
    columns = len(grid[0])
    counter = 0

    for dr, dc in DIRECTIONS:
        nr = r + dr
        nc = c + dc

        if 0 <= nr < rows and 0 <= nc < columns:
            if grid[nr][nc] == '@':
                counter += 1

    return counter

def find_accessible(grid):
    rows = len(grid)
    cols = len(grid[0])
    accessible = []

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] != '@':
                continue

            if count_neighbors(grid, r, c) < 4:
                accessible.append((r, c))

    return accessible


# Part 1
def access_paper_roll(filename):
    grid = load_grid(filename)
    accesible = find_accessible(grid)

    return(len(accesible))


# Part 2
def remove_paper_roll(filename):
    grid = load_grid(filename)
    total_removed = 0

    while True:
        to_remove = find_accessible(grid)

        if not to_remove:
            break
        
        for r, c in to_remove:
            grid[r][c] = '.'
        
        total_removed += len(to_remove)

    return total_removed

    

# Part 1
print("Accessible rolls:", access_paper_roll('paperrolls.txt'))

# Part 2
print("Total removable rolls:", remove_paper_roll('paperrolls.txt'))
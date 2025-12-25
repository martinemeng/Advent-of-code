# Part 1 
def count_fresh_ingredients(filename):
    ranges = []
    available = []

    with open(filename, "r", encoding="utf-8") as f:
        lines = [] 
        for line in f:
            lines.append(line.strip())

    blank = lines.index("")
    range_lines = lines[:blank]
    id_lines = lines[blank + 1:]

    #split the ranges up in start and end
    for line in range_lines:
        start, end = line.split("-")
        ranges.append((int(start), int(end)))

    # every ingredient id of the inventory
    for line in id_lines:
        available.append(int(line))

    fresh_count = 0

    for ingredients in available:
        for start, end in ranges:
            # to be fresh, the id must be within one of the ranges considered fresh
            if start <= ingredients <= end:
                fresh_count += 1
                break

    return fresh_count


# Part 2
def count_fresh_ids(filename):
    fresh = []

    with open(filename, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()

            if line == "":
                break

            start, end = line.split("-")
            # add all ranges as tuples
            fresh.append((int(start), int(end)))

    fresh.sort()

    total = 0
    current_start, current_end = fresh[0]

    for start, end in fresh[1:]:
        if start <= current_end+1:
            # handle overlap
            current_end = max(current_end, end)
        else:
            total += current_end - current_start+1
            current_start, current_end = start, end

    total += current_end - current_start+1

    return total



# Part 1
print("Fresh ingredient IDs in inventory:", count_fresh_ingredients("ingredients.txt"))

# Part 2
print("Fresh ingredient IDs:", count_fresh_ids("ingredients.txt"))

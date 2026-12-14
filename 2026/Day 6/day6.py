from imageio import save


with open("puzzle.txt", "r") as f:
    lines = f.read().strip().splitlines()

# set of lights connected
neighbours = {}

for line in lines:
    parts = line.split("-")          # "5-7,6,2" -> ["5", "7,6,2"]
    light = parts[0]
    others = parts[1].split(",")     

    if light not in neighbours:
        neighbours[light] = set()

    for other in others:
        if other not in neighbours:
            neighbours[other] = set()
        #save the connection on both lights
        neighbours[light].add(other)
        neighbours[other].add(light)

while len(neighbours) > 1:

    # outer ring
    border = []
    for light in neighbours:
        if len(neighbours[light]) < 4:
            border.append(light)

    for light in border:
        for other in neighbours[light]:
            if other not in border:
                neighbours[other].discard(light)

    # remove outer rings
    for light in border:
        del neighbours[light]

# middle
for light in neighbours:
    print(light)
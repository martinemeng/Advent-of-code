from math import prod

# identify the three most common IDs in the list.
# multiply together the three most common IDs and return the result.

results = dict()

with open ("puzzle_input.txt", "r") as f:
    for line in f:
        number = int(line.strip())
        if number in results:
            results[number] += 1
        else:
            results[number] = 1

# top 3
most_common = dict(sorted(results.items(), key=lambda x: x[1], reverse=True)[:3])
print("Product of three most common IDs: " + str(prod(most_common)))

# part 2: three least common IDs
least_common = dict(sorted(results.items(), key=lambda x: x[1])[:3])
print("Product of three least common IDs: " + str(prod(least_common)))
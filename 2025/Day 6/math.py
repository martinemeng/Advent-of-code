def solve_homework(filename):

    lines = []
    with open(filename, 'r', encoding='utf-8') as f:
        for line in f:
            lines.append(line.rstrip("\n"))

    # Pad lines so they are equal in length
    max_len = 0
    for line in lines:
        if len(line) > max_len:
            max_len = len(line)

    padded_lines = []
    for line in lines:
        padded_lines.append(line.ljust(max_len))

    lines = padded_lines

    problems = []
    current = []

    for col in range(max_len):
        column = []
        for line in lines:
            column.append(line[col])

        only_spaces = True
        for ch in column:
            if ch != " ":
                only_spaces = False
                break

        if only_spaces:
            if current:
                problems.append(current)
                current = []
        else:
            current.append(column)

    if current:
        problems.append(current)

    total_sum = 0

    for problem in problems:
        numbers = []
        operator = None

        for row in range(len(lines)):
            chars = []
            for col in range(len(problem)):
                chars.append(problem[col][row])

            value = "".join(chars).strip()

            if value == "+" or value == "*":
                operator = value
            elif value != "":
                numbers.append(int(value))

        if operator == "+":
            total_sum += sum(numbers)
        elif operator == "*":
            result = 1
            for n in numbers:
                result *= n
            total_sum += result

    return total_sum


print("Grand total:", solve_homework("homework.txt"))

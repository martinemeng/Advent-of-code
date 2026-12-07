def press(value,button):
    if button == "oct" : 
        octal_text = oct(value)
        octal_text = octal_text[2:] # remove prefix
        return int(octal_text)

    if button == "bksp":
        return value // 10

    if button.startswith("*"):
        number = int(button[1:]) # remove *, keep only number
        return value * number # multiplication

    if button.startswith("/"):
        number = int(button[1:]) # remove /, keep number
        return value // number #division

    if "->" in button:
        parts = button.split("->")
        old = parts[0]
        new = parts[1]
        text = str(value)
        text = text.replace(old,new) # switch every old value with new value
        return int(text)

    text = str(value) + button
    return int(text)

with open('microwave.txt', 'r') as f:
    microwaves = f.read()

buttons = []
for word in microwaves.split():
    button = word.strip("[]") # remove square brackets
    buttons.append(button)

reachable = set()
reachable.add(0) # start with 0

current = set()
current.add(0)

# part 1: range of 3
# for step in range(3):

while len(current) > 0:
    next_values = set()

    for value in current:
        for button in buttons:
            new_value = press(value,button)

            if new_value > 9999:
                new_value = value # if new value is greater than 9999, keep the old value

            if new_value not in reachable: #only keep unknown numbers
                reachable.add(new_value)    
                next_values.add(new_value)

        current = next_values
            
    # part of part 1 
    # for value in next_values:
    #     reachable.add(value)

    # current = next_values

total = 0

for value in reachable:
    total += value

print(total)

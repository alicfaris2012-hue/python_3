numbers = [12, 45, 6, 72, 21, 8, 94, 57]
maximum = numbers[0]
for number in numbers:
    if number > maximum:
        maximum = number

print("Maximum value in the list is:", maximum)
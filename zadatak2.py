numbers = [12, 45, 6, 72, 21, 8, 94, 57]

even_sum = 0
even_count = 0
odd_sum = 0
odd_count = 0

for  number in numbers:
    if number % 2 == 0:
        even_sum += number
        even_count += 1
    else:
        odd_sum += number
        odd_count += 1

even_average = even_sum / even_count if even_count > 0 else 0
odd_average = odd_sum / odd_count if odd_count > 0 else 0

print("Sum of numbers:", even_sum)
print("count of numbers:", even_count)
print("Average of numbers:", even_average)

print("Sum odd numbers:", odd_sum)
print("Average odd numbers:", odd_average)

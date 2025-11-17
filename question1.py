numbers = [23, 45, 88,11, 89,100]

even_sum = 0
odd_sum = 0

for n in numbers:
    if n%2 == 0:
        even_sum = even_sum + n
    else:
        odd_sum = odd_sum + n

print("even sum:", even_sum)
print("odd sum:", odd_sum)

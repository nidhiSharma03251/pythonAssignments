
n=int(input("Enter a number n(number of terms) : "))
k=int(input("Enter a number k(multiple of...) : "))
result=""
count=1
first_found = False

for i in range(n):
    i = int(input("Enter a number: "))
    if i % k == 0: 
        if not first_found:
            first_found = True
        else:
            result = result + " " + str(i)

print(f"Multiples of {k} are {result}")



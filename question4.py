count=0
while True :
    num = int(input("Enter a positive integer (Enter 0 or negative to stop): "))
    if num<=0 : 
        print(f"Total numbers processed:{count}")
        break

    count+=1
    iteration=0

    while num>9 :
        digit_sum = 0
        temp = num

        while temp!= 0 :
            rem = temp%10
            digit_sum += rem
            temp//=10
        
        num=digit_sum
        iteration+=1

    print(f"Iterations: {iteration}, Final digit: {num}")


# count =0
# while True:
#     n = int(input("Enter a number:"))

#     if n <=0:
#         print(f"game stopped. Total numbera processed: {count}")
#         break
    
#     count += 1
#     iteration = 0

#     while n > 9:
#         temp = n
#         sum = 0

#         while temp != 0:
#             rem = n%10
#             sum += rem
#             temp = rem//10

#         n = sum
#         iteration += 1

#     print(f"Iterations : {iteration}, final number : {n}")
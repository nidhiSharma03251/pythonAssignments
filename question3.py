# n = int(input("Enter number of terms: "))
# count=0
# result=""
# while count<n :
#     val = int(input("Enter a number: "))
    
#     if count%2==0 and val%2==0:
#         result=result+" "+str(val)

#     elif count%2!=0 and val%2!=0:
#         result=result+" "+str(val)  
#     else:
#         count+=1
#         continue
#     count+=1  
# print(result)  

n=int(input("Enter a number n(number of terms) : "))

result=""
station = "even"

for i in range(n):
    i = int(input("Enter a number: "))
    if station=="even" and i % 2 == 0:
        result = result + " " + str(i)
        station = "odd"
    elif station=="odd" and i%2!=0: 
        station = "even"
        result = result + " " + str(i)
    else:
        # if station=="even" :
        #     station = "odd"
        # else:
        #     station = "even"
        continue

print(result)
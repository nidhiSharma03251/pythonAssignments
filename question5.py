n=int(input("enter number of terms : "))
count=1
no_block=1
max_block_length=1
block_length=1

while count<=n :
    num=int(input("enter a number: "))
    if count==1 :
        value=num
    else :
        if num>value :
            block_length +=1
            value=num
        else :
            no_block += 1
            if block_length > max_block_length :
                max_block_length = block_length
            block_length=1
    count+=1
print(f"Max block length is {max_block_length} ")
 


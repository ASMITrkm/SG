'''Prime Numbers in Range (with Optimization)
 Input: start and end number
 Output: All prime numbers in the range
 Bonus: Use for-else and skip even numbers after 2'''

def is_prime(num1,num2):
    for i in range(num1,num2+1):
        ct=0
        for j in range(2,i+1):
            if i%j==0:
                ct+=1
        if ct==1:
            print(i,end=" ")
            
start=int(input("Enter the starting number: "))
end=int(input("Enter the ending number: "))
print(f"Prime numbers between {start} and {end} are: ",end="")
is_prime(start,end)
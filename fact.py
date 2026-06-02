class factEx(Exception):
    pass
try:
    n=int(input("Enter the number: "))
    f=1
    for i in range(1,n+1):
        f=f*i
    print("factorial of ",n," is ",f)
    if n==0:
        raise factEx()

except factEx:
    print("the number is invalid")
    
except ValueError:
    print("Please enter integer")                
        
        
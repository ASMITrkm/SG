'''Fibonacci Series Generator
 Input: number of terms
 Output: Fibonacci sequence using a loop
 Bonus: Print only even Fibonacci numbers'''

def fib(n):
    if n==1 or n==2:
        return 1 
    else:
        return fib(n-1)+fib(n-2)
            
n=int(input("Enter the number of terms for Fibonacci series: "))

for i in range(1,n+1):
    print(fib(i),end=" ")
    
    
        
    
    
            
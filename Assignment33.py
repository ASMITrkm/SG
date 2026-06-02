'''Find GCD and LCM of Two Numbers
 Input: two numbers
 Use loops to find:
o GCD: greatest common divisor
o LCM: least common multiple'''
n=int(input("Enter first number: "))
n1=int(input("Enter second number: "))
gcd=1

if n<n1:
    for i in range(1,n+1):
        if n%i==0 and n1%i==0:
            gcd=i
else:
    for i in range(1,n1+1):
        if n%i==0 and n1%i==0:
            gcd=i
            
lcm=(n*n1)//gcd
print("GCD of",n,"and",n1,"is",gcd)
print("LCM of",n,"and",n1,"is",lcm)

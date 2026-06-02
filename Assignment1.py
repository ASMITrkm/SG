'''nested calculator'''
a=int(input("Enter first number: "))
b=int(input("Enter second number: "))
oprtr=input("Enter operator (+, -, *, /,%,^): ")

if oprtr=='+':
    sum=a+b
    print("Sum is:", sum)
elif oprtr=='-':    
    diff=a-b
    print("Difference is:", diff)
elif oprtr=='*':  
    prod=a*b
    print("Product is:", prod)
elif oprtr=='/':  
    if b!=0:
        quot=a/b
        print("Quotient is:", quot)
    else:
        print("Error: Division by zero")
elif oprtr=='%':  
    if b!=0:
        mod=a%b
        print("Modulus is:", mod)
    else:
        print("Error: Division by zero")      
elif oprtr=='^':  
    power=a**b
    print("Power is:", power)
else:  
    print("Invalid operator")
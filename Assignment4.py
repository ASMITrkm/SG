def triangle(a, b, c):
    if a+b>c and a+c>b and b+c>a:
        if a==b==c:
            print("Equilateral triangle")
        elif a==b or b==c or c==a:
            print("Isosceles triangle")
        else:
            print("Scalene triangle")
            
        if a**2+b**2==c**2 or a**2+c**2==b**2 or b**2+c**2==a**2:
           print("Right angled triangle")         
           
a=int(input("Enter the first side from user")) 
b=int(input("Enter the second side from user")) 
c=int(input("Enter the third side from user"))           

print(triangle(a,b,c))
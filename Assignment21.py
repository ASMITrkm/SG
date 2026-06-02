'''Pascal’s Triangle Generator
 Input: number of rows
 Output: Pascal’s Triangle using nested for loops
 Challenge: Handling spacing and alignment'''

def factorial(n):
    if n==0 or n==1:
        return 1
    else:
        return n*factorial(n-1)
    
def pascal_triangle(n):
    
    for i in range(n):
        for space in range(n-i-1):
            print(" ",end="")
        for j in range(i+1):
            print(factorial(i)//(factorial(j)*factorial(i-j)),end=" ")
        print()
        
        
rows=int(input("Enter the number of rows for Pascal's Triangle: "))
pascal_triangle(rows)



        
                    


            
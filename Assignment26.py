'''Pattern Printing (Advanced)
 Input: number of rows
 Print complex patterns like:
   1
  121
 12321
1234321'''

rows=int(input("Enter the number of rows: "))
for i in range(0,rows):
    for j in range(0,rows-i-1):
        print(" ",end="")
        
    for k in range(0,i+1):
        print(k+1,end="")
    for l in range(i-1,-1,-1):
        print(l+1,end="")
    print()
    
    
        
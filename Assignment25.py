'''Matrix Transposition Without Libraries
 Input: 2D list (matrix)
 Output: Transpose it using nested for loops'''

rows=int(input("Enter the number of rows: "))
cols=int(input("Enter the number of columns: "))
matrix=[]
print("Enter the elements of the matrix:")
for i in range(0,rows):
    row=[]
    for j in range(0,cols):
        ele=int(input("Enter the elements:"))
        row.append(ele)
    matrix.append(row)

print("Original Matrix:")
for i in range(0,rows):
    for j in range(0,cols):
        print(matrix[i][j],end=" ")
    print()
        
print("\nTransposed Matrix:")
for i in range(0,cols):
    for j in range(0,rows):
        print(matrix[j][i],end=" ")
    print()
        
                
        
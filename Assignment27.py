'''Multiplication Table (1 to 10)
 Use nested for loops to print the full multiplication table:
1 2 3 ... 10
2 4 6 ...
...'''

for i in range(1,11):
    for j in range(1,11):
        print(i*j,end='\t')
    print()
    
    
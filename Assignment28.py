'''Find All Pairs in a List That Sum to K
 Input: list of numbers and target sum k
 Output: All pairs that add up to k
 Challenge: Avoid duplicates'''

list=[]
n=int(input("Enter the number of elements in the list: "))
for i in range(n):
    elem=int(input("Enter element: "))
    list.append(elem)
    
k=int(input("Enter the target sum:"))
pairs=set()

for i in range(0,n):
   for j in range(i+1,n):
       if list[i]+list[j]==k:
           pairs.add((list[i],list[j]))
       if list[i]==list[j]:
           print("Duplicate element found:",list[i])
    
for pairs in pairs:
    print(pairs)
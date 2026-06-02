'''Palindrome Checker (Without Slicing)
 Input: a string or number
 Use a for loop to reverse and compare
 Bonus: Ignore case, punctuation'''

ch=input("Enter the choice 1.String 2.Number: ")
if ch=="1":
    str=input("Enter a string: ")
    str=str.lower()
    rev=""
    for i in range(len(str)-1,-1,-1):
        rev=rev+str[i]
        
    if rev==str:
        print("Palindrome")
    else:
        print("Not a palindrome")
        
else:
    n=int(input("Enter a number: "))
    cpy=n
    rev=0
    while n>0:
        rem=n%10
        rev=rev*10+rem
        n=n//10
        
    if rev==cpy:
        print("Palindrome")
    else:
        print("Not a palindrome")        
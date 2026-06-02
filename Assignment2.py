m=float(input("Enter marks: "))

print("Your grade is: ",end="")
if m>=90:
    print("O")
elif m>=80 and m<90:
    print("E")
elif m>=70 and m<80:
    print("A")
else:
    print("F")
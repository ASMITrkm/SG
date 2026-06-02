'''Assignment 7:
Digital Voting System
 Input age and citizenship.
 Determine:
o If eligible to vote
o If eligible to stand for election (age 25+)
o If ineligible, give reason'''

age=int(input("Enter your age:"))
citizenship=input("Enter your citizenship:")

if age>=18 and citizenship=="citizen":
    print("You are eligible to vote.")
    if age>=25:
        print("You are also eligible to stand for election.")
    else:
        print("You are not eligible to stand for election.")
else:
    print("You are not eligible to vote.")
    if age<18:
        print("Reason: You are not old enough.")
    if citizenship!="citizen":
        print("Reason: You are not a citizen.")
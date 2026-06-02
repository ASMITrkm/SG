'''Assignment 8:
Bank ATM Simulation
 Menu with:
o Balance inquiry
o Deposit
o Withdraw (with balance check)
o Exit
 Use nested ifs for options and validations.'''

balance=float(input("Enter your initial balance:"))
while True:                                                                                                                                 
    ch=input("Choose an option: 1. Balance Inquiry 2. Deposit 3. Withdraw 4. Exit: ")
    match ch:
        case "1":
            print("Your balance is:", balance)
        case "2":
            deposit=float(input("Enter the amount to deposit: "))
            balance+=deposit
            print("Your updated balance is:", balance)
        case "3":
            withdraw=float(input("Enter the amount to withdraw: "))
            if withdraw<=balance:
                balance-=withdraw
                print("Your updated balance is:", balance)
            else:
                print("Insufficient funds.")
        case "4":
            print("Exit")
            break
        case _:
            print("Invalid option.")
            
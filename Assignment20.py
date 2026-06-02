'''Custom Tax Calculator
 Input income.
 Apply tax brackets:
o 0–2.5L: No tax
o 2.5L–5L: 5%
o 5L–10L: 20%
o 10L: 30%
 Include cess/surcharge based on income'''

def cal_income(income):
    if (income>=0 and income<=250000):
        tax=0
    elif (income>=250000 and income<=500000):
        tax=0.05*income
    elif (income>=500000 and income<=1000000):
        tax=0.2*income
    else:
        tax=0.3*income+0.1*income
    return tax
        
income=float(input("Enter your income:"))
tax_amount=cal_income(income)               
print("The tax amount is:", tax_amount)


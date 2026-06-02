'''Electricity Bill Calculator
 Input number of units.
 Use slab-based billing:
o 0–100 units: ₹2/unit
o 101–200: ₹3/unit
o 201–400: ₹5/unit
o 400: ₹8/unit + surcharge (₹300)'''

def cal(units):
    if units <= 100:
        return units*2
    elif units <= 200:
        return (100*2)+((units-100)*3)
    elif units <= 400:
        return (100*2)+(100*3)+((units-200)*5)
    else:
        return (100*2)+(100*3)+(200*5)+((units-400)*8)+300
    
units=int(input("Enter the number of units consumed:"))
print("Total Electricity Bill:",cal(units))

    
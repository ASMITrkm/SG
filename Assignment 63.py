def greatest_of_three(a,b,c):
    if a > b:
        if a > c:
            print(f"\n{a} is largest among({a},{b},{c})")
        else:
            print(f"\n{c} is largest among({a},{b},{c})")
    else:
        if b > c:
            print(f"\n{b} is largest among({a},{b},{c})")
        else:
            print(f"\n{c} is largest among({a},{b},{c})")
print(f"Some sample inputs for 'greatest_of_three' function: ")
print()
greatest_of_three(5,29,70)
greatest_of_three(210,7,18)
greatest_of_three(177,80,30)

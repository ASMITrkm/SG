def sum_of_digits(n):
    x = n
    sum = 0
    while x > 0:
        digit = x % 10
        sum += digit
        x //= 10
    return sum
n = int(input("Enter a number: "))
print(f"\nInput number: {n}")
print(f"\nSum of digits of {n} is: {sum_of_digits(n)}")

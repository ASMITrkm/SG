def find_missing_numbers(elements):
    missing = []
    elements_set = set(elements)   # fast lookup
    upper = max(elements)
    lower = 1
    
    for i in range(lower, upper + 1):
        if i not in elements_set:
            missing.append(i)
    
    return missing


print("Enter some numbers: ", end=" ")
elements = input()

numbers = [int(i) for i in elements.split()]
print(f"\nInput List: {numbers}")
print(f"\nMissing numbers from 1 to {max(numbers)}: {find_missing_numbers(numbers)}")
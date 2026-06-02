def reverse_string(s):
    s = s.lower()
    r = ""
    for i in range(len(s) - 1,-1,-1):
        r += s[i]
    return r
s = input("Enter a string: ")
print(f"\nInput string: {s}")
print(f"\nReversed string: {reverse_string(s)}")

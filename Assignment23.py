'''String Compression (Run Length Encoding)
 Input: "aaabbccccd"
 Output: "a3b2c4d1"
 Use a for loop to count repeating characters'''

def string_compression(s):
    compressed=""
    ct=1
    for i in range(1,len(s)):
        if s[i]==s[i-1]:
            ct+=1
        else:
            compressed+=s[i-1]+str(ct)
            ct=1
    compressed+=s[-1]+str(ct)
    return compressed

str_input = input("Enter a string to compress: ")
result = string_compression(str_input)
print(f"Compressed string: {result}")
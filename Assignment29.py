'''Number to Binary/Octal/Hex (Manual Conversion)
 Convert a decimal number to binary using loops (no bin())
 Same for octal and hexadecimal'''

n=int(input("Enter a decimal number: "))
n1=n
n2=n
#binary conversion
bin=0
while n>0:
    rem=n%2
    bin=bin*10+rem
    n=n//2
    
cpy=bin
bin=0
while cpy>0:
    rem=cpy%10
    bin=bin*10+rem
    cpy=cpy//10
    
print("Binary number:",bin)

#octal conversion

octal=0
while n1>0:
    rem=n1%8
    octal=octal*10+rem
    n1=n1//8
    
cpy=octal
octal=0
while cpy>0:
    rem=cpy%10
    octal=octal*10+rem
    cpy=cpy//10
    
print("Octal number:",octal)

#hexadecimal conversion

hexal=""
while n2>0:
    rem=n2%16
    
    if rem==10:
        hexal=hexal+"A"
    elif rem==11:
        hexal=hexal+"B" 
    elif rem==12:
        hexal=hexal+"C"
    elif rem==13:
        hexal=hexal+"D"
    elif rem==14:
        hexal=hexal+"E"
    elif rem==15:
        hexal=hexal+"F"
    else:
        hexal=hexal+str(rem)      
        
    n2=n2//16
    
cpy=hexal
hexal=""
for i in range(len(cpy)-1,-1,-1):
    hexal=hexal+cpy[i]
    
print("Hexadecimal number:",hexal)                  
    
    
    
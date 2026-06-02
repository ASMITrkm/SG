'''Number to Words Converter (0-9999)
 Input an integer from 0 to 9999.
 Convert to words using if-elif-else only (no built-ins or libraries).'''

def number_to_words(num):
    result=""
    if num == 0:
        return "zero"
    
    if num>=1000:#thousands
        t=num//1000
        if t == 1:
            result += "one thousand"
        elif t == 2:
            result += "two thousand"
        elif t == 3:
            result += "three thousand"
        elif t == 4:
            result += "four thousand"
        elif t == 5:
            result += "five thousand"
        elif t == 6:
            result += "six thousand"
        elif t == 7:
            result += "seven thousand"
        elif t == 8:
            result += "eight thousand"
        elif t == 9:
            result += "nine thousand"
        num=num%1000    
    
    if num>=100:#hundreds
        h=num//100
        if h == 1:
            result += " one hundred"
        elif h == 2:
            result += " two hundred"
        elif h == 3:
            result += " three hundred"
        elif h == 4:    
            result += " four hundred"
        elif h == 5:
            result += " five hundred"
        elif h == 6:
            result += " six hundred"
        elif h == 7:
            result += " seven hundred"
        elif h == 8:
            result += " eight hundred"
        elif h == 9:
            result += " nine hundred"
        num=num%100    

    if num>=1 and num<=19:#1-19
        if num == 1:
            result += " one"
        elif num == 2:
            result += " two"
        elif num == 3:
            result += " three"  
        elif num == 4:
            result += " four"
        elif num == 5:
            result += " five"
        elif num == 6:
            result += " six"
        elif num == 7:
            result += " seven"
        elif num == 8:
            result += " eight"
        elif num == 9:
            result += " nine"
        elif num == 10:
            result += " ten"
        elif num == 11:
            result += " eleven"
        elif num == 12:
            result += " twelve"
        elif num == 13:
            result += " thirteen"
        elif num == 14:
            result += " fourteen"
        elif num == 15:
            result += " fifteen"
        elif num == 16:
            result += " sixteen"
        elif num == 17:
            result += " seventeen"
        elif num == 18:
            result += " eighteen"
        elif num == 19:
            result += " nineteen"
        
        
    elif num >= 20:
        t=num//10
        if t == 2:  
            result += " twenty"
        elif t == 3:
            result += " thirty"
        elif t == 4:
            result += " forty"
        elif t == 5:
            result += " fifty"
        elif t == 6:
            result += " sixty"
        elif t == 7:
            result += " seventy"
        elif t == 8:
            result += " eighty"
        elif t == 9:
            result += " ninety"
        
        num=num%10
        if num == 1:
            result += " one"
        elif num == 2:
            result += " two"
        elif num == 3:
            result += " three"
        elif num == 4:
            result += " four"
        elif num == 5:
            result += " five"
        elif num == 6:
            result += " six"
        elif num == 7:
            result += " seven"
        elif num == 8:
            result += " eight"
        elif num == 9:
            result += " nine"
   
    return result
    
    
# Get user input
n = int(input("Enter an integer from 0 to 9999: "))
print(number_to_words(n))
    


    
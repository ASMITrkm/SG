'''Count Frequency of Each Word in a Sentence
 Input: A sentence
 Output: Word → Frequency dictionary
 Use for loop and dictionary, no collections module'''

str=input("Enter a sentence: ")
str=str.lower()
freq={}
for word in str.split():
    if word in freq:
        freq[word]=freq[word]+1
    else:
        freq[word]=1
print(freq)


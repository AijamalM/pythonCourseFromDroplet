word="Hello, this is the word and can you tell me how many characters are now?"

print(len(word))

newsentence=input("Write your sentence: ")

if len(newsentence) > 15:
    print("The text is too big")
else:
    print(newsentence)
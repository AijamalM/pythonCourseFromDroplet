word=input("Word:")
character=input("Character: ")

if character in word:
    print(f"The character {character} is inside of the word {word}")
else:
    print(f"The character {character} is not inside of the word {word}")
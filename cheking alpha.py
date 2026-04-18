ch = input("Enter a character: ")

if ch.isalpha():
    print("It is an alphabet")
else:
    print("It is NOT an alphabet")
    text = input("Enter a word: ")

if text.isalpha():
    print("All characters are alphabets")
else:
    print("Contains non-alphabet characters")
    sentence = input("Enter a sentence: ")

count = 0
for ch in sentence:
    if ch.isalpha():
        count += 1

print("Total alphabets:", count)
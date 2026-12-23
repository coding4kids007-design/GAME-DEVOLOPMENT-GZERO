# 1. Count the occurrence of each alphabet
inputStr = input("Enter the string - ")
charCount = {}

for c in inputStr:
    if c.isalpha():
        if c in charCount:
            charCount[c] += 1
        else:
            charCount[c] = 1

print(charCount)


# 2. Check whether the entered number is a Pangram or not
numberAsString = input("Enter the number - ")

numCount = {
    "1": 0, "2": 0, "3": 0, "4": 0, "5": 0,
    "6": 0, "7": 0, "8": 0, "9": 0, "0": 0
}

for num in numberAsString:
    if num in numCount:
        numCount[num] += 1

pangram = True

for count in numCount.values():
    if count == 0:
        pangram = False

if pangram:
    print("Entered number is a Pangram")
else:
    print("Entered number is not a Pangram")


# 3. Count the occurrence of vowels - Approach 1
inputStr = input("Enter the string - ")

vowels = {
    "a": 0, "e": 0, "i": 0, "o": 0, "u": 0
}

for c in inputStr:
    if c in vowels:
        vowels[c] += 1

print(vowels)


# 4. Count the occurrence of vowels - Approach 2
inputStr = input("Enter the string - ")
vowelsList = ["a", "e", "i", "o", "u"]
vowels = {}

for c in inputStr:
    if c in vowelsList:
        if c in vowels:
            vowels[c] += 1
        else:
            vowels[c] = 1

print(vowels)
import re

with open("sample.txt", "r") as f:
    text = f.read()

word = input("Enter the word to count: ")

matches = re.findall(rf"\b{word}\b", text, re.IGNORECASE)

print(f"The word '{word}' occurs {len(matches)} times in the file.")

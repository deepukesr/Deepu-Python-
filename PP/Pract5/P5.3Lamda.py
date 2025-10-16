# Lambda function
starts_with = lambda string, char: string.startswith(char)

# ---- Main Program ----
text = input("Enter a string: ")
ch = input("Enter a character to check: ")

if starts_with(text, ch):
    print(f"The string '{text}' starts with '{ch}'.")
else:
    print(f"The string '{text}' does not start with '{ch}'.")

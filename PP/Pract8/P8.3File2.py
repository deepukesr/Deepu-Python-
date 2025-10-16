# Read last n lines of a file
n = int(input("Enter number of last lines to read: "))

with open("sample.txt", "r") as f:
    lines = f.readlines()

# Print last n lines
print("Last", n, "lines:")
for line in lines[-n:]:
    print(line, end="")

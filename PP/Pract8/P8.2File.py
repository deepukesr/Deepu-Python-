# with open("sample.txt", "w") as f:
#     f.write("Hello World\nThis is a text file.")

# with open("sample.txt", "r") as f:
#     content = f.read()
# print("Text file content:\n", content)








data = b"Hello Binary World"
with open("sample.bin", "wb") as f:
    f.write(data)

with open("sample.bin", "rb") as f:
    content = f.read()
print("Binary file content:\n", content)

def common(L1, L2):
    for i in L1:
        if i in L2:
            return True
    return False

L1 = [1,2,3,4]
L2 = [1,7,3,4]

print(common(L1,L2))


# # Simple program to check common elements

# list1 = [1, 2, 3]
# list2 = [3, 4, 5]

# # Check using any()
# common = any(item in list2 for item in list1)

# print(common)   # Output: True


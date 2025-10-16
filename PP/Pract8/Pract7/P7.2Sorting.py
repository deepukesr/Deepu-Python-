# Simple dictionary
my_dict = {'apple': 5, 'banana': 2, 'cherry': 8}

# Ascending
print("Ascending:", sorted(my_dict.items(), key=lambda x: x[1]))

# Descending
print("Descending:", sorted(my_dict.items(), key=lambda x: x[1], reverse=True))

import numpy as np

# Create a NumPy array
arr = np.array([10, 20, 30, 40, 50, 60, 70, 80])

print("Original Array:", arr)

# --- Basic Slicing ---
print("Elements from index 2 to 5:", arr[2:6])
print("Every second element:", arr[::2])
print("Reversed Array:", arr[::-1])

# --- Basic Indexing ---
print("Element at index 3:", arr[3])

# --- Advanced Indexing ---
indices = [0, 2, 4, 6]
print("Elements at indices 0, 2, 4, 6:", arr[indices])

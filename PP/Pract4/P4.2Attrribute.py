import numpy as np

# Create a 2D NumPy array
arr = np.array([[1, 2, 3], [4, 5, 6]])

print("Array:\n", arr)

# Analyze array attributes
print("Number of dimensions:", arr.ndim)
print("Shape (rows, columns):", arr.shape)
print("Total number of elements:", arr.size)
print("Data type of elements:", arr.dtype)
print("Size of each element (in bytes):", arr.itemsize)
print("Total memory used (in bytes):", arr.nbytes)

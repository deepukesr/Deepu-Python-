import time

start_time = time.time()   # Record start time

# Example task: sum of first 1 million numbers
total = 0
for i in range(1, 1000001):
    total += i

end_time = time.time()     # Record end time

print("Sum:", total)
print("Program execution time:", end_time - start_time, "seconds")



import time

start = time.time()

# Example task: sum of first 1 million numbers
total = sum(range(1, 1000001))

end = time.time()

print("Sum:", total)
print("Execution time:", end - start, "seconds")

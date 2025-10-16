import numpy as np

#orignal arr 
arr = np.array([10,20,30])

#aliasing both names refers to the same array

print("original arr: ",arr)

alias_arr = arr
alias_arr[0] = 99

print("after aliasing: ")
print("arr: ",arr)
print("Alais_arr: ",alias_arr)


copy_arr = np.copy(arr)
copy_arr[1] = 77

print("\nafter copying: ")
print("arr: ",arr)
print("Copy_arr: ",copy_arr)
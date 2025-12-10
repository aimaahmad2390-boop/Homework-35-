import numpy as np

# Creating a NumPy Array

arr = np.array([10, 20, 30, 40, 50])
print("Original Array:", arr)

# Array Operations

# 1. Length of array
print("\nLength of Array:", len(arr))

# 2. Maximum value
print("Maximum Value:", np.max(arr))

# 3. Minimum value
print("Minimum Value:", np.min(arr))

# 4. Sum of all elements
print("Sum of Elements:", np.sum(arr))

# 5. Mean (average)
print("Mean of Array:", np.mean(arr))

# 6. Reshaping (1D to 2D)
reshaped = arr.reshape(1, 5)
print("\nReshaped Array (1 x 5):")
print(reshaped)

# 7. Sorting the array
sorted_arr = np.sort(arr)
print("\nSorted Array:", sorted_arr)

# 8. Adding a number to all elements
print("Array + 5:", arr + 5)

# 9. Multiplying all elements
print("Array * 2:", arr * 2)

# 10. Square of each element
print("Square of Elements:", arr ** 2)

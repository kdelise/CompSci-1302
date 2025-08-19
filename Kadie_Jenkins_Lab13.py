import numpy as np

array = np.zeros((4, 6))
print("Step 1")
print(array)

print("\nStep 2")
print("Shape:", array.shape)
print("Size:", array.size)

array = np.insert(array, 2, [7]*6, axis=0)
print("\nStep 3")
print(array)

array = np.insert(array, 0, [2]*array.shape[0], axis=1)
print("\nStep 4")
print(array)

array = np.sort(array, axis=1)
print("\nStep 5")
print(array)

array = np.resize(array, (7, 5))
print("\nStep 6")
print(array)

flattened_array = array.flatten(order='F')
print("\nStep 7")
print(flattened_array)

ones_array = np.ones(35)
result_array = flattened_array + ones_array
print("\nStep 8")
print(result_array)

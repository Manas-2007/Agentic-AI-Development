import numpy as np

vector=np.array([45,23,98,77,6,90,6,4,76])
print(vector)

# Filtering
filtered_vector=vector[vector>50]
print(filtered_vector)

# Another approach is By Using MASK
mask=vector<30
print(mask)
print("Number less than 30 :",vector[mask])

# Fancy Indexing and np.where() method
indices=[0,1,2,3]
result=vector[indices]
print(result)


prices = np.array([120, 450, 90, 780, 230, 560, 40])
resultant_array=np.where(prices>=200,"High","Low")
print(resultant_array)

# Combining the arrays
arr1=np.array([1,2,3,4])
arr2=np.array([5,6,7,8])
combined_Array=np.concatenate((arr1,arr2))
Sum=arr1+arr2

print("Combined Array :",combined_Array)
print("Sum of the Both arrays :",Sum)
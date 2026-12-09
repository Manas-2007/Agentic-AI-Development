import numpy as np

# Copy Method (Separate array object + separate data)
original=np.array([5,34,3,4,5])
new=original.copy()
original[0]=1000

print("========COPY METHOD======")
print("Original :",original)
print("New : ",new)
print(new is original)

# View Method (Separate array object + shared underlying data
original2=np.array([1,2,3,4,5])
new2=original2.view()
original2[0]=10000

print("\n========VIEW METHOD======")
print("Original :",original2)
print("New : ",new2)
print(new2 is original2)

# Normal Assignment (Both variables refer to the exact same array object
original3=np.array([1,2,3,4,5])
new3=original3
original3[0]=99999

print("\n========NORMAL METHOD======")
print("Original :",original3)
print("New : ",new3)
print(new3 is original3)


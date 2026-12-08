import numpy as np

arr1=np.array([1,2,3])
arr2=np.array([5,6,7])
arr3=np.array([[1,2,3],
               [4,5,6]])
arr4=np.array([[45],[56]])

combined_Array=np.concatenate((arr1,arr2))
print(combined_Array)

# .vstack() : Insertion of Rows in the array
result=np.vstack((arr1,arr2))
result2=np.vstack((arr2,arr3))
print(result2)

# .hstack(): Insertion of Columns in the array
result3=np.hstack((arr3,arr4))
print(result3)

print("==================DELETION OF THE DATA==================")
print("---1D----")
vector=np.array([1,2,3,4,5])
result=np.delete(vector,2)

print("Original Vector :",vector)
print("Resultant Vector :",result)

print("\n----2D-----")
matrix=np.array([[1,2,3,4],
                 [45,32,44,88],
                 [8,45,2,3],
                 [43,56,4,33]])

result_row=np.delete(matrix,2,axis=0)
result_column=np.delete(matrix,1,axis=1)
print("Original Matrix :\n",matrix)
print("After Deleting Row :\n",result_row)
print("AFter Deleting Column :\n",result_column)

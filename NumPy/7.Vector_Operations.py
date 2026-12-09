import numpy as np

vector1=np.array([1,2,3,4,5])
vector2=np.array([6,7,8,9,5])

# Vector addition
addition=vector1 + vector2
print("Addition of Two Vectors :",addition)

# Vector Multiplication (Normal Multiplication)
multiplication=vector1 * vector2
print("Multiplication of Two Vectors :",multiplication)

# Actual Matrix Multiplication
a=np.array([[1,2,3],[4,5,6],[5,4,4]])       #(3,3)
b=np.array([[4,5],[4,5],[4,5]])               #(3,2)
result=a @ b                            # --> (3,2)
print("Matrix Multiplication :\n",result)

# Dot Product 
dot_result=np.dot(vector1,vector2)
print("Dot Product of Two Vectors :",dot_result)

# Vectorization method (accept python methods as arguments & adopt itself   )
restaurent_list=np.array([" biryani   "," Chicken ","   Potato","brinjal "])
print("\n=====VECTORIZATION WAY======")
print("Original :",restaurent_list)

vectorized_method=np.vectorize(str.upper)
print(vectorized_method(restaurent_list))

vectorized_method_2=np.vectorize(lambda x:x.strip().upper())
result=vectorized_method_2(restaurent_list)
print("Cleaned Restaurent List :",result)
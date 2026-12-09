import numpy as np

# To generate same sequence again (Reproducable)
np.random.seed(42)

restaurants = np.array([
    "Biryani",
    "Pizza",
    "Burger",
    "Chinese",
    "Chai",
    "Pasta"
])

# Randomly select 3 dishes
i=1
while(i<10):
    random_pick=np.random.choice(restaurants,size=2)
    print(random_pick)
    i+=1

# Repetation of random selection NOT allowed (replace=False)
random_list=np.random.choice(restaurants,size=3,replace=False)
print("\nRepetation NOT Allowed")
print(random_list)

# Random 1D vector
vector=np.random.randint(1,10,size=5)
print("\n====RANDOM ELEMENT VECTOR=====\n",vector)

# Random 2D Matrix
matrix=np.random.randint(1,10,size=(4,4))
print("\n===RANDAM MATRIX=====\n",matrix)
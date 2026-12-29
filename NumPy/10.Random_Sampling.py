import numpy as np

products = np.array([
    "Laptop", "Mouse", "Keyboard",
    "Monitor", "Headphones"
])

prices = np.array([55000, 500, 1500, 12000, 2500])

sort_index=np.argsort(prices)

for i in sort_index:
    print(products[i]," :   ",prices[i])
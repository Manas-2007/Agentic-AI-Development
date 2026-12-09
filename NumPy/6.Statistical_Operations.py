import numpy as np

# Data structure: [restaurant_id, 2021, 2022, 2023, 2024]
sales_data = np.array([
    [1, 150000, 180000, 220000, 250000],  # Paradise Biryani
    [2, 120000, 140000, 160000, 190000],  # Beijing Bites
    [3, 200000, 230000, 260000, 300000],  # Pizza Hub
    [4, 180000, 210000, 240000, 270000],  # Burger Point
    [5, 160000, 185000, 205000, 230000]   # Chai Point
])

print("====ORIGINAL DATASET=====")
print(sales_data)

# Calculating total sales YEAR WISE
print("Total Sales across all Years :",np.sum(sales_data,axis=0))
print("Total Sales across all Years :",np.sum(sales_data[:,1:],axis=0))

# Minimum sales per dish
min_sales=np.min(sales_data[:,1:],axis=1)
print("Min Sales Per Dish :",min_sales)

# Maximum sales per Year
max_sales_per_year=np.max(sales_data[:,1:],axis=0)
print("Maximum Sales per year :",max_sales_per_year)

# average sales per restaurent
average=np.mean(sales_data[:,1:],axis=1)
print("Average Sales per restaurent :",average)

# Cumulative Sum per restaurent
cumulative_sum=np.cumsum(sales_data[:,1:],axis=1)
print("Cumulative Sum :\n",cumulative_sum)
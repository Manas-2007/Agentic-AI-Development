# Normal Approach 
numbers=[1,2,3,4,5]
squares=[]

for number in numbers:
    squares.append(number**2)

print(squares)

# with List Comprehension
square_list=[i**2 for i in range(1,6)]
print(square_list)

# Only Printing the even number using List Comprehension (if-statement)
even_list=[i for i in range(1,10) if(i%2==0)]
print(even_list)

# if-else statement using list comprehension
even_odd=["Even" if i%2==0 else "Odd" for i in range(1,10)]
print(even_odd)

# Stock Prices Test
prices = [100, 120, 90, 150, 80, 200, 175, 110]
list_1=[price**2 for price in prices]
list_2=[price for price in prices if(price>100)]
list_3=["Profit Potential" if price>100 else "Low Price" for price in prices]
print(list_1)
print(list_2)
print(list_3)

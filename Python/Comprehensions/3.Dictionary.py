# Normal Approach
data=[1,2,3,4,5,6,7]
square_dict={}

for number in data:
    square_dict[number]=number**2

print(square_dict)

# Using Dict Comprehensions
square_dic2={number:number**2 for number in data}
print(square_dic2)

# if-statement
prices=[100,345,34,667,90,343]
even_odd={price:"Even" if(price%2==0) else "Odd" for price in prices }
print(even_odd)
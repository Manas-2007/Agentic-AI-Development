# Explicit Data Type Conversion (TYPE CASTING - FORCING TO CHANGE DATA TYPE) using type()....
data = ""
data2 = "Manas"

result = bool(data)
result2 = bool(data2)

print(type(result),result)          # Empty string returns FALSE 
print(type(result2),result2)        # Non-Empty String contains TRUE

# Complex Data type
number = 45
name = "5+6j"

complex_number = complex(number)
complex_num_string = complex(name)
complex_print = complex(2,-3)

print(type(complex_number),complex_number)
print(type(complex_num_string),complex_num_string)
print(type(complex_print),complex_print)

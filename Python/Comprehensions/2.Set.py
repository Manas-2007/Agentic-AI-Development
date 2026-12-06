# normal appraoch
sets={1,2,3,4}
print(sets)

squared_set=set()
for number in sets:
    squared_set.add(number**2)

print(squared_set)

# Set comprehension (Duplicates are rejected)
square={i**2 for i in sets}
even_odd={"Even" if(i%2==0) else "Odd" for i in sets}

print(square)
print(even_odd)
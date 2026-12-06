data={100,200,300,400,500}

# Direct printing entire list (use loop)
for x in data:
    print(x,end=" ")

# To print iterables one by one (Use Iterator)
sequence=iter(data)
print("\n")
print(next(sequence))
print(next(sequence))
print(next(sequence))
print(next(sequence))
print(next(sequence))

print("Data Type of Original Iterable data :",type(data))
print("Data Type of given Iterator :",type(sequence))
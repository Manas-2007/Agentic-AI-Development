info={
    "Id":101,
    "Name":"Manas Patidar",
    "Roll":"BTIR25O1029",
    "IsPass":True,
    "Subjects":{
        "Maths":56,
        "Science":100,
        "Hindi":52,
        "Grades":['C','A','C']
    }
}

print(info)
print(info["Subjects"])
print(info["Subjects"]["Grades"])
print(info["Subjects"]["Grades"][1])

# .keys() method (print all the keys)
print("\nTesting .keys() Method : ")
print(info.keys())

# .values() method (print values)
print("\nTesting .values() method : ")
print(info.values())

# .items() method (print key,value pairs)
print("\nTesting .items() Method : ")
print(info.items())
for key,value in info.items():
    print(key,":",value)

# .update() method (insert key-values pairs in the dictionary)
print("\nTesting the update() method : ")
print("Original Dict :",info)
info.update({"City":"Khargone","CGPA":9})
info["Surname"]="Patidar"
print("New Dict :",info,"Length : ",len(info))

# .clear(): Empty the Dictionary
info.clear()
print(info,"Length : ",len(info))

# .pop(key) : used to remove a specific key-value pair
my_dict={
    "Id":101,
    "Name":"Shubham Sharma",
    "Branch":"AIR",
    "Marks":89
}
print("Original Dict :",my_dict)
popped_dict=my_dict.pop("Id")
print(popped_dict)
print("Remaining Key-pairs :",my_dict)

# .popitem() : Remove key-pairs from last of the data structure
random_pop=my_dict.popitem()
print(random_pop)
print(my_dict)



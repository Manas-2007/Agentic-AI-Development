import pandas as pd

print("=================FEATURE ADDITION (COLUMN)=================")

data1={
    "S.No.":[1,2,3,4,5],
    "Names":["Pushkar","Mitali","Manas","Manaswi","Pooja"],
    "Gender":["M","F","M","F","F"]
}

data2={
    "City":["Khargone","Indore","Jabalpur","Khargone","Mumbai"],
    "Domain":["S/W","H/W","S/W","S/W","S/W"]
}

data3={
    "Age":[16,21,19,21,45]
}

dataset1=pd.DataFrame(data1)
dataset2=pd.DataFrame(data2)
dataset3=pd.DataFrame(data3)

print("Dataset 1:\n",dataset1,"\n\nDataset 2:\n",dataset2,"\n\nDataset 3:\n",dataset3)

# Combining Two datasets Columnwise (Feature Addition)
joined_dataset=dataset1.join(dataset2).join(dataset3)
print("\nJoined Dataset :\n",joined_dataset)


print("\n\n===========DATA ADDITION (ROW)=======================")

data1={
    "ID":[101,102,103],
    "Name":["Manas","Priya","Pushkar"],
    "Age":[17,43,19],
    "Profession":["AI Engineer","Robotics Engineer","MBBS Doctor"]
}

new_data={
    "ID":[104,105],
    "Name":["Mitali","Soniya"],
    "Age":[45,22],
    "Profession":["Software Engineer","IAS Officer"]
}

newdata2={
    "ID":[106],
    "Name":["Shubham"],
    "Age":[45],
    "Profession":["MBBS Doctor"]
}

main_data=pd.DataFrame(data1)
new_Data1=pd.DataFrame(new_data)
new_Data2=pd.DataFrame(newdata2)

print("Original Dataset (MAIN) :\n",main_data)
print("\nFinal Reported Dataset :")
concated_data=pd.concat([main_data,new_Data1,new_Data2])
print(concated_data)


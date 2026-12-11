import pandas as pd

data = pd.DataFrame({
    "Name": [
        "Manas", "Mayank", "Pari", "Rahul", "Aarav",
        "Priya", "Rohan", "Sneha", "Karan", "Ananya"
    ],
    "Course": [
        "AI", "CSE", "ECE", "AI", "CSE",
        "ECE", "AI", "CSE", "ECE", "AI"
    ],
    "Age": [19, 20, 19, 21, 20, 19, 22, 20, 21, 19],
    "City": [
        "Gwalior", "Delhi", "Indore", "Bhopal", "Gwalior",
        "Mumbai", "Delhi", "Indore", "Bhopal", "Mumbai"
    ],
    "Marks": [88, 76, 92, 65, 81, 74, 95, 69, 84, 90],
    "Attendance": [92, 85, 96, 72, 88, 80, 98, 75, 89, 94]
}, index=[
    "S101", "S102", "S103", "S104", "S105",
    "S106", "S107", "S108", "S109", "S110"
])

print("Original Data :\n",data)


# Slicing by row
print("\nSlicing By Row")
print(data[:6])

print("\n")

print(data[:4:2])
print("\n\n")


# For slicing Row two methods : (loc(), iloc())
print("\nColumn slicing")

# loc[[row_labels],[column_labels]] : selects data based on labels
print(data.loc["S103","Name"])

print("\n")

print(data.loc[["S101","S102"],["Age","Name"]])

# iloc[row_index,column_index] : selects data based on indexes
print("\n\n",data.iloc[1,2])
print(data.iloc[2:4,:4])

# Iteration over dataframe : (Display the name of the all columns)
print("\nDisplaying Keys of dataframe")
for keys in data:
    print(keys)


# Basic Operations
Shape=data.shape
print("Shape of the Above Dataset :",Shape)

Size=data.size
print("Total Elements in Above Dataset :",Size)

dimension=data.ndim
print("Dimension of the Dataset :",dimension)

data_type=data.dtypes
print("Data type :\n",data_type)

transpose=data.T
print("Original Data :\n",data)
print("Shape of the Original Dataset :",data.shape)

print("\nTransposed Data :\n",transpose,"\nShape of Transposed  data :",transpose.shape)

head_result=data.head()
tail_result=data.tail()

print("\nTop 5 Data :\n",head_result)
print("\nLast 5 Data :\n",tail_result)

# .index property : display all the indexes of the dataset
print("Index List :",data.index)
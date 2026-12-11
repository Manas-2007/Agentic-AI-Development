import pandas as pd
import numpy as np

data=[10,20,30,40,np.nan]

# Creating a series
dataset=pd.Series(data,index=["S1","S2","S3","S4","S5"],name="Values")

print("Series :\n",dataset)
print("Shape of the series :",dataset.shape)
print("Dimension of the series :",dataset.ndim)
print("Size of the series :",dataset.size)
print("Name of the Series :",dataset.name)
print("Index of the Series :",dataset.index)
print("Top 2 Entries :\n",dataset.head(2))
print("Last 3 Entries :\n",dataset.tail(3))
print("\n")

# Show the information about the dataset
dataset.info()

# .hasnans() : return True if series contains NaN values
print("Is Dataset has NaN values :",dataset.hasnans)


# Accessing the elements of the series
print("\n")
print(dataset["S1"])
print(dataset[["S1","S2","S3"]])

# Merging with actual data
data1={
    "Names":["Pushkar","Mitali","Manas","Manaswi","Pooja"],
    "Gender":["M","F","M","F","F"]
}
data1=pd.DataFrame(data1,index=["S1","S2","S3","S4","S5"])

print("\n======ORIGINAL DATASET=========")
print(data1)

combined_result=data1.join(dataset)
print("\n=====COMBINED RESULT WITH SERIES======")
print(combined_result)


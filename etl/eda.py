import pandas as pd
df = pd.read_csv("data/raw/dataset.csv")

print("=======HEAD OF THE DATASET=======")
print(df.head())

print("\n=======DATASET INFO=======")
print(df.info())

print("\n=======DESCRIBE=======") 
print(df.describe(include='all'))

print("\n=======COLUMNS & DTYPES=======")
print(df.dtypes)

print("\n=======COLUMN NAMES=======")
print(df.columns.tolist())

print("======== PRIMARY KEY ========")
print("Total rows:",len(df))
print("Total Unique rows:",df['ID'].nunique())
print("Is ID Unique? :", len(df) == df['ID'].nunique())

print("======== MISSING VALUES ========")
print("Count:", df['Time_taken (min)'].isnull())
import pandas as pd
data={
    "Name":["Rohan","Harshita","Tanay","Chitra","Chitra"],
    "Marks":[78,65,None,85,85],
    "Attendance":[72,56,42,None,None]
}
df=pd.DataFrame(data)
print(df)
print(df.isnull().sum())
df["Marks"]=df["Marks"].fillna(df["Marks"].mean())
print(df)
print(df.isnull().sum())

print(df.duplicated())
df=df.drop_duplicates()

category_reports=df.groupby("Catogory").agg()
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

# category_reports=df.groupby("Catogory").agg()

student=pd.DataFrame({
    "Rno":[101,102,103],
    "Name":["Ashish","Charu","Dev"]
})
marks=pd.DataFrame({
    "Rno":[101,102,103],
    "NT":[90,86,83]
})
result=pd.merge(student,marks,on="Rno")
print(result)
result=pd.merge(student,marks,on="Rno",how="left")
print(result)

sensor_data=pd.DataFrame({
    "Data":[
        "2026-12-01 09:00","2026-12-01 10:00","2026-12-01 11:00",
        "2026-12-02 09:00","2026-12-02 10:00"
    ],
    "Temp":[32,33,30,28,31]
})
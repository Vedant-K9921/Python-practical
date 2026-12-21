import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

crashes=sns.load_dataset('car_crashes')
print(crashes.head(5))

total_a = crashes['total'].to_numpy()
print(total_a)

ach_series=pd.Series(crashes["alcohol"])
print(ach_series.head(5),"\n")

missing_not_distracted=crashes['not_distracted'].isna().sum()
mean_not_dis=crashes['not_distracted'].mean()

crashes['not_distracted']=crashes['not_distracted'].fillna(mean_not_dis)
print(mean_not_dis)
print(missing_not_distracted)

median_speeding=crashes['speeding'].median()
high_speed=crashes[crashes['speeding']>median_speeding]

print(high_speed.head(5))

plt.figure(figsize=(8,6))
plt.scatter(crashes["alcohol"],crashes["speeding"])
plt.xlabel("Alcohol related")
plt.ylabel("Speeding Rate")
plt.title("Scatter Plotter")
plt.grid(True)
plt.show()
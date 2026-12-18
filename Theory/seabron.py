import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

tips=sns.load_dataset('tips')

total_bill_np=tips['total_bill']
print(total_bill_np)

missing_total_bill=tips['total_bill'].isna().sum()
missing_tip=tips['tip'].isna().sum()
print(missing_total_bill)
print(missing_tip)

median_tip=tips['tip'].median()
tips['tip']=tips['tip'].fillna(median_tip)

print(median_tip)

tips['tip_percent']=(tips['tip']/tips['total_bill'])*100
tips['tip_rank']=tips['tip_percent'].rank(ascending=False)

print(tips['tip_rank'])

plt.figure(figsize=(8,6))
plt.scatter(tips['total_bill'], tips['tip'])

plt.xlabel('Total Bill ($)')

plt.ylabel('Tip ($)')

plt.title('Scatter Plot: Total Bill vs Tip')

plt.grid(True)

plt.show()
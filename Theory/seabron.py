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
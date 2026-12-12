import numpy as np
consump= np.array([
    [2.1,1.8,1.5,2.8],
    [3.6,4.5,4.3,4.9],
    [6.9,9.6,6.6,6.7]
])
peak=np.max(consump)
peak_hour=np.argmax(consump)

print("pear consumption : ",peak)
print("pear hour consumption : ",peak_hour)

print("Average Consumption : ",np.mean(consump))
print("Variation : ",np.std(consump))
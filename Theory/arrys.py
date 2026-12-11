import numpy as np
matrix = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

# Overall mean (all elements)
print(np.mean(matrix))          # Output: 3.5

# Column-wise mean
print(np.mean(matrix, axis=0))  # Output: [2.5 3.5 4.5]

# Row-wise mean
print(np.mean(matrix, axis=1))  # Output: [2. 5.]

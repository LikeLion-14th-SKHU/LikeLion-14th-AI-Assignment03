import numpy as np

arr = np.zeros((7, 7), dtype=int)

for i in range(7):
    for j in range(7):
        if (i + j) % 2 == 1:
            arr[i, j] = 1

for row in arr:
    for col in row:
        print(col, end=" ")
    print()
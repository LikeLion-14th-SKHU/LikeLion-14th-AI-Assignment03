#2.
import numpy as np
arr = np.zeros((7,7), dtype=int)

arr[0:7:2, 1:7:2] = 1
arr[1:7:2, 0:7:2] = 1

for row in range(0, 7, 1):
    for col in range(0,7, 1):
        print(arr[row, col], end=" ")
    print()
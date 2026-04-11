#0408 과제_ 문제2
#numpy.array를 이용하여 다음과 같은 패턴을 출력하시오(단, 출력 시 지난 시간에 배운 반복문을 사용하여 출력한다)

import numpy as np
arr = np.zeros((7,7), dtype = int)
arr[::2, 1::2] = 1
arr[1::2, ::2] = 1
for row in range(7):
    for col in range(7):
        print(arr[row, col], end = " ")
    print()
#0406 과제

#1. 데이터 준비
scores = [85, 92, 55, 78, 40, 96, 75]

#2. 통계 계산
s_len = len(scores)
print(s_len)
print(max(scores))
print(min(scores))
print(sum(scores)/s_len)

#3. 등급출력
for score in scores :
    if score >= 90:
        grade = 'A'
    elif score >= 80:
        grade = 'B'
    elif score >= 70:
        grade = 'C'
    elif score >= 60:
        grade = 'D'
    else:
        grade = 'F'
    print(f"점수: {score} -> {grade}학점")

#4. 정렬, 슬라이싱
scores.sort(reverse = True)
print(scores[:3])



#0408 과제_ 문제 1
import numpy as np
arr = np.full((3,4,5), 3)
print(arr)

#0408 과제_ 문제2
import numpy as np
arr = np.zeros((7,7), dtype = int)
arr[::2, 1::2] = 1
arr[1::2, ::2] = 1
for row in range(7):
    for col in range(7):
        print(arr[row, col], end = " ")
    print()
#numpy실습-2
import numpy as np #라이브러리 numpy를 np라는 이름으로 불러오기
arr = np.zeros((7, 7), dtype=int) #7x7 배열을 생성 -> 모든 값을 0으로 초기화(정수형으로)

#start : end : step (슬라이싱의 기본 구조 -> 밑에서 실현함)
arr[::2, 1::2] = 1 #짝수행 홀수열 위치에 1 채우기
arr[1::2, ::2] = 1 #홀수행 짝수행 위치에 0 채우기


for row in range(7): #행 인덱스 반복하기
    for col in range(7): #열 인덱스 반복하기
        print(arr[row, col], end=" ") #각 원소들을 공백으로 구분 -> 출력
    print()
    
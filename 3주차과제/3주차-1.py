#1. 데이터 준비
scores = [85,92,55,78,40,96,75] #점수 리스트 만들기


#2. 통계 계산
print(f"총 학생수 : {len(scores)}명") #점수 리스트의 길이로 학생수 출력하기
print(f"최고점 : {max(scores)}점") #최대값 함수 MAX 이용해서 최고점 출력하기
print(f"최저점 : {min(scores)}점") #최소값 함수 MIN 이용해서 최저점 출력하기
print(f"평균 : {sum(scores) / len(scores):.1f}점") #평균을 구하고 소수점 첫째자리까지 출력하기


#3. 등급 출력
scores = [85,92,55,78,40,96,75] #점수 리스트 만들기
for score in scores: #리스트의 각 점수를 반복하기 위해 반복문 생성
    if score >= 90: 
        grade = "A" #90점 이상이면 A학점 출력
    elif score < 90 and score >=80:
        grade = "B" #80점 이상 90점 미만이면 B학점 출력
    elif score < 80 and score >=70:
        grade = "C" #70점 이상 80점 미만이면 C학점 출력
    elif score < 70 and score >=60:
        grade = "D" #60점 이상 70점 미만이면 D학점 출력
    else:
        grade = "F" #그 이외는 F학점 출력

    print(f"점수: {score} -> {grade}학점")



#4.정렬, 슬라이싱
scores.sort(reverse=True) #점수 리스트를 내림자순으로 정렬하기

top3 = scores[:3] #상위 3개 값만 슬라이상하기 -> top3에 저장

print(f"상위 3개 : {top3}")
scores = [85, 92, 55, 78, 40, 96, 73] # 성적이 담긴 리스트 

all_students = len(scores) # 총 학생 수
max_score = max(scores) # 최댓값
min_score = min(scores) # 최솟값
avg_score = sum(scores) / len(scores) # 평균값

print(f"총 학생 수: {all_students}명") 
print(f"최고점: {max_score}점")
print(f"최저점: {min_score}점")
print(f"평균: {avg_score:.1f}점") # .1f를 통해 평균값의 소숫점 한 자리까지만 출력 설정

for score in scores: # 반복문과 조건문을 통해, 리스트(scores)에서 점수를 하나씩 꺼내 score라는 변수에 저장
    if score >= 90:
        grade = "A"
    elif score >= 80:
        grade = "B"
    elif score >= 70:
        grade = "C"
    elif score >= 60:
        grade = "D"
    else:
        grade = "F"
        
    print(f"점수: {score} --> {grade}학점")
    

scores.sort(reverse = True) # 점수를 큰 순서대로 정렬
top_3_scores = scores[:3] # 슬라이싱을 사용해 앞(0부터) 3개의 점수만 선정
print(f"상위 3개 점수: {top_3_scores}")
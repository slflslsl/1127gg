# [파이썬 퀴즈11 - 딕셔너리/세트]

# 문제1)
# 영어 문장을 입력 받아서 각 알파벳이 몇 번 나오는지 딕셔너리로 세고
# 많이 나온 순서대로 상위 3개를 출력하세요. (공백, 문장부호 제외 / 소문자로 통일)
# 테스트 문장
# Better late than never, but never late is better.
# e 10, t 8, r 4
wonmoon = input("Better late than never, but never late is better. 이것을 입력하세요 : ").lower()

count = {}

for alphabet in wonmoon:
    if alphabet.isalpha():
        count[alphabet] = count.get(alphabet, 0) + 1
print(f'알파벳 개수 : {count}')

result = sorted(count.items(), key=lambda x: x[1], reverse=True)[:3]

print(', '.join(f'{key} {value}' for key, value in result))



# # 문제2)
# maria = {'korean': 94, 'english': 91, 'mathematics': 89, 'science': 83}
# # # - 평균 점수를 출력하세요.
# # # - 90점 이상인 과목만 딕셔너리 표현식으로 만들어 출력하세요.




# 문제3)
# 두 사람의 관심사를 각각 콤마로 입력 받아서
# - 공통 관심사
# - 전체 관심사(중복 없이, 가나다 순 정렬)
# 를 출력하세요.
# hobby1 = '등산, 사진, 등산, 캠핑'
# hobby2 = '캠핑, 낚시, 사진, 캠핑'




# 문제4)
# 간단한 영단어장
# words = {'apple': '사과', 'banana': '바나나', 'cherry': '체리'}
# 영단어를 입력하면 뜻을 출력하고, 없는 단어면 뜻을 입력 받아 단어장에 추가하세요.
# 'q' 입력 시 종료하고 전체 단어장을 출력합니다.

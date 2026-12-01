# [파이썬 퀴즈11 - 딕셔너리/세트]

# 문제1)
# 영어 문장을 입력 받아서 각 알파벳이 몇 번 나오는지 딕셔너리로 세고
# 많이 나온 순서대로 상위 3개를 출력하세요. (공백, 문장부호 제외 / 소문자로 통일)
# 테스트 문장
# Better late than never, but never late is better.
# e 10, t 8, r 4


# sentence = input("Better late than never, but never late is better. 를 입력하세요 (.까지)").lower()
# print(sentence)
# count = {}

# for ch in sentence:
#     if ch.isalpha():
#         count[ch] = count.get(ch, 0) + 1
# print(count)

# top_3 = sorted(count.items(), key=lambda x: x[1], reverse=True)[:3]
# print(', '.join(f'{ch} {n}' for ch, n in top_3))

# # 문제2)
# maria = {'korean': 94, 'english': 91, 'mathematics': 89, 'science': 83}
# # # - 평균 점수를 출력하세요.
# # # - 90점 이상인 과목만 딕셔너리 표현식으로 만들어 출력하세요.

# avg = sum(maria.values()) / len(maria.values())
# print(f'평균 점수: {avg}')

# high_score = {key: value for key, value in maria.items() if value >= 90}
# print(f'90점 이상인 과목 : {high_score}')

# 문제3)
# 두 사람의 관심사를 각각 콤마로 입력 받아서
# - 공통 관심사
# - 전체 관심사(중복 없이, 가나다 순 정렬)
# 를 출력하세요.

# hobby1 = '등산, 사진, 등산, 캠핑'
# hobby2 = '캠핑, 낚시, 사진, 캠핑'

# hb1 = set(h.strip() for h in hobby1.split(','))
# hb2 = set(h.strip() for h in hobby2. split(','))

# same_hobby = hb1 & hb2
# all_hobby = hb1 | hb2

# print(f' 공통 관심사 : {' '.join(sorted(same_hobby))}')
# print(f' 전체 관심사 : {' '.join(sorted(all_hobby))}')


# 문제4)
# 간단한 영단어장
words = {'apple': '사과', 'banana': '바나나', 'cherry': '체리'}
# 영단어를 입력하면 뜻을 출력하고, 없는 단어면 뜻을 입력 받아 단어장에 추가하세요.
# 'q' 입력 시 종료하고 전체 단어장을 출력합니다.

while True:
    user_input = input("영단어를 입력하세요: (q = 종료키): ").lower().strip()
    if user_input == 'q':
        print('q를 입력하셨으므로 프로그램을 종료합니다. ')
        print(f'전체 단어장 : {words}')
        break

    if user_input not in words:
        mean = input("여기에 해당 단어의 뜻을 입력하면 입력하신 단어가 신규 저장됩니다. : ").lower().strip()
        words[user_input] = mean
        print("입력하신 단어가 신규 저장 되었습니다.")
        continue
    if user_input in words:
        print(words[user_input])
        continue
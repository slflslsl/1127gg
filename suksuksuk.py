# [파이썬 주말 실습 과제]
# 지금까지 배운 조건문, 반복문, 리스트, 2차원 리스트, 문자열 메서드, 딕셔너리를 활용해 풀어보세요.

# ──────────────────────────────
# 문제1) 비밀번호 검사기 [문자열 메서드, 조건문, while]
# 비밀번호를 입력 받아서 아래 규칙을 모두 지키는지 검사하세요.
# - 8자 이상
# - 공백 포함 불가
# - 숫자 1개 이상 포함
# - 영문자 1개 이상 포함
# 지키지 않은 규칙을 모두 출력하고, 통과할 때까지 다시 입력 받으세요.

# 입력 예) abc 123
# 출력 예)
# 8자 이상이어야 합니다
# 공백을 포함할 수 없습니다
# 입력 예) abcdefgh
# 출력 예)
# 숫자를 1개 이상 포함해야 합니다
# 입력 예) pass1234
# 출력 예)
# 사용 가능한 비밀번호입니다



while True:
    password = input('비밀번호 입력: ')
    lcheck = len(password)
    if ' ' in password:
        print('공백을 포함할 수 없습니다')
    if lcheck < 8:
        print("비밀번호는 8자 이상이어야 됩니다")

    has_digit = False
    has_alpha = False

    for ch in password:
        if ch.isdigit():
            has_digit = True

        if ch.isascii() and ch.isalpha():
            has_alpha = True

    if not has_digit:
        print('숫자를 1개 이상 포함해야 됩니다')

    if not has_alpha:
        print("영문자를 1개 이상 포함해야 됩니다.")

    if ' ' not in password and lcheck >= 8 and has_digit and has_alpha:
        print('사용 가능한 비밀번호입니다')
        break



# ──────────────────────────────
# 문제2) 단어 빈도 세기 [문자열 메서드, 딕셔너리, for]
# s = 'Python is fun. Python is easy! Learning python is FUN?'
# - 문장부호(. , ! ?)를 제거하고 대소문자를 구분하지 않도록 바꾸세요.
# - 각 단어가 몇 번 나왔는지 딕셔너리로 세서 출력하세요.
# - 가장 많이 나온 단어와 횟수를 출력하세요. (동점이면 먼저 나온 단어)

# 출력 예)
# python 3
# is 3
# fun 2
# easy 1
# learning 1
# 가장 많이 나온 단어: python 3

s = 'Python is fun. Python is easy! Learning python is FUN?'
s = s.replace('.', '').replace(',', '').replace('!', '').replace('?', '').lower()
print(s)

words = s.split()
word_count = {}

for word in words:
    if word in word_count:
        word_count[word] += 1
    else:
        word_count[word] = 1

print(word_count)

for word, count in word_count.items():
    if max(word_count.values()) == count:
        print(word, count)
        break
    
# ──────────────────────────────
# 문제3) 소수 찾기 [중첩 반복, break, for-else]
# 숫자 N을 입력 받아서 2부터 N까지의 소수(1과 자기 자신으로만 나누어떨어지는 수)를
# 리스트에 담아 출력하고, 개수도 출력하세요.

# 입력 예) 30
# 출력 예)
# [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
# 소수의 개수: 10


n = int(input(" 여기에 숫자를 입력하세요. : ").strip())
primes = []
for u in range(2, n + 1):
    for j in range(2, u):
        if u % j == 0:
            break
    else:
        primes.append(u)
    
print(f'{primes} \n 소수의 개수: {len(primes)}')



# ──────────────────────────────
# 문제4) 좌석 예약 [2차원 리스트, while, 조건문]
# 3행 5열 좌석을 모두 'O'(빈 좌석)로 만드세요.
# '행 열' 을 입력 받아 예약하고 'X' 로 바꾸세요. 'q' 를 입력하면 종료합니다.
# - 이미 예약된 좌석이면 '이미 예약된 좌석입니다'
# - 범위를 벗어나면 '없는 좌석입니다'
# 종료할 때 좌석표와 남은 좌석 수를 출력하세요.

# 입력 예) 1 2 → 1행 2열 예약 완료
# 입력 예) 1 2 → 이미 예약된 좌석입니다
# 입력 예) 4 1 → 없는 좌석입니다
# 입력 예) 3 5 → 3행 5열 예약 완료
# 입력 예) q
# 출력 예)
# 1행: O X O O O
# 2행: O O O O O
# 3행: O O O O X
# 남은 좌석: 13



cinema_seat = [
    ["O", "O", "O", "O", "O"],
    ["O", "O", "O", "O", "O"],
    ["O", "O", "O", "O", "O"]
]

while True:
    user_input = input(" 여기에 예약하실 좌석의 행과 열을 입력해주세요! (프로그램이 행과 열을 띄어쓰기로 구분합니다.(종료하시려면 q를 입력하세요.)) : ")
    if user_input == 'q':

        for i in range(len(cinema_seat)):
            print(f"{i+1}행: {' '.join(cinema_seat[i])}")

        seats_available = 0
        for row_seat in cinema_seat:
            seats_available += row_seat.count("O")
        
        print(f"남은 좌석: {seats_available}")
        print("프로그램을 종료합니다.")
        break

    reservation = user_input.split()

    try:
        row = int(reservation[0]) - 1
        column = int(reservation[1]) - 1 
    except (ValueError, IndexError):
        print("행과 열을 숫자로, 그리고 띄어쓰기 해서 입력해주세요 (예: 1 3)")
        continue

    if not (0 <= row < 3 and 0 <= column < 5):
        print("없는 좌석입니다")
    elif cinema_seat[row][column] == "X":
        print('이미 예약된 좌석입니다')
    else:
        cinema_seat[row][column] = "X"
        print(f'{row + 1}행 {column + 1}열 예약 완료')



# ──────────────────────────────
# 문제5) 출석부 비교 [리스트, in / not in]
# mon = ['김철수', '이영희', '박민수', '최지우', '정하늘']
# tue = ['이영희', '최지우', '한별', '김철수', '오세훈']
# 아래 항목을 각각 리스트로 만들어 출력하세요. (원래 순서 유지)
# - 이틀 모두 출석한 학생
# - 월요일에만 출석한 학생
# - 화요일에만 출석한 학생
# - 한 번이라도 출석한 학생 수

# 출력 예)
# 이틀 모두: ['김철수', '이영희', '최지우']
# 월요일만: ['박민수', '정하늘']
# 화요일만: ['한별', '오세훈']
# 출석한 학생 수: 7
mon = ['김철수', '이영희', '박민수', '최지우', '정하늘']
tue = ['이영희', '최지우', '한별', '김철수', '오세훈']

both = []
for name in mon:
    if name in tue:
        both.append(name)
print(f'이틀 모두: {both}')

only_came_monday = []
for name in mon:
    if name not in tue:
        only_came_monday.append(name)
print(f'월요일만: {only_came_monday}')

only_came_tuesday = []
for name in tue:
    if name not in mon:
        only_came_tuesday.append(name)
print(f'화요일만: {only_came_tuesday}')

print(f'출석한 학생 수: {len(set(mon + tue))}')
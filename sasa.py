# [반복문 · 함수 조합 연습문제]
# 읽기 문제는 실행하기 전에 결과를 먼저 종이에 적어 보고, 그다음 실행해서 확인하세요.

# ══════════════════════════════
# PART 1. while 안의 if
# 포인트: while은 "조건이 참인 동안 반복", 안쪽 if는 "반복할 때마다 한 번씩 검사"
# ══════════════════════════════

# 1-1) [읽기] 출력 결과는?
# n = 1
# while n <= 10:
#     if n % 3 == 0:
#         print(n, end=' ')
#     n += 1
# 3 6 9


# 1-2) [읽기] 출력 결과는? 반복이 언제 끝나나요?
# n = 10
# while True:
#     if n < 7:
#         break
#     print(n, end=' ')
#     n -= 1

# 10 9 8 7

# 1-3) [쓰기] while문으로 1부터 20까지 반복하면서 짝수만 더한 합계를 출력하세요.
# 출력 예) 110


# total = 0
# i = 1
# while i < 21:
#     if i % 2 == 0:
#         total += i
#     i += 1

# print(total)

# 1-4) [쓰기] 숫자를 계속 입력 받다가 0을 입력하면 멈추고,
# 양수의 합계와 음수의 개수를 출력하세요.
# 입력 예) 5 → -2 → 7 → -1 → 0
# 출력 예) 양수 합계: 12, 음수 개수: 2



# sum_yang_su = 0
# gae_su_em_su = 0

# while True:
#     numbers = int(input("숫자를 계속 입력하다가 0을 입력해서 멈추세요 : "))
#     if numbers == 0:
#         print("프로그램을 종료합니다.")
#         break

#     if numbers > 0:
#         sum_yang_su += numbers 
#     elif numbers <= -1:
#         gae_su_em_su += 1

# print(f"양수 합계: {sum_yang_su}, 음수 개수: {gae_su_em_su}")


# 1-5) [읽기] 출력 결과는?
# n = 0

# while n < 5:
#     n += 1
#     if n == 3:
#         continue
#     print(n, end=' ')

# ※ 추가 질문: n += 1 을 print 아래로 옮기면 어떻게 될까요? 왜 그럴까요?
# 1 2 4 5 
# +보다 위에 continue가 있어서 무한반복함



# 1-6) [쓰기] ATM 만들기
# 잔액 10000원에서 시작합니다. 출금액을 계속 입력 받다가 'q' 를 입력하면 종료합니다.
# - 잔액보다 큰 금액이면 '잔액이 부족합니다' 출력 (출금 안 함)
# - 출금하면 '남은 잔액: ○○' 출력
# - 종료할 때 최종 잔액 출력
# 입력 예) 3000 → 8000 → 2000 → q
# 출력 예)
# 남은 잔액: 7000
# 잔액이 부족합니다
# 남은 잔액: 5000
# 최종 잔액: 5000

# balance = 10000

# while True:
#     withdrawl = input("출금액을 입력해주세요: ").lower().strip()
#     if withdrawl == 'q':
#         print("프로그램을 종료합니다.")
#         print("최종 잔액:", balance)
#         break

#     withdrawl = int(withdrawl)
#     if withdrawl > balance:
#         print("잔액이 부족합니다")
#     else:
#         balance -= withdrawl
#         print("남은 잔액:", balance)
        
# ══════════════════════════════
# PART 2. for 기본
# 포인트: for 변수 in 대상: → 대상에서 하나씩 꺼내 변수에 넣고 반복
# ══════════════════════════════

# 2-1) [읽기] 출력 결과는?
# for i in range(2, 11, 3):
#     print(i, end=' ')

# 2 5 8

# 2-2) [읽기] 출력 결과는?
# for ch in 'ABC':
#     print(ch * 2, end=' ')

# AA BB CC

# 2-3) [쓰기] scores = [72, 95, 88, 64, 81]
# 80점 이상인 점수의 개수와 그 점수들의 평균을 출력하세요.
# 출력 예) 80점 이상: 3명, 평균: 88.0

# scores = [72, 95, 88, 64, 81]

# isang_80 = []

# for score in scores:
#     if score >= 80:
#         isang_80.append(score)

# print(len(isang_80)) # 개수

# total = sum(isang_80)
# print(total) # 총합

# avg = total / len(isang_80)
# print(avg) # 평균
# # 출력 예) 80점 이상: 3명, 평균: 88.0
# print(f'80점 이상: {len(isang_80)}명, 평균: {avg}')

# 2-4) [쓰기] fruits = ['사과', '바나나', '키위']
# 번호를 붙여서 출력하세요. (enumerate 사용)
# 출력 예)
# 1. 사과
# 2. 바나나
# 3. 키위

# fruits = ['사과', '바나나', '키위']
# for key, value in enumerate(fruits, 1):
#     print(f'{key}. {value}')

# 2-5) [쓰기] stock = {'우유': 3, '빵': 12, '계란': 0, '치즈': 7}
# 재고가 5개 미만인 상품의 이름과 재고를 출력하세요.
# 출력 예)
# 우유 3
# 계란 0

# stock = {'우유': 3, '빵': 12, '계란': 0, '치즈': 7}

# for c, d in stock.items():
#     if d < 5:
#         print(c, d)

# 2-6) [읽기] 출력 결과는? (result = result + w 였다면 어떻게 달라질까요?)
# result = ''

# for w in ['py', 'th', 'on']:
#     result = w + result

# print(result)

# result = ''

# for w in ['py', 'th', 'on']:
#     result = result + w

# print(result)


# ══════════════════════════════
# PART 3. 중첩 for
# 포인트: 바깥 for = 큰 단위(반, 행, 단), 안쪽 for = 그 안의 작은 단위(학생, 열, 곱하는 수)
# 바깥이 한 번 돌 때 안쪽은 처음부터 끝까지 전부 돈다
# ══════════════════════════════

# 3-1) [읽기] 출력 결과는? 모두 몇 줄이 출력되나요?

# for i in range(1, 3): # 1, 2
#     for j in range(1, 4): # 1, 3
#         print(i, j) # 1 1 / 1 2 / 1 3  -> 2 1 / 2 2 / 2 3
# # 6 

# 3-2) [쓰기] 2단과 3단을 1~3까지만 출력하세요.
# 출력 예)
# 2 x 1 = 2
# 2 x 2 = 4
# 2 x 3 = 6
# 3 x 1 = 3
# 3 x 2 = 6
# 3 x 3 = 9

for i in range(2, 4):
    for j in range(1, 4):
        multi = []
        multi.append(i * j)
        print(i, 'x',  j, '=', *multi)

# 3-3) [쓰기] classes = {'1반': [80, 90, 70], '2반': [60, 75, 90, 95]}
# 반별 총점과 평균을 출력하세요. (sum 사용하지 않고 안쪽 for로 더하기)
# 출력 예)
# 1반 총점 240 평균 80.0
# 2반 총점 320 평균 80.0

# 3-4) [쓰기] 옷 조합 만들기
# tops = ['흰티', '검정티']
# bottoms = ['청바지', '슬랙스', '반바지']
# 가능한 모든 조합을 출력하고, 조합의 개수도 출력하세요.
# 출력 예)
# 흰티 청바지
# 흰티 슬랙스
# ...
# 검정티 반바지
# 총 6가지

# 3-5) [쓰기] seats = [['O', 'X', 'O'],
# ['X', 'O', 'O'],
# ['O', 'O', 'X']]
# 예약된 좌석('X')의 위치를 (행, 열)로 출력하세요. (1부터 시작)
# 출력 예)
# (1, 2)
# (2, 1)
# (3, 3)

# 3-6) [쓰기] nums = [1, 2, 3, 4, 5]
# 서로 다른 두 수를 골라 합이 6이 되는 쌍을 모두 출력하세요. (같은 쌍을 두 번 출력하지 않기)
# 출력 예)
# 1 5
# 2 4
# 힌트: 안쪽 for를 range(i + 1, len(nums)) 로 시작해 보세요.

# ══════════════════════════════
# PART 4. sum · map · lambda 조합
# 포인트: 한 번에 쓰려고 하지 말고 "for문 → 하나씩 바꾸기" 순서로 쪼개서 생각하기
# lambda 는 이름 없는 한 줄 함수, map 은 각 요소에 함수 적용, sum 은 모두 더하기
# ══════════════════════════════

# 4-1) [lambda만] 아래 def 함수를 lambda로 바꾸고, 실행 결과를 확인하세요.
# def triple(x):
# return x * 3
# print(triple(4)) # 12

# def bigger(a, b):
# if a > b:
# return a
# return b
# print(bigger(3, 9)) # 9

# 4-2) [map만] prices = [1000, 2500, 4000]
# 모든 가격을 10% 올린 리스트를 만드세요. (정수로)
# ① for문으로 ② map + def 함수로 ③ map + lambda로
# 출력 예) [1100, 2750, 4400]

# 4-3) [map + sum] words = ['apple', 'kiwi', 'banana']
# ① 각 단어의 길이 리스트를 map으로 만들어 출력하세요.
# ② 모든 단어의 글자 수 합계를 sum과 map으로 한 줄에 구하세요.
# 출력 예)
# [5, 4, 6]
# 15

# 4-4) [쪼개서 읽기] 아래 코드를 안쪽부터 한 단계씩 출력해 보며 결과를 설명하세요.
# print(sum(map(lambda x: x * 2, [1, 2, 3])))
# ① lambda x: x * 2 에 1, 2, 3을 넣으면?
# ② list(map(lambda x: x * 2, [1, 2, 3])) 의 결과는?
# ③ 최종 결과는?

# ※ 4-5 ~ 4-7 공통 데이터
# products = [
# {'name': '키보드', 'price': 30000, 'stock': 5},
# {'name': '마우스', 'price': 15000, 'stock': 0},
# {'name': '모니터', 'price': 200000, 'stock': 2},
# {'name': '웹캠', 'price': 50000, 'stock': 3},
# ]

# 4-5) [단계별로 만들기]
# ① for문으로 전체 재고 수량의 합계를 구하세요.
# ② 같은 내용을 sum(map(lambda ...))로 한 줄로 바꾸세요.
# ③ 이번에는 '가격 × 재고' 의 총합(재고 금액)을 for문과 sum(map(lambda ...)) 두 가지로 구하세요.
# 출력 예)
# 전체 재고: 10개
# 재고 금액: 700,000원

# 4-6) [조건 추가] 재고가 0인 상품의 이름만 리스트로 출력하세요.
# ① for문으로 ② 리스트 컴프리헨션으로
# 출력 예) ['마우스']

# 4-7) [거꾸로 풀기] 아래 for문을 sum과 컴프리헨션(또는 map, filter)을 써서 한 줄로 바꾸세요.
# total = 0
# for p in products:
# if p['stock'] > 0:
# total += p['price']
# print(total)
# 출력 예) 280000

# +심화) 재고 금액(가격 × 재고)이 가장 큰 상품의 이름을 max와 lambda로 구하세요.
# 출력 예) 모니터
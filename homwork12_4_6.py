
# 정답자 체크 기준
# 전체중에 2개 이상 풀면...
# 단, 4번은 4번 1개만 풀어도 인정


# [1]---------------------------------------------------------------------------------------------
# 카페 주문 프로그램을 만드세요.


# ======메뉴======
# 1.아메리카노    3500원
# 2.카페라떼      4100원
# 3.바닐라라떼    4300원
# ===============


# 1) 메뉴를 보여주고 메뉴 번호를 입력 받습니다. (잘못 입력하면 다시 선택)
# 2) 수량을 입력 받습니다.
# 3) '추가주문 하시겠습니까?(y/n)' 를 묻고
# - y 면 메뉴 보여주기부터 다시 반복
# - n 이면 주문한 메뉴별 수량과 금액, 총액을 출력하고 종료
# - y, n 이외의 값은 다시 입력 받기
# 4) 같은 메뉴를 여러 번 주문하면 수량이 누적됩니다.


# 출력 예)
# =======================
# 아메리카노 2잔 : 7000원
# 바닐라라떼 1잔 : 4300원
# =======================
# 총액 : 11300원


# 생각해보기)
# - 메뉴 이름, 가격, 주문 수량을 어떻게 저장할까?
# - 메뉴가 4개, 10개로 늘어나도 코드를 거의 고치지 않으려면?




# class Kiosk:

    

#     def __init__(self):
#         self.total = 0
#         self.cart = {}
#         self.drink = {
#             "아메리카노": 3500,
#             "카페라떼": 4100,
#             "바닐라라떼": 4300   
#         }

#     def add_cart(self, name, price, jan):
#         self.cart[name] = self.cart.get(name, 0) + jan
#         self.total += price * jan

#     def show_menu(self):
#         print("======메뉴======")
#         for i, (name, price) in enumerate(self.drink.items(), start=1):
#             print(f'{i}.{name}    {price:,}원')
#         print("===============")

#     def show_cart(self):
#         return self.cart


# user = Kiosk()

# while True:
#     user.show_menu()
#     try:
#         user_input = int(input("메뉴 번호를 입력해주세요: ").strip())
#         menu_list = list(user.drink.items())
#         name, price = menu_list[user_input - 1]
#         jan = int(input("수량을 입력해주세요: "))
#         user.add_cart(name, price, jan)
#         chuga = input('추가주문 하시겠습니까?(y/n)').lower().strip()
#         if chuga == 'n':
#             # - n 이면 주문한 메뉴별 수량과 금액, 총액을 출력하고 종료
#             print("=======================")
#             for name, jan in user.show_cart().items():
#                 price = user.drink[name]
#                 print(f"{name} {jan}잔 : {price * jan}원")
#             print("=======================")
#             print(f"총액 : {user.total:,}원")
#             break
#         if chuga == 'y':
#             # - y 면 메뉴 보여주기부터 다시 반복
#             continue
#     except Exception:
#         print("잘못 입력하셨습니다. 다시 입력해주세요")
#         continue

    



# [2]---------------------------------------------------------------------------------------------
# 100층 빌딩에 스마트 엘리베이터를 만들려고 합니다. (반복문, 조건문, 리스트를 최대한 활용)


# - 기본 문제
# 1층에서 사람들이 탑승하며, 각자 내릴 층의 버튼을 누릅니다. (2 ~ 100 이외의 수는 입력이 없다고 가정)
# 엘리베이터는 100층까지 올라가면서 탑승 인원을 모두 내려주고, 100층을 찍은 뒤 1층까지 내려옵니다.
# 엘리베이터의 층수가 바뀔 때마다 현재 층수를 출력합니다.
# 엘리베이터는 10층에서 5층으로 갔다가 11층으로 가지 않습니다. (한 번에 100층까지 쭉)


# + 탑승 인원을 입력 받습니다.
# + 탑승 인원만큼 내릴 층(2 ~ 100)을 입력 받습니다. (중복된 층은 입력되지 않는다고 가정)
# 예) [10, 20, 35, 50, 11, 24]


# 출력 예)
# 1층
# 2층
# ...
# 10층
# >>> 도착 (승객하차)
# 11층
# >>> 도착 (승객하차)
# ...
# 100층
# 99층
# ...
# 1층

import random

boarding_people = random.randint(1, 15)
print(f"탑승 인원: {boarding_people}명")

destinations = []
weights = []
onboard = []
total_weight = 0
max_weight = int(input("최대 중량: "))
max_people = int(input("최대 정원: "))
max_stops = int(input("엘리베이터가 멈출 수 있는 횟수의 제한: ").strip())
stopped = False

print("\n--- 승객 정보 ---")

for people in range(boarding_people):
    while True:

        floor = random.randint(2, 100)
        weight = random.randint(40, 150)

        if floor in destinations:
            print("이미 입력된 목적지입니다.")
        else:
            destinations.append(floor)
            weights.append(weight)
            break

for i in range(boarding_people):
    print(f"{i + 1}번 승객: 목적지 {destinations[i]}층 / 몸무게 {weights[i]}kg")

for i in range(len(weights)):
    weight = weights[i]
    floor = destinations[i]

    if total_weight + weight > max_weight:
        break

    if len(onboard) >= max_people:
        break

    total_weight += weight
    onboard.append(floor)

not_boarded = destinations[len(onboard):]

for floor in range(1, 101):
    if not onboard:
        break
    print(f"{floor}층")

    if floor in onboard:
        if max_stops != 0:
            print(">>> 도착 (승객하차)")
            onboard.remove(floor)
            max_stops -= 1
            if max_stops == 0 and onboard:
                print("점검중")
                print("아직 내리지 못한 승객 목적지: ", *onboard)
                print("탑승하지 못한 승객 목적지: ", *not_boarded)
                stopped = True
                break

if not stopped:
    for floor in range(99, 0, -1):
        print(f"{floor}층")



# 레벨1, 레벨2 문제는 p23_elevator_lv1.py, p23_elevator_lv2.py 에 있습니다.

# 기본 문제(p23_elevator.py)에 아래 조건을 추가하세요.

# - 레벨 1
# 부실 공사로 전기 공급에 한계가 생겨, 엘리베이터가 멈출 수 있는 횟수에 제한이 생겼습니다.
# 멈춤 횟수를 모두 쓰면, 남아 있는 사람들은 계단으로 보내고
# 현재 층에서 '점검중' 을 표시한 뒤 운영을 멈춥니다.
# 예) 최대 멈춤 횟수가 3 이고 내릴 층이 2, 3, 4, 5층이라면 → 4층에서 멈추고 운행 중지


# + 엘리베이터가 멈출 수 있는 최대 횟수는 사용자 입력을 받습니다.


# +옵션) 운행이 중지되었을 때, 아직 못 내린 승객들의 목적지 층도 출력하기

# 레벨1(p23_elevator_lv1.py)에 아래 조건을 추가하세요.


# - 레벨 2
# 엘리베이터에는 최대 중량과 정원이 있습니다.
# 대기 중인 사람을 순서대로 태우다가, 총 무게를 넘거나 정원이 넘으면 그 뒤의 사람은 태우지 않습니다.
# 예) 최대 중량 200kg, 대기 순서대로 80, 120, 40kg 이면 → 마지막 사람은 태우지 않음


# + 엘리베이터의 최대 중량과 정원은 사용자 입력을 받습니다.
# + 대기 인원(1 ~ 15명)과 각 사람의 내릴 층은 랜덤으로 정합니다. (사용자 입력에서 변경)
# + 각 사람의 몸무게도 랜덤으로 정합니다. (40kg ~ 150kg)




# [3]---------------------------------------------------------------------------------------------


# 수많은 마라톤 선수들이 마라톤에 참여하였습니다.
# 단 한 명의 선수를 제외하고는 모든 선수가 마라톤을 완주하였습니다.
# 참여한 선수들의 이름 리스트 participant 와 완주한 선수들의 이름 리스트 completion 이 주어질 때,
# 완주하지 못한 선수의 이름을 return 하는 함수 solution 을 작성하세요.


# - 참가자 중에는 동명이인이 있을 수 있습니다.
# - completion 의 길이는 participant 의 길이보다 1 작습니다.


# participant                                   completion                           return
# ['leo', 'kiki', 'eden']                       ['eden', 'kiki']                     'leo'
# ['marina', 'josipa', 'nikola', 'vinko', 'filipa']  ['josipa', 'filipa', 'marina', 'nikola']  'vinko'
# ['mislav', 'stanko', 'mislav', 'ana']         ['stanko', 'ana', 'mislav']          'mislav'

# # 밴드에 사진 있음 밴드 확인.

# [4]---------------------------------------------------------------------------------------------

# 푸드트럭 영업 프로그램을 클래스로 만드세요.


# - 푸드트럭은 여러 종류의 음식을 메뉴로 가지고 있습니다.
# - 음식(Food)은 이름, 가격, 재고를 가집니다.
# 처음에는 이름과 가격만으로 만들고, 재고는 나중에 설정할 수 있습니다.
# - 기능 : 1.메뉴보기  2.주문하기  3.재고관리  4.마감하기
# 1) 메뉴보기 : 메뉴와 함께 주문 가능한 재고까지 보여줍니다.
# 2) 주문하기 : 주문하면 가격만큼 매출이 늘고 재고가 1개 줄어듭니다. 재고가 없으면 '품절' 안내.
# 3) 재고관리 : 메뉴를 고르고 조정할 개수를 입력합니다. (음수면 감소, 0 아래로는 내려가지 않음)
# 4) 마감하기 : 남은 재고는 폐기되며, 각 음식 가격의 30%(원가)만큼 매출에서 빠집니다.
#             총매출액, 원가차감, 최종수익을 보여주고 프로그램을 종료합니다.
# - 메뉴 번호를 잘못 입력하면 다시 입력 받습니다.


# 예) 김밥 1000원, 재고 50개 중 40개 판매 → 매출 40,000원
#  남은 10개 폐기 → 원가 차감 10 x 300 = 3,000원 → 최종수익 37,000원


# 실행 코드)
# truck = FoodTruck('대박분식트럭')
# gimbap = Food('김밥', 4000)
# gimbap.set_stock(5)
# truck.add_food(gimbap)
# truck.add_food(Food('떡볶이', 6000, 5))
# truck.add_food(Food('순대', 7000, 5))
# truck.start_sales()
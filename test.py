# # password = 'abc123'

# # for ch in password:
# #     print(ch)

# '''
# dwdqwdwqd
# '''
# # print("hello")

# # for i in range(5):
# #     print(range)

# for i in range(5):
#     for j in range(i+1):
#         print('*', end="")
#     print()
# print()

# n = 5
# for i in range(n):
#     print(' ' * (n - i - 1) + '*' * (2 * i + 1))

# for i in range(n - 2, -1, -1):
#     print(' ' * (n - i - 1) + '*' * (2 * i + 1))

# print()

# scores = [43, 72, 67, 43, 51, 70, 80, 71, 73]
# sum_result = sum(scores)
# sum_avg = sum(scores)/len(scores)

# print(f' 총합 점수 : {sum_result}')
# print(f' 총합의 평균 점수 : {sum_avg:.1f}')

# matrix = [
#     [10, 20, 30],  # 0번 행 (첫 번째 줄)
#     [40, 50, 60],  # 1번 행 (두 번째 줄)
#     [70, 80, 90],  # 2번 행 (세 번째 줄)
# ]

# print(matrix[0])      # [10, 20, 30] -> 0번 행 전체
# print(matrix[1][2])   # 60 -> 1번 행의 2번 칸!
# print()

# for row in matrix:
#     for value in row:
#         print(value, end=" ")
#     print()
# print()

# for index, value in enumerate(matrix):
#     print(index, value)
# print()

# good = [[0] * 3 for _ in range(3)]
# print(good) # [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
# print()
# good[1][2] = 99 # 1의2
# print(good) # [[0, 0, 0], [0, 0, 99], [0, 0, 0]] -> 원하는 칸만 딱 바뀜!

# ok = [[9] * 5 for _ in range(7)]
# print(ok)
# print()
# ok[4][0] = 77
# print(ok)
# print()
# ok[3][1] = 88
# print(ok)

# max() min() 없이 최댓값 최솟값 구하기
# numbers = [1, 2, 3, 4, 5, 6, 7, 8]

# big = numbers[0]
# small = numbers[0]

# for number in numbers[1:]:
#     if number > big:
#         big = number
#     if number < small:
#         small = number

# # max() min()의 경우
# print(f' 최댓값 : {big}')
# print(f' 최솟값 : {small}')

# print(f' 최댓값 : {max(numbers)}')
# print(f' 최솟값 : {min(numbers)}')

# 딕셔너리 words[inp] = value 이런 꼴 이해  /// 이건 inp에 들어 있는 값을 키로 사용한다는 뜻 // inp[cherry] = '체리'
# words = {'apple': '사과', 'banana': '바나나'}

# inp = 'cherry'
# value = '체리'

# words[inp] = value
# print(words)

# doraemon = {'파란놈': "도라에몽", '안경': "진구"}

# inp = '여자'
# value = '이슬이'

# doraemon[inp] = value
# print(doraemon)

# dada = ['철수', '영희', '태희', "철수", "영희"]

# print(list(dict.fromkeys(dada))) # 순서 지키면서 중복 제거

# tags = ["python"]
# more = ['ai', 'code']

# tags.extend(more) # 두 리스트 합쳐서 한 리스트로 꺼내기
# print(tags) 

# while True:   # 중첩 반복문 기본 틀 ☆☆☆☆☆☆☆☆☆☆☆☆☆☆
#     for i in range(2):
#         for j in range(2):
#             print(i, j)
#     break

# class Person:
#     def __init__(self, name):
#         self.name = name


# class PersonList:
#     def __init__(self):
#         self.person_list = []

#     def append_person(self, person):
#         self.person_list.append(person)


# p1 = Person("김철수")
# p2 = Person("이영희")

# people = PersonList()

# people.append_person(p1)
# people.append_person(p2)

# for person in people.person_list:
#     print(person.name)

# a = "3"
# b = "5"

# print ( a + b )

# print(int(a) + int(b))

# print(sum(map(int, [a, b])))


# numbers = ["3", "5", "10", "2"]

# # 문자열 리스트 → 정수로 변환 → 합계
# total = sum(map(int, numbers))
# print(total)  # 20

# numbers = ["3", "5", "10"]

# # 길게 쓰면
# result = []
# for n in numbers:
#     result.append(int(n))

# print(*result)

# # 짧게 쓰면
# result = list(map(int, numbers))
# print(*result)

# print(*list(map(int, ["3", "5"])))

# # def로 정의
# def add_one(x):
#     return x + 1

# # lambda 매개변수: 반환할 식
# # lambda로 정의
# add_one = lambda x: x + 1

# print(add_one(3))  # 4



# files = ['font', '1.png', '10.jpg', '11.gif', '2.jpg', '3.png', 'table.xslx', 'spec.docx']

# exts = list(map(lambda f: f.rsplit('.', 1)[1] if '.' in f else '없음', files))
# print(exts)

# exts = []

# for f in files:
#     if '.' in f:
#         exts.append(f.rsplit('.', 1)[1])
#     else:
#         exts.append('없음')
# print(exts)

# for i in range(2, 5):
#     print(i)

# boarding_people = int(input("탑승 인원: ").strip())

# destinations = []

# for people in range(boarding_people):
#     floor = int(input(f"{people + 1}번 승객 목적지: "))
#     destinations.append(floor)
# print(destinations)
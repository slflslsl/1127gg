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
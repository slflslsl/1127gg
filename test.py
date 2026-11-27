# password = 'abc123'

# for ch in password:
#     print(ch)

'''
dwdqwdwqd
'''
# print("hello")

# for i in range(5):
#     print(range)

for i in range(5):
    for j in range(i+1):
        print('*', end="")
    print()
print()

n = 5
for i in range(n):
    print(' ' * (n - i - 1) + '*' * (2 * i + 1))

for i in range(n - 2, -1, -1):
    print(' ' * (n - i - 1) + '*' * (2 * i + 1))
n = int(input(" 여기에 숫자를 입력하세요. : ").strip())
primes = []
for u in range(2, n + 1):
    for j in range(2, u):
        if u % j == 0:
            print("소수입니다.")
        else:
            print("소수가 아닙니다.")
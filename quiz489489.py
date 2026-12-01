# [파이썬 퀴즈14 - 함수 응용]

# 문제1)
# 재귀 함수로 1부터 n 까지의 합을 구하는 함수 sum_to 를 만드세요.

def sum_to(n):
    if n == 1:
        return 1
    return n + sum_to(n - 1)
print(sum_to(5))

# 문제2)
# 재귀 함수로 거듭제곱 power(base, exp) 를 만드세요. (** 연산자 사용하지 않기)
# power(2, 10) → 1024

# 문제3)
# files = ['font', '1.png', '10.jpg', '11.gif', '2.jpg', '3.png', 'table.xslx', 'spec.docx']
# - filter 와 lambda 로 이미지 파일(.jpg, .png, .gif)만 출력하세요.
# - map 과 lambda 로 확장자만 뽑은 리스트를 출력하세요. (확장자가 없으면 '없음')
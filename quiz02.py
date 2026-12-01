# [파이썬 퀴즈12 - 회문 판별, N-gram]


# 문제1) 회문 판별
# 단어를 입력 받아서 회문(거꾸로 읽어도 같은 단어)인지 True / False 로 출력하세요.
# 예) level → True, hello → False
# - 방법1 : 반복문으로 앞뒤 글자 비교
# - 방법2 : 슬라이스로 뒤집어서 비교


# is_hm = input("회문 테스트 합니다 \n 입력하세요 : ").lower().replace(' ', '')

# print(is_hm[::-1]) # 확인용

# if is_hm == is_hm[::-1]:
#     print(is_hm == is_hm[::-1])
#     print("회문입니다.")
# else:
#     print(is_hm == is_hm[::-1])
#     print(" [!] 회문이 아닙니다.")




# +옵션) 문장 회문 : 공백과 대소문자를 무시하고 판별
# 예) 'Was it a car or a cat I saw' → True


# 문제2) 2-gram
# 문자열 'Hello' 를 2글자씩 묶어 출력하세요.
# He
# el
# ll
# lo
# text = "Hello"

# for i in range(len(text) - 1):
#     print(text[i:i+2])


# 문제3) 단어 N-gram
# 문장과 숫자 n 을 입력 받아서 단어 단위 n-gram 을 출력하세요.
# 입력 예) this is python script / 3
# 출력 예)
# this is python
# is python script

# sentence_and_number = input("this is python script / 3 이걸 입력하세요: ")
# san = sentence_and_number.split('/')

# sentence = san[0].strip()
# n = int(san[1].strip())

# words = sentence.split()
# # print(words) 구조 만들 때 확인용

# for i in range(len(words) - n + 1):
#     print(' '.join(words[i:i+n]))



# 문제4) 파일에서 회문만 골라내기
# words.txt 파일에 단어를 한 줄에 하나씩 저장한 뒤
# 파일을 읽어서 회문인 단어만 출력하세요.

# words.txt 파일은 아래 코드를 실행하여 생성하세요.
with open('words.txt', 'w', encoding='utf-8') as f:
    f.write('apache\ndecal\ndid\nneep\nnoon\nrefer\nriver\n')

#파일 읽기
# 줄단위 단어단위로 회문 비교 ::-1
print("-"*50)
with open('words.txt', 'r', encoding='utf-8') as f:
    for line in f: # 한줄씩 반복
        # print(line.strip())
        word = line.strip()
        if word == word[::-1]:
            # 회문확인
            print(word)
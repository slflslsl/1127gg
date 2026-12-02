words = {"apple": "사과", "banana": "바나나", "cherry": "체리"}
# 영단어를 입력하면 뜻을 출력하고, 없는 단어면 뜻을 입력 받아 단어장에 추가하세요.
# 'q' 입력 시 종료하고 전체 단어장을 출력합니다.

while True:
    user_input = input("영단어를 입력하세요: (q = 종료키): ").lower().strip()
    if user_input == "q":

        print("q를 입력하셨으므로 프로그램을 종료합니다. ")

        print(f"전체 단어장 : {words}")

        break

    if user_input not in words:
        mean = (
            input(
                "여기에 해당 단어의 뜻을 입력하면 입력하신 단어가 신규 저장됩니다. : "
            )
            .lower()
            .strip()
        )

        words[user_input] = mean

        print("입력하신 단어가 신규 저장 되었습니다.")

        continue
    if user_input in words:
        print(words[user_input])
        continue

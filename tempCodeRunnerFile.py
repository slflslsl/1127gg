wonmoon = input("Better late than never, but never late is better. 을 입력하시오: ").lower()

count = {}

for ch in wonmoon:
    if ch.isalpha():
        count[ch] = count.get(ch, 0) +  1

print(count)

result = sorted(count.items(), key=lambda x: x[1], reverse=True)[:3]


print(', '.join(f'{key} {value}' for key, value in result))
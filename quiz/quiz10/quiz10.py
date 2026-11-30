
# [파이썬 퀴즈10 - 문자열 처리]

# 문제1)
# 파일 경로 'C:\\Users\\dojang\\AppData\\Local\\Programs\\Python\\Python36\\python.exe' 에서
# 파일 이름 'python.exe' 만 출력하세요. (split 사용)

file_path = 'C:\\Users\\dojang\\AppData\\Local\\Programs\\Python\\Python36\\python.exe'
print(file_path)
print(file_path.split("\\"))
print(file_path.split("\\")[-1])
print(file_path.split("\\")[8])

''' 퀴즈 영역
route = 'C:\\Users\\dojang\\AppData\\Local\\Programs\\Python\\Python36\\python.exe'
route_list = route.split("\\")
print(route_list[-1])
'''


# 문제2)
# 문장을 입력 받아서
# - 공백을 제외한 글자 수
# - 단어 수
# - 'the' 가 몇 번 나오는지 (대소문자 구분 없이, 단어 단위)
# 를 출력하세요.
# 2번 테스트 문장
# There is the other theme in THE theater
# -공백제외글자수:32
# -단어수:8
# -the:2

test_text = 'There is the other theme in THE theater'
replace_text = test_text.replace(' ', '')
print(replace_text)
print(len(replace_text))

split_text = test_text.split()
print(split_text)
total = 0
for s in split_text:
    total += len(s)
print(total)

print(len(split_text))

the_count = 0
for s in split_text:
    if s.lower() == 'the':
        the_count += 1
print(the_count)

print(split_text)
lower_split_text = list(map(str.lower, split_text)) # lower만 사용하는게 아니라 str을 붙여야한다. 문자열.함수 식인경우면 다른 함수도 동일
print(lower_split_text)
print(lower_split_text.count('the'))

'''퀴즈영역
words = input("문장을 입력하세요 :")
words_nospace = words.split()
print(f'공백을 제외한 글자 수 : {len(words.replace(" ", ""))}')
print(f'단어 수 : {len(words_nospace)}')
print(f"the : {words.lower().split().count("the")}")
'''


# 문제3)
# 전화번호를 '010-1234-5678' 형식으로 입력 받아서
# 가운데 4자리를 **** 로 바꿔 출력하세요. → 010-****-5678

phone = '010-1234-5678'
print(phone[:4])
print("****")
print(phone[-5:])
print(phone[:4] + "****" + phone[-5:])

split_phone = phone.split('-')
print(split_phone[0] + '-****-' + split_phone[2])

'''퀴즈영역
phone = input("전화번호를 -로 구분해서 입력하세요 :").split("-")
phone[1] = "****"
print("-".join(phone))
'''


# 문제4)
# 상품명과 가격을 '상품명:가격' 형식으로 콤마로 구분해 입력 받아서
# 아래처럼 영수증 형태로 출력하세요.
# 입력 예) 사과:3000,우유:2500,빵:4200
# 출력 예)
# 사과          3,000원
# 우유          2,500원
# 빵            4,200원
# ------------------------
# 합계          9,700원

input_4 = '사과:3000,우유:2500,빵:4200'
item_list = input_4.split(',')
print(item_list)

total = 0
for item in item_list:
    name, price = item.split(":")
    price = int(price)
    print(f'{name:<10}{price:>8,}원')
    total = total + price
print('----------------------')
print(f'{"햡계":<10}{total:>8,}원')

'''퀴즈영역 - 금액 부분에 정렬부분에 ,도 추가해서 1000단위 구분자 있어야함.
products = input("상품명과 가격을 ,로 구분해서 입력해주세요 : ").split(",")
total = 0
for i in products:
    product, price = i.split(":")
    total += int(price)
    print(f'{product:<10} {price}원')
print('-'*20)
print(f'{'합계':<10} {total}원')
'''
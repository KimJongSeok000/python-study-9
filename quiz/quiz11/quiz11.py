
# [파이썬 퀴즈11 - 딕셔너리/세트]

# 문제1)
# 영어 문장을 입력 받아서 각 알파벳이 몇 번 나오는지 딕셔너리로 세고
# 많이 나온 순서대로 상위 3개를 출력하세요. (공백, 문장부호 제외 / 소문자로 통일)
# 테스트 문장
# Better late than never, but never late is better.
# e 10, t 8, r 4

# input_1 = input("영어 문장을 입력해주세요 : ")
input_1 = 'Better late than never, but never late is better.'
dict1 = {}
input_1 = input_1.replace(' ', '').replace(',', '').replace('.', '').lower()
print(input_1)
for s in input_1:
    dict1[s] = dict1.get(s, 0) + 1
print(dict1)
dict1_sorted = sorted(dict1.items(), key=lambda kv:kv[1], reverse=True)
print(dict1_sorted[:3])

''' 퀴즈영역
words = input("영어 문장을 입력해주세요 : ")
# words = 'Better late than never, but never late is better.'
word_count = {}
for word in words.lower():
    if word.isalpha():
        word_count[word] = word_count.get(word, 0) + 1 
top3 = sorted(word_count.items(), key=lambda v:v[1], reverse=True)[:3]
print(top3)
'''


# 문제2)
# maria = {'korean': 94, 'english': 91, 'mathematics': 89, 'science': 83}
# - 평균 점수를 출력하세요.
# - 90점 이상인 과목만 딕셔너리 표현식으로 만들어 출력하세요.

maria = {'korean': 94, 'english': 91, 'mathematics': 89, 'science': 83}
print(sum(maria.values())/len(maria))

total_2 = 0
for k in maria:
    total_2 = total_2 + maria[k]
print(total_2/len(maria))

maria_90 = {k:v for k, v in maria.items() if v >= 90}
print(maria_90)


''' 퀴즈영역
maria = {'korean': 94, 'english': 91, 'mathematics': 89, 'science': 83}
maria_total = 0
for i in maria.values():
    maria_total = maria_total + i
print(maria_total/4)
maria_over90 = {}
for key, value in maria.items():
    if value >= 90:
        maria_over90[key]=value
print(maria_over90)
'''


# 문제3)
# 두 사람의 관심사를 각각 콤마로 입력 받아서
# - 공통 관심사
# - 전체 관심사(중복 없이, 가나다 순 정렬)
# 를 출력하세요.
# 예시
# 1번사람취미 : 등산, 사진, 등산, 캠핑
# 2번사람취미 : 캠핑, 낚시, 사진, 캠핑

hobby1 = '등산, 사진, 등산, 캠핑'
hobby2 = '캠핑, 낚시, 사진, 캠핑'
hb1 = set(hobby1.replace(' ', '').split(','))
hb2 = set(hobby2.replace(' ', '').split(','))
print(hb1, hb2)
print("공통 관심사 :", hb1&hb2)
print("전체 관심사 :", sorted(hb1|hb2))

''' 퀴즈 영역
hobby_1 = input("1번 사람의 관심사를 각각 ,로 입력하세요 : ")
hobby_2 = input("2번 사람의 관심사를 각각 ,로 입력하세요 : ")
hobby_1_set = {i.strip() for i in hobby_1.split(",")}
hobby_2_set = {i.strip() for i in hobby_2.split(",")}
print(sorted(hobby_1_set & hobby_2_set))
print(sorted(hobby_1_set | hobby_2_set))
'''


# 문제4)
# 간단한 영단어장
# words = {'apple': '사과', 'banana': '바나나', 'cherry': '체리'}
# 영단어를 입력하면 뜻을 출력하고, 없는 단어면 뜻을 입력 받아 단어장에 추가하세요.
# 'q' 입력 시 종료하고 전체 단어장을 출력합니다.

words = {'apple': '사과', 'banana': '바나나', 'cherry': '체리'}
while True:
    inp = input("영단어 입력(q:종료) : ")
    if inp == "q":
        print(words)
        break
    if inp in words:
        print(words[inp])
    else:
        value = input("해당 단어의 뜻을 입력 : ")
        words[inp] = value

''' 퀴즈영역
while True:
    inp = input("영단어 입력 : ")
    if inp == "q":
        print(words)
        break
    if inp in words:
        print(inp, ':', words[inp])
    else:
        word_add = input("없는 단어입니다. 뜻을 입력해주세요 : ")
        words[inp] = word_add
'''
# [파이썬 퀴즈12 - 회문 판별, N-gram]


# 문제1) 회문 판별
# 단어를 입력 받아서 회문(거꾸로 읽어도 같은 단어)인지 True / False 로 출력하세요.
# 예) level → True, hello → False
# - 방법1 : 반복문으로 앞뒤 글자 비교
# - 방법2 : 슬라이스로 뒤집어서 비교

word11 = 'refer'
word22 = 'river'
word33 = 'abcdcba'
cycle = len(word11)//2
print(cycle)
is_pd = True
for i in range(cycle):
    if word11[i] != word11[len(word11)-i-1]:
        is_pd = False
        break
print(word11, is_pd)

cycle = len(word22)//2
print(cycle)
is_pd = True
for i in range(cycle):
    if word22[i] != word22[len(word22)-i-1]:
        is_pd = False
        break
print(word22, is_pd)

cycle = len(word33)//2
print(cycle)
is_pd = True
for i in range(cycle):
    if word33[i] != word33[-1-i]:
        is_pd = False
        break
print(word33, is_pd)


print(word11)
print(word11[0:4])
print(word11[::-1])
print(word22[::-1])

print(word11 == word11[::-1])
print(word22 == word22[::-1])


word4 = 'Was it a car or a cat I saw'
word4 = word4.lower().replace(' ', '')
print(word4 == word4[::-1])


''' 퀴즈영역
# word = input("단어를 입력하세요(거꾸로 읽어도 같은단어인지 확인) : ").replace(' ', '').lower()
word = 'Was it a car or a cat I saw'.replace(' ', '').lower()
print(word)
revers_word = ''
for w in word:
    revers_word = w + revers_word
if word == revers_word:
    print("True")
else:
    print("False")

if word == word[::-1]:
    print("True")
else:
    print("False")
'''

# +옵션) 문장 회문 : 공백과 대소문자를 무시하고 판별
# 예) 'Was it a car or a cat I saw' → True



# 문제2) 2-gram
# 문자열 'Hello' 를 2글자씩 묶어 출력하세요.
# He
# el
# ll
# lo

word2 = 'Hello'
print(word2[0], word2[1],sep='')
print(word2[1], word2[2],sep='')
print(word2[2], word2[3],sep='')
print(word2[3], word2[4],sep='')
print(word2[0:2])
print(word2[1:3])
print(word2[2:4])
print(word2[3:5])

for i in range(len(word2)-1):
    print(word2[i:i+2])
for i in range(len(word2)-1):
    print(word2[i], word2[i+1], sep='')

''' 퀴즈 영역
str2 = 'Hello'
for w in range(len(str2)-1):
    print(str2[w:w+2])
'''

# 문제3) 단어 N-gram
# 문장과 숫자 n 을 입력 받아서 단어 단위 n-gram 을 출력하세요.
# 입력 예) this is python script / 3
# 출력 예)
# this is python
# is python script

inp3 = 'this is python script nice geat good / 4'
inp3_s = inp3.split(' / ') # .split('/').strip()
print(inp3_s)

words = inp3_s[0].split()
n = int(inp3_s[1])
print(words, n)

for i in range(len(words)-n+1):
    print(' '.join(words[i:i+n]))
    # for j in range(n):
    #     print(words[i+j], end=' ')
    # print()

'''
# inp = input("문장과 단어 단위 숫자 입력(문장/숫자) : ")
inp = 'this is python script / 3'
split_inp = inp.replace('/', '').split()
num = int(split_inp.pop(-1))
print(split_inp)
for w in range(len(split_inp)):
    if len(split_inp[w:w+num]) >= num:
        print(' '.join(split_inp[w:w+num]))
'''

# 문제4) 파일에서 회문만 골라내기
# words.txt 파일에 단어를 한 줄에 하나씩 저장한 뒤
# 파일을 읽어서 회문인 단어만 출력하세요.

# words.txt 파일은 아래 코드를 실행하여 생성하세요.
with open('words.txt', 'w', encoding='utf-8') as f:
    f.write('apache\ndecal\ndid\nneep\nnoon\nrefer\nriver\n')

# 파일 읽기
# 줄단위 단어단위로 회문 비교 ::-1

with open('words.txt', 'r', encoding='utf-8') as f:
    for line in f:
        # print(line.strip())
        word = line.strip()
        if word == word[::-1]:
            print(word)


''' 퀴즈영역
with open('words.txt', 'w', encoding='utf-8') as f:
    f.write('apache\ndecal\ndid\nneep\nnoon\nrefer\nriver\n')

with open('words.txt', 'r', encoding='utf-8') as f:
    for i in f:
        word = i.strip()
        if word == word[::-1]:
            print(word)
'''
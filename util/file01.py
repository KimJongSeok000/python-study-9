
# 파일 입출력

# 파일에 작성하기
# 읽기/쓰기 모드

# open(파일명, 모드, encoding)  -  utf-8
# 읽기 'r', 쓰기 'w', 추가 이어쓰기 'a'

# 현재 이 파이썬을 실행하는 위치경로가 기준 경로가 됨
file01 = open("hello.txt", 'w', encoding='utf-8')
file01.write("Hello World")
file01.write("Hello Python")
file01.write("Hello file")
file01.close()

file02 = open("hello.txt", 'r', encoding='utf-8')
s2 = file02.read()
print(s2)
file02.close()

# with 문 -> 해당 블록 실행문이 끝나면 자동으로 close까지 해줌
with open("hello.txt", 'r', encoding='utf-8') as file03:
    print(file03.read())

with open("hello2.txt", 'w', encoding='utf-8') as file04:
    for i in range(5):
        file04.write(f"Hello World {i} \n")

lines = ['핼로\n', '안녕\n', '잘가\n']
with open("hello2.txt", 'w', encoding='utf-8') as file04:
    file04.writelines(lines)

# append - 추가하다, 이어쓰기
with open("hello2.txt", 'a', encoding='utf-8') as file04:
    file04.write("이건 a로 추가한 라인\n")

with open("hello2.txt", 'r', encoding='utf-8') as file04:
    line = file04.readline() # 한줄씩 읽어오기
    # print(line)
    while line != '':
        print(line, end='')
        line = file04.readline()

with open("hello2.txt", 'r', encoding='utf-8') as file04:
    for line in file04:
        print(line, end="")

with open("hello2.txt", 'r', encoding='utf-8') as file04:
    lines = file04.readlines()
    print(lines)

# csv 확장자 형태 파일로 저장   값,값,값    값|값|값

scores = [['가이름', 90, 95], ['나이름', 80, 85]]
with open("scores.csv", 'w', encoding='utf-8') as file05:
    file05.write('이름,국어,영어\n')
    for score in scores:
        file05.write(f'{score[0]},{score[1]},{score[2]}\n')

with open("scores.csv", 'r', encoding='utf-8') as file05:
    header = file05.readline()
    for line in file05:
        print(line.split(','))

# readlines() -> 리스트로 불러옴
# '\n' replace('\n', '')    strip('\n')

# 파이썬 작성한 내용을 파일에 바이너리 형태로 읽기/쓰기 - 잘 사용하지 않음
# 'wb' 'rb'

import pickle

data = {'name':'홍길동', "age":25, "skills":['python', 'sql']}
with open('data.p', 'wb') as fileb:
    pickle.dump(data, fileb)

with open('data.p', 'rb') as fileb:
    load_data = pickle.load(fileb)
    print(load_data)

# 파일 정리
import os
# os.remove("파일명")
# files = ['hello.txt', 'hello2.txt', 'scores.csv', 'data.p']
# for name in files:
#     os.remove(name)
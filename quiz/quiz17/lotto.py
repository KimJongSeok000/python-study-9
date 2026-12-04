# - make_numbers(count=6) : 1~45 중 중복 없는 번호를 정렬해서 반환
# - check(my, win) : 맞은 개수 반환

import random

def make_numbers(count=6):
    return sorted(random.sample(range(1, 46), count))
    # result = []
    # while True:
    #     n = random.randint(1, 45)
    #     if n not in result:
    #         result.append(n)
    #     if len(n)==6:
    #         break
    # for i in range(6):        
    #     n = random.randint(1, 45)
    #     if n not in result:
    #         result.append(n)
    # return result
def check(my, win):
    my = set(my)
    win = set(win)
    result = my&win
    return len(result)
    count = 0
    # for n in my:
    #     if n in win:
    #         count +=1
    # return len(set(my) & set(win))
# [파이썬 퀴즈13 - 함수]

# 문제1)
# 정수를 받아서 짝수면 True, 홀수면 False 를 반환하는 함수 is_even 을 만드세요.

def is_even(n):
    result = (n%2 ==0)
    return result
print(is_even(4), is_even(5))


''' 퀴즈영역
def is_even(n):
    print(n%2 ==0)
is_even(2)
is_even(3)
is_even(121)
'''

# 문제2)
# 리스트를 받아서 (최솟값, 최댓값, 평균) 을 반환하는 함수 get_stats 를 만드세요.
# min, max, sum 함수를 사용하지 않고 반복문으로 구현하세요.

def get_stats(n_list):
    smallest = n_list[0]
    largest = n_list[0]
    total = 0
    for n in n_list:
        if n < smallest:
            smallest = n
        if n > largest:
            largest = n
        total = total + n
    avg = total/len(n_list)
    return smallest, largest, avg

sm, lg, avg = get_stats([10, 20, 50, 75, 95, 100])
print(sm, lg, avg)
list1 = [100, 50, 60, 10, 20, 50, 70, 95, 100]
sm, lg, avg =get_stats(list1)
print(sm, lg, avg)

''' 퀴즈영역 - 최대/최소값 변수 지정시 0말고 처음 오는 값으로 지정, 프린트(함수(변수))로 바로 출력시 튜플형태로 나옴
inp2 = [1, 2, 3, 4, 5, 6]
print(inp2)
def get_stats(nums):
    min2 = 0
    max2 = 0
    total = 0
    for n in nums:
        if min2 > n:
            min2 = n
        if max2 < n:
            max2 = n
        total += n
    avg = total/len(inp2)
    return(min2, max2, avg)
print(get_stats(inp2))
'''


# 문제3)
# 시간(0~23)을 받아서 식사 구분을 반환하는 함수 get_meal 을 만드세요.
# 6~10시 아침 / 11~14시 점심 / 17~20시 저녁 / 21~23시 야식 / 그 외 금식

def get_meal(time):
    if 6 <= time <= 10:
        return "아침"
    elif 11 <= time <= 14:
        return "점심"
    elif 17 <= time <= 20:
        return '저녁'
    elif 21 <= time <= 23:
        return '야식'
    else:
        return "금식"
for h in [4, 7, 12, 16, 19, 22, 24]:
    print(h, get_meal(h))

'''
input_time = 22
def get_meal(time):
    if 6 <= time <= 10:
        return "아침"
    elif 11 <= time <= 14:
        return "점심"
    elif 17 <= time <= 20:
        return '저녁'
    elif 21 <= time <= 23:
        return '야식'
    else:
        return "금식"
print(get_meal(input_time))
'''


# 문제4)
# 점수를 여러 개 받아서(가변 인수) 평균을 반환하는 함수 average 를 만드세요.
# 키워드 인수 digits 로 소수점 자리수를 지정할 수 있게 하고, 기본값은 1 입니다.
# average(90, 85, 77) → 84.0
# average(90, 85, 77, digits=2) → 84.0

def average(*nums, digits=1):
    avg = sum(nums)/len(nums)
    return round(avg, digits)

print(average(90, 85, 77))
print(average(90, 85, 77, digits=2))
print(average(90, 85, 77, 70, 66, 56, 71, 80))
print(average(90, 85, 77, 70, 66, 56, 71, 80, digits=2))
print(average(90, 85, 77, 70, 66, 56, 71, 80, digits=4))

'''
def average(*nums, digits=1):
    avg = round(sum(nums)/len(nums), digits)
    return avg
print(average(90, 85, 77))
print(average(90, 85, 77, digits=2))
'''
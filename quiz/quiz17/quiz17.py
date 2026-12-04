# [파이썬 퀴즈16 - 예외 처리 / 모듈]


# 문제1)
# 두 숫자와 연산자(+, -, *, /)를 입력 받아서 계산 결과를 출력하는 계산기를 만드세요.
# - 숫자가 아닌 값을 입력하면 '숫자를 입력하세요'
# - 0으로 나누면 '0으로 나눌 수 없습니다'
# - 지원하지 않는 연산자면 직접 ValueError 를 발생시켜 '지원하지 않는 연산자' 출력
# 'q' 를 입력할 때까지 반복합니다.
# 입력 예) 10 / 3

while True:
    inp = input("계산식 입력(ex 1 + 3)(q:종료)")
    if inp == 'q':
        print('종료합니다')
        break
    try:
        x, op, y = inp.split()
        x = int(x)
        y = int(y)
        if op == '+':
            result = x + y
        elif op == '-':
            result = x - y
        elif op == '*':
            result = x * y
        elif op == '/':
            result = x / y
        else:
            raise ValueError('지원하지 않는 연산자')
        print(f'{x}{op}{y}={result}')
    except ValueError as e:
        # if str(e) == "지원하지 않는 연산자":
        if e.args[0] == "지원하지 않는 연산자":
            print(e)
        else:
            print('숫자를 입력하세요')
    except ZeroDivisionError:
        print("0으로 나눌 수 없습니다")
    except Exception as e:
        print(e)
    # except Exception as e: # 무슨 에러인지 확인용
    #     print(e)
    #     print(type(e))
    #     print(type(e).__name__)



''' 퀴즈 영역
while True:
    calc = input("두 숫자와 연산자를 입력 : ")
    if calc == 'q':
        break
    try:
        p = calc.split()
        a, oper, b = p
    except ValueError:
        print("숫자를 입력해주세요")

    try:
        x = int(a)
        y = int(b)
        if oper == '+':
            result = x + y
        elif oper == '-':
            result = x - y
        elif oper == '*':
            result = x * y
        elif oper == '/':
            result == x / y
        else:
            raise ValueError("지원하지 않는 연산자")
        print("결과 :", result)    
    except ZeroDivisionError:
        print("0으로 나눌 수 없습니다")
    except ValueError as e:
        print("지원하지 않는 연산자")
'''


# 문제2)
# quiz16 폴더에 lotto.py 모듈을 만들고
# - make_numbers(count=6) : 1~45 중 중복 없는 번호를 정렬해서 반환
# - check(my, win) : 맞은 개수 반환
# quiz16.py 에서 import 해서 5게임을 만들고 당첨 번호와 비교한 결과를 출력하세요.

import lotto

win = lotto.make_numbers()
print('1등 당첨 번호 : ', win)
for i in range(5):
    my = lotto.make_numbers()
    result = lotto.check(my, win)
    print("내가 뽑은 번호:", my, "일치하는 개수:", result)
    if result == 3:
        print("5000원")
    elif result == 4:
        print("5만원")
    elif result > 4:
        print("큰거 당첨")

''' 퀴즈영역
check_numbers = lotto.make_numbers()
print(check_numbers)

for i in range(1, 6):
    my_numbers = lotto.make_numbers()
    match_count = lotto.check(my_numbers, check_numbers)
    print(f'내 번호 : {my_numbers} 맞은 개수 : {match_count}')
'''
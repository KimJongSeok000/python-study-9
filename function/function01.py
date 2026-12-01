# 함수

# 함수정의 - def 함수명():
def hello():
    print("Hello World!")

# 함수 호출
hello()

# bye() - 함수의 정의 이전에서 호출 할 수 없다(js는 가능하지만 파이썬은 불가능)
def bye():
    print("byebye~")
bye()

# 빈 함수 - pass 사용. 아무 코드도 없으면 에러 발생
def empty():
    pass
# def add():    - 에러발생 IndentationError: expected an indented block after function definition on line 18

def add(a, b): #매개변수(parameter) 있는 함수
    print(a + b)
add(10, 20) # 인수(argument) - 변수라고 부르지만 공식 용어는 인수
add(1.5, 2.5)
add("안녕", "하세요")
# add(50, "원")     - 에러 발생 TypeError: unsupported operand type(s) for +: 'int' and 'str'

# docstrin - 함수 설명(함수 첫줄 문자열). 함수에 커서를 올리면 입력한 설명이 뜸
def multiply(a, b):
    """a, b 두 수를 곱해서 출력하는 함수"""
    print(a * b)
multiply(3, 5)
print(multiply.__doc__) # 함수 설명 접근
help(multiply) # 함수의 기능과 구조를 알려줌

# return이 있는 함수
def add2(a, b):
    return a+b
r1 = add2(10, 20)
print(r1)
print(add2(10, 20) + 50)
r2 = add(5, 6)
print(r2) # None - return이 없기 때문

# 함수 내부에서 return은 바로 반환하고 함수를 종료
def check(n):
    if n < 0:
        return '음수'
    print(n)
    return '0 또는 양수'
    print(n, 'return 뒤')
print(check(-5), check(10))

# 함수에 값 여러개 반환
def add_sub(a, b):
    return a+b, a-b
print(add_sub(5, 3)) # 튜플 형태
add, sub = add_sub(5, 3)
print(add ,sub) # 구조분해할당

# 함수 호출
# 해당 함수 실행으로 이동 -> 함수 실행이 모두 끝나면 함수를 호출했던 위치로 돌아와서 이어서 실행
def mul(a, b):
    c = a*b
    return c

def add_mul(a, b):
    c = a + b
    d = mul(a, b)
    return c, d

print(add_mul(4, 6))

# BMI 지수 계산 함수
def bmi(weight, height_cm):
    h = height_cm / 100
    return round(weight / (h*h), 1)
print(bmi(75, 175))
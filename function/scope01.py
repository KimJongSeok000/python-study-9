# 범위(scope)  지역변수, 전역번수
# 전역변수 : 범위 없이 선언한 변수
x = 19
def foo():
    print("foo() x:", x)
foo()
print("전역 x:", x)

# 함수 지역 내의 변수
def bar():
    y = 20
    print("bar() y:", y)
bar()
# print("전역 y:", y) - bar 함수내의 지역변수이기에 접근 불가. NameError: name 'y' is not defined

# 함수 내부에 지역변수 이름이 전역변수와 같은 경우
x = 10
def change():
    x = 20
    print("change() x:", x)
change()
print("전역 x:", x)

# global 키워드 사용
count = 0
def increase():
    global count
    count += 1
increase()
increase()
print("전역 count:", count)

# 함수는 매개변수와 리턴이 있으므로 global은 비추천
# (의존성이 있음, 전역에서 찾아야함, 직관성 떨어짐, 수정시 문제 발생확률 증가)
def increase2(count):
    return count+1
count = 0
count = increase2(count)
count = increase2(count)
count = increase2(count)
print("전역 count:", count)

# 리스트, 딕셔너리는 global 없이 접근 가능
cart = []
def add_item(item): # 매개변수도 함수내의 지역변수
    cart.append(item)
add_item('사과')
add_item('우유')
print('전역 cart:', cart)

# 함수 내부의 중첩 함수
def print_hello():
    hello = "hello"
    def print_message():
        print("message()")
        print(hello)
    print_message()
print_hello()
# print_message() - 함수 내의 함수라 지역내부에서만 가능. NameError: name 'print_message' is not defined

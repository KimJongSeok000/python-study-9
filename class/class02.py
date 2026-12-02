# 정적 속성, 정적 메소드
# 클래스속성, 클래스 메소드

# 클래스 속성 : 모든 인스턴스가 공유사용
class Person:
    count = 0 # 클래스 속성
    def __init__(self, name):
        self.name = name # 인스턴스 속성 (각 생성된 객체들이 독립적으로 보유함)
        Person.count += 1 # 클래스이름.속성
p1 = Person('제임스') # 생성할 때 마다 클래스 속성 Person.count가 1씩 증가
p2 = Person('마리아')
print(Person.count) # 2
p3 = Person('아담')
print(Person.count) # 3

class Bag:
    item = [] # 클래스 속성. 가방에 담긴 품목들 리스트
    def put(self, item):
        self.item.append(item) # 클래스 속성에 추가
    # __init__ 생략 - 생성자에서 할 일이 없으면 생략가능

b1 = Bag()
b1.put('책')
b2 = Bag()
b2.put('안경')
print(b1.item) # ['책', '안경'] -> 인스턴스객체.속성 -> self.item를 찾다가 없으면 클래스 속성 .item를 찾는다
print(b2.item) # ['책', '안경']
print(Bag.item) # 클래스 속성 접근

class Bag2:
    def __init__(self):
        self.item = [] # 인스턴스 속성. 각 가방마다 독립적으로 품목을 보유
    def put(self, item):
        self.item.append(item)

b3 = Bag2()
b3.put('텀블러')
b4 = Bag2()
b4.put('초코바')
print(b3.item) # ['텀블러']
print(b4.item) # ['초코바']
# print(Bag2.item) # AttributeError: type object 'Bag2' has no attribute 'item' -> 클래스 속성 없음

# 정적 메소드
class Calc:
    # 인스턴스 메소드
    def greeting(self):
        print("안녕 난 계산기야")
    @staticmethod
    def add(a, b): # self 매개변수 없이 선언
        print(a + b)
    @staticmethod # 데코레이터
    def mul(a, b):
        print(a * b)

Calc.add(10, 20)
Calc.mul(4, 6)

# Calc.greeting() - 인스턴스 메소드는 클레스명으로 호출 불가 
# TypeError: Calc.greeting() missing 1 required positional argument: 'self'
c1 = Calc()
c1.greeting() # c1 객체에게 greetin() 함수 호출

# 클래스 메소드 : 첫 매개변수 cls - 클래스 자신
class Person2:
    count = 0 # 클래스 속성
    def __init__(self, name): # 생성자
        self.name = name # 인스턴스 속성 name - 변수
        Person2.count += 1
    def greeting(self): # 인스턴스 메소드
        print("안녕 난 ", self.name, "입니다")
    @classmethod
    def print_count(cls): # cls 클래스 - 여기서 cls는 Person2 클래스를 의미
        print(f'Person2 {cls.count} 명 생성되었습니다.')
    @classmethod
    def create(cls, name): # 생성 패턴(Factory 패턴) - Person2라는 객체가 없어도 호출되며 생성하는 기능
        return cls(name)
    def create_instance(self, name):
        return Person2(name)

james = Person2('제임스')
Person2.print_count()
maria = Person2.create("마리아")
Person2.print_count()
print(maria.name) # 인스턴스 속성에 접근

'''
    정리
인스턴스 메소드     메소드(self)                    : 생성된 인스턴스 객체가 수행하는 기능
클래스 메소드       메소드(cls)     @classmethod    : 클래스 자체 속성을 활용해서 수행하는 기능
정적 메소드         메소드()        @staticmethod   : 인스턴스와 클래스 속성 관계없이 그냥 일반 함수
'''

# 한 계좌에서 거래당 처리 가능한 금액이 최대 100000000(1억)

# Account 관련된거 처리할때 쓸 함수
def valid_trade(money):
    return 0<= money <= 100000000
class Account:
    def __init__(self, balance):
        self.balance = balance
    def show_balane(self): # 인스턴스 메소드 - 각자 가진 잔액을 ㅠㅛ시
        print('잔액은 : ', self.balance)
    @staticmethod
    def valid_one_trade(amount):
        return 0<= amount <= 100000000

a1 = Account(5000)
a1.show_balane()
print(valid_trade(500000))
print(Account.valid_one_trade(500000)) # Account 관련 일회 금액 확인 - 정적 메소드로 좀 더 명확하게 표현
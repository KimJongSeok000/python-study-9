# 클래스 : 객체를 만드는 설계도
# 인스턴스 : 클래스 설계도로 부터 생성된 실체
# (인스턴스객체)

# 클래스 이름은 대문자로 시작 (CamelCase)
class Person:
    def greeting(self): # 매소드 : 클래스 안에 속한 함수, 매개변수는 self로 시작
        print("hello")

# greeting() 그냥 부르는 함수불가 -> 해당 클래스로 생성한 인스턴스 객체가 실행하는 함수
# NameError: name 'greeting' is not defined

# 인스턴스 객체 생성
james = Person()
james.greeting() # class Person에 속한 매소드
maria = Person()
maria.greeting()

print(type(james)) # <class '__main__.Person'>
print(type(maria)) # <class '__main__.Person'>

print(isinstance(james, Person)) # 이 변수가 Person 클래스 설계도로 만들어진 인스턴스인가? - True
print(isinstance(maria, Person)) # True

list1 = [1,2,3]
print(isinstance(list1, Person)) # False

# 자료형도 클래스다
list2 = list() # dict()
list2.append(10)
print(list2, type(list2), type("abc")) # [10] <class 'list'> <class 'str'>

# 클래스 : 설계도       속성, 기능(동작), 생성자
#                     변수, 함수,      함수(처음 생성할때 할 일)
class Person2:
    def __init__(self, name, age, address): # 생성자 - 객체.__init__ 호출X Person2() 생성 시점에 자동으로 호출
        self.name = name
        self.age = age
        self.address = address

    def greeting(self):
        print(f'안녕하세요. {self.name}입니다.')
    def introduction(self):
        print(f'저는 {self.age}살이고, {self.address}에 거주합니다.')

james = Person2('제임스', 30, '중앙동')
maria = Person2('마리아', 25, '남서동')
james.greeting()
james.introduction()
maria.greeting()
maria.introduction()

print(maria.name)
print(maria.age)
print(maria.address)

print(james.name)
james.age= 35

james.introduction() 

# 매소드 호출 - 내부에서 호출 self.매소드()
class Account:
    def __init__(self, owner, balance=0): # 계좌 소유주, 잔액
        self.owner = owner
        self.balance = balance
    def deposit(self, amount):
        self.balance += amount
        self.show()
    def withdraw(self, amount):
        if amount > self.balance:
            print("잔액이 부족합니다.")
            return
        self.balance -= amount
        self.show()
    def show(self):
        print(f'{self.owner} 계좌의 잔액: {self.balance:,} 원')

acc1 = Account('김사장', 50000)
acc1.show()
acc1.deposit(5000)
acc1.withdraw(90000)
acc1.withdraw(25000)
print(acc1.balance)

acc2 = Account('최사장')
acc2.show() # balance=0 기본값

# 비공개 속성 : __속성 (외부에서 접근 불가)
class wallet:
    def __init__(self, money):
        self.__money = money # 비공개 내부 속성
    def pay(self, amount):
        if amount > self.__money:
            print("돈이 부족합니다.")
            return
        self.__money -= amount
        print('남은돈 : ', self.__money)

w = wallet(50000)
w.pay(60000)
w.pay(30000)
# w.__money = 99000 # w.__money는 내부 속성인 __money에 접근한게 아니라 새로 생성된 속성이 된다
w.pay(90000)
print(w.__money) # 외부에서 접근 불가 - AttributeError: 'wallet' object has no attribute '__money'
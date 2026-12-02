# [추가문제]  14.5....

# 문제1) Person 클래스
# 사람을 표현하는 Person 클래스를 만드세요.
# - 속성 : 이름, 성별, 나이, 키, 몸무게, 직업, 혈액형, 건강상태, 수면중여부
# - 객체를 만들 때 이름, 나이, 키, 수면중여부만 받고, 나머지는 나중에 값을 넣을 수 있도록
# - 사람 두 명을 만들어서 속성을 출력하세요.
# ※ 매개변수 기본값을 활용합니다.

class Person:
    def __init__(self, name, age, height, is_sleep=False):
        self.name = name
        self.gender = None # 남|녀
        self.age = age
        self.height = height
        self.weight = 0
        self.jop = None
        self.blood_type = None
        self.health_condition = None # 점수나 단계로할지 방법이 정해지지 않음
        self.is_sleep = is_sleep
p = {'name':'이름', "gender":'뭐', 'age':0}
p1 = Person('가이름', 20, 180, True)
p1.gender = '남'
p1.weight = 60
p1.jop = "학생"
p1.blood_type = 'B'
p1.health_condition = '매우좋음'

p2 = Person("나이름", 35, 166)
# p2.gender = '남'
# p2.weight = 60
# p2.jop = "학생"
# p2.blood_type = 'B'
# p2.health_condition = '매우좋음'

print(p1.name, p1.age, p1.height, p1.blood_type, p1.is_sleep)
print(vars(p1))
print(vars(p2))

'''
class Person:
    def __init__(self, name=None, gender=None, age=None, height=None
                , weight=None, job=None, blood_type=None, health_condition=None, is_sleep=True):
        self.name = name
        self.gender = gender
        self.age = age
        self.height = height
        self.weight = weight
        self.job = job
        self.blood_type = blood_type
        self.health_condition = health_condition
        self.is_sleep = is_sleep
    def info_name(self):
        print('이름:', self.name)
    def info_gender(self):
        print("성별", self.gender)
    def info_age(self):
        print('나이', self.age)
    def info_height(self):
        print("키", self.height)
    def info_is_sleep(self):
        print("수면여부", self.is_sleep)
p1 = Person('사람1', '남성', 25, 178, is_sleep=True)
p2 = Person('사람2', '여성', 27, 155, is_sleep=False)
p1.info_name()
p1.info_gender()
p1.info_age()
p1.info_height()
p1.info_is_sleep()
p2.info_name()
p2.info_gender()
p2.info_age()
p2.info_height()
p2.info_is_sleep()
'''


# 문제2) Monitor 클래스
# - 속성 : 인치(inch), 제조사(company), 모델명(model)
# - 생성자에서 세 값을 모두 받아서 저장
# - print_info() : 아래 형태로 정보 출력
# 제조사:삼성 모델명:더프레임 인치:65인치
# 제조사:LG 모델명:올레드 인치:80인치
class Monitor:
    def __init__(self, inch, company, model):
        self.inch = inch
        self.company = company
        self.model = model
    def print_info(self):
        print(f'제조사:{self.company} 모델명:{self.model} 인치:{self.inch}인치')
m1 = Monitor(65, "삼성", "더프레임")
m1.print_info()
m2 = Monitor(company="LG", model="올래드", inch=80)
m2.print_info()


# 문제3) TV 클래스
# 아래 실행 코드가 동작하도록 TV 클래스를 만드세요.
# my_tv = TV('LG', 2021, 43)
# my_tv.show()                → LG제품 2021년형 43인치 TV

class TV:
    def __init__(self, company, year, inch):
        self.company = company
        self.year = year
        self.inch = inch
    def show(self):
        print(f'{self.company}제품 {self.year}년형 {self.inch}인치 TV')
my_tv = TV('LG', 2021, 43)
my_tv.show()


# 문제4) 도형 클래스
# 아래 실행 코드가 동작하도록 Circle, Rectangle, Triangle 클래스를 만드세요.
# circle = Circle()
# circle.set_radius(5)
# print('넓이 :', circle.get_area())       # 반지름 * 반지름 * 3.14

class Circle:
    def __init__(self):
        self.radius = 0
    def set_radius(self, radius):
        self.radius = radius
    def get_area(self):
        return self.radius * self.radius * 3.14
circle = Circle()
circle.set_radius(5)
print('넓이 :', circle.get_area())       # 반지름 * 반지름 * 3.14

# rec = Rectangle(10, 5)
# print('넓이 :', rec.get_area())          # 밑변 * 높이

class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height
    def get_area(self):
        return self.width * self.height
rec = Rectangle(10, 5)
print('넓이 :', rec.get_area())          # 밑변 * 높이

# tri = Triangle()
# tri.set_size(6, 8)
# print('넓이 :', tri.get_area())          # 밑변 * 높이 / 2

class Triangle:
    def __init__(self):
        self.width = 0
        self.height = 0
    def set_size(self, width, height):
        self.width = width
        self.height = height
    def get_area(self):
        return (self.width * self.height)/2
tri = Triangle()
tri.set_size(6, 8)
print('넓이 :', tri.get_area())          # 밑변 * 높이 / 2

# [파이썬 퀴즈16 - 클래스]


# 문제1) 두 점 사이의 거리 구하기
# x, y 좌표를 속성으로 가지는 Point2D 클래스를 만들고
# 두 점 사이의 거리를 구하는 메서드 distance(other) 를 만드세요.
# p1 = Point2D(30, 20), p2 = Point2D(60, 50) → 42.42...
# (피타고라스 정리 : sqrt(a² + b²), math.sqrt 사용)

import math
class Point2D:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    def distance(self, other):
        # long_x = self.x - other.x
        # long_y = self.y - other.y
        # return math.sqrt(long_x**2 + long_y**2)
        a = self.x - other.x
        b = self.y - other.y
        c = math.sqrt(a*a + b*b)
        return c
p1 = Point2D(30, 20)
p2 = Point2D(60, 50)
print(p1.distance(p2))
print(p2.distance(p1))


# 문제2) 학생 성적 관리
# Student 클래스
# - 속성 : name, scores(딕셔너리 {'국어': 90, ...})
# - 메서드 : total(), average(), grade()  (평균 90 이상 A, 80 이상 B, 70 이상 C, 나머지 F)
# 학생 3명을 만들어 이름, 평균, 학점을 출력하세요.

class Student:
    def __init__(self, name, scores):
        self.name = name
        self.scores = scores
        self.student_sum = 0
        self.student_avg = 0
    def total(self):
        return sum(self.scores.values())
    def average(self):
        return self.total()/len(self.scores)
    def grade(self):
        # avg = self.average() 로 좀 더 짧게 가능
        if self.average() >= 90:
            return "A"
        elif self.average() >= 80:
            return "B"
        elif self.average() >= 70:
            return "C"
        else : return "F"
s1 = Student('s1', {'국어':80, '영어':70, '수학':50})
s2 = Student('s1', {'국어':88, '영어':41, '수학':95})
s3 = Student('s1', {'국어':90, '영어':85, '수학':100})
print(s1.name, s1.average(), s1.grade())
print(s2.name, s2.average(), s2.grade())
print(s3.name, s3.average(), s3.grade())


# 문제3) 상속
# Animal 클래스 (속성 name, 메서드 speak() → '...')
# Dog, Cat 클래스가 Animal 을 상속받아 speak() 를 오버라이딩 하세요.
# Dog → '멍멍', Cat → '야옹'
# 리스트에 여러 동물을 넣고 반복문으로 '이름: 울음소리' 를 출력하세요.

class Animal:
    def __init__(self, name):
        self.name = name
    def speak(self):
        return '...'
class Dog(Animal):
    def speak(self):
        return '멍멍'

class Cat(Animal):
    def speak(self):
        return '야옹'
a_list = [Dog('개1'), Cat("야용1"), Dog('멍2'), Cat('냥3'), Animal("동물5")]
for a in a_list:
    print(f'{a.name}: {a.speak()}')
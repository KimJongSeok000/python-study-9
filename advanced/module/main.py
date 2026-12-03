
# 모듈 가져오기
import square
print(square.base)
print(square.square(5))

# import person - 클래스 접근 x
from person import Person
p1 = Person("이름", 50)
print(vars(p1))
print(p1.name)
p1.greeting()

import hello # 모듈로 import 해서 활용
print(__name__) # __main__
print(hello.add(20, 30))

# __main__실행 주체는 main.py

# import calcpkg - 최상단만 가져오기
# print(calcpkg.operation.add(30,44))
# print(calcpkg.geometry.r_area(4,5))

# import calcpkg.operation - 일부만 가져오기
# print(calcpkg.operation.add(30,40))

from calcpkg.operation import add
print(add(34,55))

from calcpkg.geometry import t_area
print(t_area(4,5))
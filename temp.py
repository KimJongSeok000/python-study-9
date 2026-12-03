
# ■ 변수와 연산
# 1. 다음 코드를 실행한 뒤 n의 값은?
n = 50
n -= 8
n //= 4
n *= 3
print(n) # 30

# 2. 다음 코드의 출력 결과는?
p, q, r = 'a', 'b', 'c'
p, q, r = r, p, q
print(p, q, r) # c a b

# 3. 다음 코드의 출력 결과는?
k = m = 5
k += 1
print(k, m) # 6 5

# ■ 입력: input, split, map
# 4. 다음 코드의 출력 결과는?
y, mo, d = map(int, "2026-11-24".split('-'))
print(mo + d) # 11+24 = 35

# 5. print(len(" 사과 배 감 ".split())) 의 결과는? (공백 개수에 주의)
print(len(" 사과 배 감 ".split())) # [사과, 배, 감] ->len은 3

# 6. 두 정수를 콤마로 입력받아(예: 7,3) 아래처럼 출력하는 코드를 쓰세요.
# 7을 3로 나누면 몫 2, 나머지 1
print(f'몫 {7//3}, 나머지 {7%3}')

# ■ 출력: print, sep, end, f-string
# 7. 다음 두 줄의 출력 결과는?
print('A', 'B', sep='*', end='#')
print('C')
# A*B#C

# 8. print(3, 4, sep='\n', end='끝\n') 의 출력 결과를 줄 단위로 쓰세요.
print(3, 4, sep='\n', end='끝\n')
'''
3
4끝
'''
## \n은 단순 줄바꿈이며 공백인 한 줄을 추가하지 않는다.


# 9. 다음 두 줄의 출력 결과는?
print(f'{7/3:.2f}') ## .2f는 소수점 2자리까지 표시(소수점 3자리에서 반올림)
# 2.33
h, mi = 9, 5
print(f'{h:02d}:{mi:02d}') ## 02d는 2자리수를 맞추며 빈 자리를 0으로 채운다는 의미
# 09:05

# 10. yy, mm, dd = 2026, 1, 7 일 때 sep을 사용해 2026.01.07 로 출력하는 코드를 쓰세요. (f-string 사용 금지)
yy, mm, dd = 2026, 1, 7
print(yy, ".0", mm, ".0", dd, sep='')

# ■ bool, 비교·논리 연산자
# 11. print(3 < 5 < 4, not (3 == 3.0)) 의 결과는?
print(3 < 5 < 4, not (3 == 3.0)) # False False

# 12. print(0 or 'B', 'A' and 'C') 의 결과는?
print(0 or 'B', 'A' and 'C') # B C

# 13. print(bool('0'), bool(0.0), bool([0])) 의 결과는?
print(bool('0'), bool(0.0), bool([0])) # False False False X - True False True

# 14. t = 15 일 때 print(t % 2 == 1 and t > 10) 의 결과는?
t = 15
print(t % 2 == 1 and t > 10) # True

# ■ 문자열
# 15. 다음 코드의 출력 결과는?
s = 'ab' * 2 + 'c'
print(s, len(s)) # ababc 5

# 16. 다음 두 줄의 출력 결과는?
print('C:\\temp\\new') # C:\temp\new
print(len('가\t나\n')) # 4 - 이스케이프 문자를 공백이 아니라 하나의 특수한 문자로 인식함

# 17. print('py' in 'Python', 'Py' in 'Python') 의 결과는?


# ■ 리스트, 튜플, range
# 18. print(list(range(20, 5, -5))) 의 결과는?
# 19. v = 1, 일 때 print(type(v), len(v)) 의 결과는?
# 20. 다음 코드의 출력 결과는?
# nums = [5, 6, 7]
# a, b, c = nums
# nums[0] = 50
# print(a)

# ■ 시퀀스 공통 기능
# 21. print(len([1, [2, 3], 'four'])) 의 결과는?
# 22. w = 'banana' 일 때 print(w[1] + w[-2] + w[3]) 의 결과는?
# 23. print(list(range(1, 4)) + [4] * 2) 의 결과는?

# ■ 슬라이스
# ※ 24~25번은 data = [3, 6, 9, 12, 15, 18, 21] 을 씁니다.
# 24. print(data[1:-1:2]) 의 결과는?
# 25. print(data[::-2]) 의 결과는?
# 26. code = 'A2026-0815-K' 에서 '0815' 를 "음수 인덱스"로 슬라이스해서 꺼내는 코드를 쓰세요.
# 27. 다음 코드의 출력 결과는?
# m = [1, 2, 3, 4, 5]
# m[1:4] = ['x']
# print(m)

# ■ 딕셔너리
# 28. 다음 코드의 출력 결과는?
# sc = {'kor': 80, 'eng': 75}
# sc['eng'] += 10
# sc['math'] = sc.get('math', 0) + 90
# print(sc)
# 29. 다음 코드의 출력 결과는?
# d = {1: 'a', True: 'b', 'x': 'c', 'x': 'd'}
# print(len(d), d[1])
# 30. 다음 코드의 출력 결과는?
# c = dict(zip(['r', 'g', 'b'], [255, 128, 0]))
# c['b'] += 64
# print(c, 'a' in c)
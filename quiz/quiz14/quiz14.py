
# [파이썬 퀴즈14 - 함수 응용]

# 문제1)
# 재귀 함수로 1부터 n 까지의 합을 구하는 함수 sum_to 를 만드세요.

# 반복문 방식
total = 0
n = 5
for i in range(1, n + 1):
    total += i

# 재귀함수는 끝나는 조건이 있어야한다
def sum_to(n):
    if n == 1:
        return 1
    return n + sum_to(n-1)
print(sum_to(5))

for i in range(1, 6):
    print(sum_to(i))

''' 퀴즈영역
def sum_to(n):
    if n == 1:
        return 1
    return n + sum_to(n-1)
print(sum_to(10))
'''


# 문제2)
# 재귀 함수로 거듭제곱 power(base, exp) 를 만드세요. (** 연산자 사용하지 않기)
# power(2, 10) → 1024

# print(2 ** 10)
def power(base, exp): # 2, 10 -> 2를 10번 곱해야한다.
    if exp == 1:
        return base
    return base * power(base, exp-1)
print(power(2, 10))
print(power(3, 6))

''' 퀴즈영역
def power(base, exp):
    if exp == 0:
        return 1
    return base * power(base, exp-1)
print(power(2, 10))
'''


# 문제3)
# files = ['font', '1.png', '10.jpg', '11.gif', '2.jpg', '3.png', 'table.xslx', 'spec.docx']
# - filter 와 lambda 로 이미지 파일(.jpg, .png, .gif)만 출력하세요.
# - map 과 lambda 로 확장자만 뽑은 리스트를 출력하세요. (확장자가 없으면 '없음')

files = ['font', '1.png', '10.jpg', '11.gif', '2.jpg', '3.png', 'table.xslx', 'spec.docx']
file = '2026.11.11.gif'
print(file.split('.')[-1] in ['jpg', 'png', 'gif'])
filter(lambda f: f.split('.')[-1] in ['jpg', 'png', 'gif'], files)
image_files = list(filter(lambda f: f.split('.')[-1] in ['jpg', 'png', 'gif'], files))
print(image_files)
image_files2 = list(filter(lambda f: f.endswith(('.jpg', '.png', '.gif')), files))
print(image_files2)

ext_files = list(map(lambda f : f.split('.')[-1] if '.' in f else "없음", files))
print(ext_files)
ext_files2 = list(map(lambda f: f.split('.')[-1] if len(f.split('.'))>1 else "없음" ,files))
print(ext_files2)
ext_files3 = list(map(lambda f: f.split('.')[-1] if f.find('.') != -1 else "없음" ,files))
print(ext_files3)

'''퀴즈영역 - 확장자 접근이라 [-1]로 접근 가능
files = ['font', '1.png', '10.jpg', '11.gif', '2.jpg', '3.png', 'table.xslx', 'spec.docx']
image_files = list(filter(lambda f: '.jpg' in f or '.png' in f or '.gif' in f, files))
print(image_files)
exts = list(map(lambda e: e.split('.')[1] if len(e.split('.'))>1 else "없음" ,files))
print(exts)
'''

# 문제4)
# products = [
#     {'name': '노트북', 'price': 1200000, 'stock': 3},
#     {'name': '마우스', 'price': 25000, 'stock': 0},
#     {'name': '키보드', 'price': 89000, 'stock': 12},
#     {'name': '모니터', 'price': 300000, 'stock': 5},
# ]
# - 재고가 있는 상품만 가격이 비싼 순서로 이름을 출력하세요.
# - 전체 재고 금액(가격 x 재고)의 합을 출력하세요.

products = [                                         
    {'name': '노트북', 'price': 1200000, 'stock': 3},
    {'name': '마우스', 'price': 25000, 'stock': 0},  
    {'name': '키보드', 'price': 89000, 'stock': 12}, 
    {'name': '모니터', 'price': 300000, 'stock': 5},
]

products_stock = list(filter(lambda p: p['stock'] > 0, products)) # 재고가 0인 상품 제외
print(products_stock)
product_sort = sorted(products_stock, key=lambda p: p['price'], reverse=True)
print(product_sort)
print([p['name'] for p in product_sort])

for p in product_sort:
    print(p['name'])

total = 0
for p in products:
    total = total + p['price'] * p['stock']
print(total)
print(f'{total:,}원')

total2 = sum(map(lambda p: p['price'] * p['stock'], products))
print(f'{total2:,}원')

total3 = sum(p['price'] * p['stock'] for p in products)
print(f'{total3:,}원')

''' 퀴즈영역
soreted_products = [p['name'] for p in sorted(products, key=lambda p: p['price'], reverse=True) if p['stock'] > 0]
print('가격이 비싼 순서(재고있음)', soreted_products)
total_stock_value = sum(map(lambda p: p['price'] * p['stock'], products))
print('전체 재고 금액:', total_stock_value)
'''

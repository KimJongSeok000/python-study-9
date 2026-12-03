
print('hello.py 모듈입니다')
print('hello.py __name__', __name__)

def add(a, b):
    return a+b

# hello.py 파일을 직접 실행했을때에만 작동. 다른 곳에서 불러오면 실행 불가
if __name__ == '__main__': # 해당 파일로 실행중이냐는 뜻
    print('hello.py 직접 실행')
    print(add(10, 20))

#1. all #모든 값이 참인지 확인
print(all([1, 2, 3]))  # True
print(all([1, 0, 3]))  # False


#2. any #하나라도 참인지 확인
print(any([0, "", None]))  # False
print(any([0, "Hello", None]))  # True


#3. bin
print(bin(10))  # '0b1010'
print(bin(255))  # '0b11111111'
print(int('0b1010', 2))  # 10 (REVERSE)
#주의 : 0b로 시작함
print((bin(1000)[2:])) #0b 제거


#4. hex
print(hex(255))  # '0xff'
print(hex(4095))  # '0xfff'
print(int('0xff', 16))  # 255 (REVERSE)
#주의 : 0x로 시작함
print((hex(4095)[2:])) #0x 제거


#5. oct
print(oct(8))  # '0o10'
print(oct(64))  # '0o100'
print(int('0o10', 8))  # 8 (REVERSE)
#주의 : 0o로 시작함
print((oct(64)[2:])) #0o 제거


#6. dir(별로 필요없어 보인다)
print(dir([1, 2, 3]))  # List methods
print(dir({"a": 1, "b": 2}))  # Dict methods


#7. divmod
print(divmod(10, 3))  # (3, 1) -> 몫과 나머지 튜플로 반환


#8. enumerate
seasons = ['Spring', 'Summer', 'Fall', 'Winter']
print(enumerate(seasons))  # enumerate object -> 리스트의 인덱스와 값을 튜플의 리스트로 반환
print(list(enumerate(seasons)))  # [(0, 'Spring'), (1, 'Summer'), (2, 'Fall'), (3, 'Winter')]
print(list(enumerate(seasons, start=1)))  # [(1, 'Spring'), (2, 'Summer'), (3, 'Fall'), (4, 'Winter')]
for index, season in enumerate(seasons):
    print(index, season)


#9. eval #문자열 내의 수식을 실행함
expr = "3 + 5 * 2"
result = eval(expr)
print(result)  # 13


#10. exec(별로 필요없어 보인다) #문자열 내의 파이썬 코드를 실행함
code = """
for i in range(5):
    print(i)
"""
exec(code)


#11. filter
def is_even(n):    return n % 2 == 0
numbers = [1, 2, 3, 4, 5, 6]
even_numbers = list(filter(is_even, numbers)) #filter(함수, 반복가능한 객체(list, dict, set, str, bytes, tuple, range))
print(even_numbers)  # [2, 4, 6]
new_even_numbers = list(filter(lambda x: x % 2 == 0, numbers)) #람다 함수 사용


#12. id(별로 필요없어 보임) #객체의 고유 주소 반환
a = 42
print(id(a))  # a의 메모리 주소 출력


#13. isinstance #객체가 특정 클래스의 인스턴스인지 확인
print(isinstance(42, int))  # True
print(isinstance("Hello", str))  # True


#14. map
def square(n):    return n * n
numbers = [1, 2, 3, 4, 5]
squared_numbers = list(map(square, numbers)) #map(함수, 반복가능한 객체(list, dict, set, str, bytes, tuple, range))
print(squared_numbers)  # [1, 4, 9, 16, 25]
new_squared_numbers = list(map(lambda x: x * x, numbers)) #람다 함수


#15. ord
print(ord('A'))  # 65
print(ord('a'))  # 97


#16. chr
print(chr(65))  # 'A'
print(chr(97))  # 'a'


#17. range
print(type(range(5)))  # <class 'range'>
print(list(range(5)))  # [0, 1, 2, 3, 4]
print(list(range(1, 10, 2)))  # [1, 3, 5, 7, 9]
print(list(range(10, 0, -2)))  # [10, 8, 6, 4, 2]


#18. round #반올림
print(round(3.14159, 2))  # 3.14
print(round(2.675, 2))  # 2.67 (주의: 반올림 오차)
print(round(5.5))  # 6


#19. sorted #정렬된 리스트 반환
numbers = [5, 2, 9, 1, 5, 6]
print(sorted(numbers))  # [1, 2, 5, 5, 6, 9]
print(sorted(numbers, reverse=True))  # [9, 6, 5, 5, 2, 1]


#20. tuple
numbers = [1, 2, 3, 4, 5] #iterable 객체(list, dict, set, str, bytes, tuple, range)
numbers_tuple = tuple(numbers)


#21. zip #반복 가능한 객체의 요소들을 묶어 튜플의 리스트로 변환
names = ['Alice', 'Bob', 'Charlie']
ages = [25, 30, 35]
zipped = zip(names, ages) #튜플의 이터레이터 반환 #여러개도 가능
print(list(zipped))  # [('Alice', 25), ('Bob', 30), ('Charlie', 35)]


#22. open #파일 열기 및 생성
with open('example1', 'w') as f:
    f.write("Hello, World!\n")
    f.write("This is a test file.\n")

# 컴프티헨션 하기

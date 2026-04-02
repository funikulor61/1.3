import datetime
import os


def func1():
    print(func1.__name__)           #для вывода имени функции используем __name__

def func2():
    print(func2.__name__)

def func3():
    print(func3.__name__)

def func4():
    print(func4.__name__)

def decorator(func):
    def wrapper(*args):
        x = print(f'{os.getlogin()} / {datetime.datetime.now()} / {func.__name__} / start')
        f = open('file_log.txt', 'a', encoding = 'UTF-8')
        f.write(x)
        result = func(*args)
        print(f'{os.getlogin()} / {datetime.datetime.now()} / {func.__name__} / ok')

        return result
    return wrapper


#decorator(func1)
@decorator
def kley(*args)->str:
    all = ''
    for i in args:
        all+= i
    return all

print(kley('Misha', 'zdfaz'))
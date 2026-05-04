# map() 
#map(function, iterable)
numbers = [1, 2, 3, 4]

def square(x):
    return x * x

result = map(square, numbers)
print(list(result))



#filter()
#filter(function, iterable)
numbers = [1, 2, 3, 4, 5, 6]

def is_even(x):
    return x % 2 == 0

result = filter(is_even, numbers)
print(list(result))



#reduce
#reduce(function, iterable)
from functools import reduce

numbers = [1, 2, 3, 4]

def add(x, y):
    return x + y

result = reduce(add, numbers)
print(result)
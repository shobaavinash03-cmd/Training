def greet(name):
    print("hello",name)
greet("kavya")
greet("shoba")

def add_numbers(a,b):
    return a+b
num_1=10
num_2=5
print(add_numbers(num_1,num_2))

def is_even(n):
    if n%2==0:
        return True
    else:
        return False
print(is_even(4))
print(is_even(7))

def name(n):
    print(n,"to python")
name("welcome")

def square(n):
    return n*n
num_1=4
print(square(num_1))

def add_list(numbers):
    return sum(numbers)
numbers=[1,2,3,4]
print(add_list(numbers))

def print_numbers(n):
    for i in range(1,n+1):
        print(i)
print_numbers(5)

def sum_list(numbers):
    total=0
    for i in list:
        total+=i
    return total
list=[1,2,3,4]
print(sum_list(list))




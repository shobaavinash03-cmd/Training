def fun_local():  #local scope
    x=10
    print("inside fun:",x)
fun_local()


x=20            #global scope,inside we can access only not modify(add,sub)
def fun_global():
    print("inside fun:",x)
fun_global()
print("oudside fun:",x)

x=50             #global and local scope
def fun_both():
    x=30
    print("inside fun",x)
fun_both()
print("oudside fun:",x)

x=100     #global scope to modify inside of funtion use "global" key word. this will oudside x val as well
def addition():
    global x
    x+=1
addition()
print("addition val:",x)

def show_local():
    x=10
    print("inside the funtion:",x)
show_local()

name="kavya"
def show_name():
    print("inside name:",name)
show_name()
print("oudside name:",name)

counter=0
def increase():
    global counter
    counter+=1
increase()
increase()
increase()
print(counter)


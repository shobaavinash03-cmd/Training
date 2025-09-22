# s=lambda a,b,c: a+b+c
# print(s(5,10,6))

ls=[("a",5),("b",3),("c",8)]
# ls.sort()
ls.sort(key=lambda y: y[1])
print(ls)

# cube=lambda x: x*x*x
# print(cube(3))

# number=[1,2,3,4,5,6]
# odd = filter(lambda x: x % 2 !=0, number)
# print(list(odd))
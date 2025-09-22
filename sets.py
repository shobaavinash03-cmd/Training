s1={1,2,3,4}
s1.add(10)
print(s1)
s1.update([20,30])
print(s1)
s1.remove(20)
print("After remove:", s1)
s1.discard(50)
print("discard:",s1)
removed=s1.pop()
print("after pop",s1)

#set operation

# s1={1,2,3,4,5}
# s2={4,5,6,7,8,9}
# print(s1.union(s2))
# print(s1.intersection(s2))
# print(s1)
# print(s2)
# print(s1.difference(s2))
# print(s1.symmetric_difference(s2))

# inter=s2.intersection_update(s1)
# # print(s1)
# print(s2)
# diff=s1.difference_update(s2)
# print(s1)
# sym=s1.symmetric_difference_update(s2)
# print(s1)


# a={10,20,30,40}
# b={30,40,50,60}
# print(a.intersection(b))
# print(a.difference(b))
# print(a.symmetric_difference(b))
# print(a.union(b))

# p={1,2,3,4,5}
# q={4,5,6,7}
# r={5,7,8,9}

# res_d=q.difference_update(p)
# print(q)
# print(q.difference(r))


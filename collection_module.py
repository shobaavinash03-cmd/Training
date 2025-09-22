from collections import Counter,deque, namedtuple

data=["apple","banana","apple","orange","banana","apple"]
count=Counter(data)
print(count)
print(count["apple"])
print(count.most_common(2))

dq=deque([1,2,3,4])
dq.append(5)
dq.appendleft(0)
print(dq)

dq.pop()
dq.popleft()
print(dq)

Student=namedtuple("student",["name","age","grade"])
s1=Student("shoba",28,"A")
print(s1)
print(s1.name)
print(s1.age)
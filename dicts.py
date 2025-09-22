# s="hello world"
# cs={}
# for i in s:
#     cs[i]=cs.get(i, 0) + 1
# print(cs)

# count={}
# for char in s:
#     if char in count:
#         val=count[char]+1
#         count[char]=val
#     else:
#         count[char]=1
# print(count)  

# student={"name":"Anitha",
#          "age":22,
#          "course":"python"
# }

# print(student.get("course"))
# student["marks"]=85
# print(student)
# print(student.keys())
# print(student.values())
# print(student.items())
# student.pop("age")
# print(student)
# student.clear()
# print(student)
# student1={"name":"Anitha","marks":85}
# student1.update({"course":"python","age":22})
# print(student1)
# # student1["marks"]=90
# # print(student1)
# # student1.pop("marks")
# # print(student1)
# # student1.update({"grade":"A"})
# # print(student1)
# # print(student1.get("course"))
# # student1.clear()
# # print(student1)

# for key,val in student1.items():
#     print(key,"->",val)


# fruits={"apple":50,
#         "banana":20,
#         "cherry":100}
# for i in fruits.keys():
#     print(i.upper())
# for key,val in fruits.items():
#     fruits[key]= val-(val*0.10)
# print(fruits)

employees = {"Asha": 30000, "Ravi": 40000, "Meena": 50000}

for key,val in employees.items():
    employees[key]= val+(val*0.15)
print(employees)



# sentence = "apple banana apple orange banana apple"
# words = sentence.split()
# print(words)
# cs={}
# for i in words:
#     cs[i]=cs.get(i,0)+1
# print(cs)














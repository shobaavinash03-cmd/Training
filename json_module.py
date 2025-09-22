import json,os


# person={"name":"shoba","age":25,"marks":80,"place":"bangalore","is_student":True}

# json_data=json.dumps(person)    #convert to json string
# print(json_data)


# person_1='{"name":"shoba","age":25,"marks":80,"place":"bangalore"}' #convert json file to python dictionary

# json_py=json.loads(person_1)
# print(json_py)

# with open("person.json","w") as file:  #open the file in write mode
#     json.dump(person,file)


# with open("person.json","r") as file1:   #open the file in read mode
#     result=json.load(file1)
#     print(result)

#     result["book"]="python"

#     print(result)

# with open("person.json","w") as file2:
#     json.dump(result,file2)


# ls=[
# {"id":1234,
#  "name":"shoba",
#  "marks":0
#  },
# {"id":5678,
#  "name":"kavya",
#  "marks":70
#  },  
#  {"id":3456,
#  "name":"Anu",
#  "marks":80
#  },   
# ]

# def write_data(data,file_name):
#     try: 
#         with open(file_name,"w") as x:
#             json.dump(data,x,indent=4)
#         print("data written succesfully")
#     except Exception as e:
#         print("error while writing file",e)
#     finally:
#         print("print whatever it is")
# write_data(ls_dict,"data.json")

# def read_data(file_name):
#     try:
#         with open(file_name,"r") as s:
#             result=json.load(s)
#             return result
#         print("there is no error")
#     except Exception as e:
#         print("yes error is there",e)
#     finally:
#         print("print whatever")        
# res=read_data("data.json")
# print(res)

students=[
{
 "name":"Shoba",
 "Grade":"A",
 "id":101
 },
 {
 "name":"kavya",
 "Grade":"B",
 "id":102
 },
 {
 "name":"kaashik",
 "Grade":"C",
 "id":103}
]

def save_students(data,file_name):
    try:
        with open(file_name,"w") as s:
            json.dump(data,s,indent=4)
            print("students saved succesfully")
    except Exception as e:
        print("error while saving")
    finally:
        print("save operation finished")
save_students(students,"data.json")

def load_students(file_name):
    try:
        if not os.path.exists(file_name) or os.path.getsize(file_name)==0:
            print("file does not exist and its empy")
            return None
        with open(file_name,"r") as k:
            result=json.load(k)
            print("students loaded succesfully")
        return result
    except Exception as e:
        print("error wile loading")
        return None
    finally:
        print("load operation finished")
output=load_students("data.json")
print(output)

file_name="data.json"
students=load_students(file_name)
new_student={"id":108,"name":"Anu","Grade":"A"}
students.append(new_student)
save_students(students,file_name)
final_students=load_students(file_name)
print(final_students)

def add_students(name, grade,data):
    k=data[-1]["id"]+1
    new_list={"name":name,"Grade":grade,"id":k}
    data.append(new_list)
    return data
add_students("lakshmi","D",students)
add_students("avi","A",students)
print(students)

def view_students(data):
    for i in data:
        print(i)
view_students(students)

def search_students(data,id):
    for i in data:
        if i["id"]==id:
            print(i)
search_students(students,101)

def delete_students(data,id):
    for k,s in enumerate(data):
        if s["id"]==id:
            data.pop(k)
delete_students(students,102)
print(students)

# def delete_students(data):
#     for k,s in enumerate(data):
#         data.pop(-1)
# delete_students(students)
# print(students)

   
        
    
        

            




       





# book=[
# {"id":2346,
#  "title":"tamil",
#  "author":"kavya",
#  "year":2010
#  },
#  {"id":1752,
#  "title":"english",
#  "author":"pranika",
#  "year":2014
#  },   
#  {"id":2345,
#  "title":"tamil",
#  "author":"avi",
#  "year":2018
#  }   
# ]

# def save_books(data,file_name):
#     try:
#         with open(file_name,"w") as a:
#             json.dump(data,a,indent=4)
#             print("book data saved successfully")
#     except NameError:
#         print("show syntax error")
#     except Exception as e:
#          print("something error is there")
#     finally:
#         print("this funtion loaded successfully")
# save_books(book,"data.json")

# def load_books(file_name):
#     try:
#         with open(file_name,"r") as b:
#             result =json.load(b)
#             print("ok")
#             return result
#     except Exception as e:
#         print("yes error")
#     finally:
#         print("loaded successfully")
# res=load_books("data.json")
# print(res)



# new_book={"id":104,"title":"python basics","author":"guido","year":2020}
# book.append(new_book)
# save_books(book,"data.json")
# res=load_books("data.json")
# print(res)

# update_book=[]
# for i in book:
#     if i["id"] != 2345:
#         update_book.append(i)
# print(update_book)
# save_books(update_book,"data.json")
# res=load_books("data.json")
# print(res)





















    







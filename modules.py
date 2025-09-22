from json_module import *
students=load_students("data.json")
while True:
    print(""" 1. Add student
2. View all students
3. Search student by ID
4. Delete student
5. Exit""")
    option=int(input("enter an option:"))
    if option==5:
        save_students(students,"data.json")
        print("exit")
        break
    elif option==1:
        name=input("Enter student name:")
        Grade=input("Enter student Grade:")
        add_students(name,Grade,students)
        print("Student details added:")
    elif option==2:
        
        view_students(students)
        
    elif option==3:
        id=int(input("Enter id:"))
        search_students(students,id)
    elif option==4:
        id=int(input("enter id to delete"))
        delete_students(students,id)
        
    



        

     


  
    



  
    

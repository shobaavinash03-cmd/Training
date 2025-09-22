# class Animal:

#     def __init__(self,animal_type,name):
#         self.animal_type=animal_type
#         self.name=name
#         self.leg=4

#     def display(self):
#         print(f"this is a  {self.animal_type} and this name is {self.name}")
#         self.bark()
#         self.new_var="hey"

#     def bark(self):
#         print("its making noise")

# obj=Animal("dog","jimmy")
# obj.display()
# obj.bark()
# print(obj.new_var)
# obj.display("cat")

# class Animal:
#     def __init__(self,animal_type,name):
#         self.animal_type=animal_type
#         self.name=name

#     def display(self):
#         print(f"The animal type is {self.animal_type} and this name is {self.name}")

# dog=Animal("dog","jimmy")
# dog.display()
# cat=Animal("cat","ram")
# cat.display()
# bird=Animal("dove","whity")
# bird.display()
    
# class Parent():
#     def dancing(self):
#         print("parent dancing well")
#     def singing(self):
#         print("parent sings well")

# class Child(Parent):
#     def drawing(self):
#         print("child draws well")
# parent=Parent()
# parent.dancing()

# child=Child()
# child.singing()

# class Book:
#     def __init__(self,title,author):
#         self.title=title
#         self.author=author

#     def display_info(self):
#         print(f"the book name is {self.title} and author is {self.author}")
    
# b=Book("python","shoba")
# b.display_info()


# class Animal:
#     def sound(self):
#         print("Animal sound")

# class Dog(Animal):
#     def sound(self):
#         print("Dog sounds")

# class Cat(Animal):
#     def sound(self):
#         print("cat sounds")

# d=Dog()
# d.sound()
# c=Cat()
# c.sound()


# class Car:
#     def start(self):
#         print("car method")

# class Bike:
#     def start(self):
#         print("bike method")

# def start_vehicle(vehicle):
#     vehicle.start()

# c=Car()
# b=Bike()

# start_vehicle(c)
# start_vehicle(b)

# class Person:    #ploymorphism method
#     def __init__(self,name, age):
#         self.name=name
#         self.age=age
#     def display_info(self):
#         print(f"the person name is {self.name} and age is {self.age}")

# class Employee(Person):
#     def __init__(self, name, age, salary):
#         super().__init__(name, age)
#         self.salary=salary
#     def display_info(self):
#         super().display_info()
#         print(f"the employee salary is {self.salary}")
    
# p=Person("shoba",25)
# p.display_info()
# e=Employee("kavya",24, 20000)
# e.display_info()

class BankAccount:   #Encapsulation method
    
    def __init__(self, balance):
        self.__balance=balance

    def deposit(self,amount):
       if amount > 0:
           self.__balance += amount
           print(f"deposited amount {amount} and current balace is {self.__balance}")

    def withdraw(self,amount):
        if 0<amount<=self.__balance:
            self.__balance -=amount
            print(f"withdraw amount {amount} and current balance is {self.__balance}")

    def get_balance(self):
        return self.__balance
    
b=BankAccount(1000)
# print(b.__balance) #it will throw attribute error
b.deposit(200)
b.withdraw(500)
print("final balance is ", b.get_balance())

from abc import ABC, abstractmethod

class Vehicle(ABC):
    @abstractmethod
    def start(self):
        pass
    @abstractmethod
    def stop(self):
        pass

class Car(Vehicle):
    def start(self):
        print("start the car")

    def stop(self):
        print("stop the car")

class Bike(Vehicle):
    def start(self):
        print("start the bike") 
    def stop(self):
        print("stop the bike")

c=Car()
c.start()
c. stop()
b=Bike()
b.start()
b.stop()








        
    
    


    


        





 
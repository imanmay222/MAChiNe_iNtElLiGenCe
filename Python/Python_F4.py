# #  -------------Object Oriented Programmming-----------------

# # Classes & Objects. 
# class Student:
#     subject="Python"
#     name=""
#     cgpa=0

#     #constructor
#     def __init__(self,name,cgpa):
#         self.cgpa=cgpa
#         self.name=name
#         # print("Constructor has been called.")
#         # print("Name is : ",name)

#     def get_cgpa(self):
#         return self.cgpa


# stu1=Student("Manmay",9.0)
# stu2=Student("Anwesha",9.6)
# stu3=Student("Kudoo",8.6)
# stu4=Student("Haloween",7.8)

# print(f"Name of the student : {stu2.name} is having CGPA :{stu2.get_cgpa()}")

# #2. Product based Q on classes and object.
# class Product:
#     count_products=0

#     def __init__(self,name,price):
#         self.name=name
#         self.price=price
#         Product.count_products+=1
#         print(f"New Product {self.name} is created.")

#     @classmethod
#     def get_count_products():
#         return Product.count_products
    
#     @staticmethod
#     def calc_discount(price,discount):
#         final_price=price-(price*discount*0.01)
#         return final_price

# pro1=Product("Laptop",80000);
# pro2=Product("Mac",90000);
# pro3=Product("Windows",78000);
# pro4=Product("iPhone",34000);
# print(f"Total Product created : {Product.count_products}")

# print(f"Discounted price for {pro2.name} is : {pro2.calc_discount(pro2.price,5)}")




# # Bank Account Class
# class bank_account:
#     def __init__(self,name,balance):
#         self.name=name
#         self.__balance=balance #private variable
    

#     def get_balance(self):
#         return self.__balance


# acc1=bank_account("Anwesha",15000)
# print(f"Account 1's owner is : {acc1.name} and having balance is : {acc1.get_balance()}")



# # inheritance

# #Single Level Inheritance
# class  Employee:
#     end_time="4pm"
#     def __init__(self):
#         pass

# class Teacher(Employee):
#     def __init__(self,subject):
#         super().__init__()
#         self.subject=subject

# class Admin(Employee):
#     def __init__(self,role):
#         super().__init__()
#         self.role=role

# t1=Teacher("biology")
# print(f"Teacher subject : {t1.subject} && ennd time is : {t1.end_time}")

# a1=Admin("Manager")
# print(f"Admin Role : {a1.role} && ennd time is : {a1.end_time}")



# #MutliLevel Inheritance
# class Teacher:
#     def __init__(self,salary):
#         self.salary=salary
    
# class Student:
#     def __init__(self,gpa):
#         self.gpa=gpa

# class TA(Teacher,Student):
#     def __init__(self,salary,gpa,name):
#         super().__init__(salary)
#         Student.__init__(self,gpa)
#         self.name=name

# ta1=TA(10000,9.6,"Anwesha")
# print(f"Name : {ta1.name}, GPA : {ta1.gpa}, salary is : {ta1.salary} ")



# #Abstraction
# from abc import ABC,abstractmethod

# class Animal(ABC):
#     def __init__(self):
#         pass

#     @abstractmethod
#     def make_sound(self):
#         pass


# class Lion(Animal):
#     def make_sound(self):
#         print("Lion Roar")
    

# class Cow(Animal):
#     def make_sound(self):
#         print("Cow Moo")


# lion=Lion()
# lion.make_sound()

# cow=Cow()
# cow.make_sound()



# ----- ----- ----- -----Assignment ----- ----- ----- -----

# #1.  Bank_Account
# class bank_account:
#     account_no=0
#     owner_name=""
#     balance=0
#     def __init__(self,account_no,owner_name,balance):
#         self.account_no=account_no
#         self.owner_name=owner_name
#         self.balance=balance

#     def deposit(self,amount):
#         self.balance=self.balance+amount
        

#     def withdraw(self,amount):
#         final_amount=self.balance-amount
#         if(final_amount<0):
#             print("Not having Sufficient balance")
#             return
#         self.balance=final_amount
        

    
#     def check_balance(self):
#         print(f"Current balance remaining : {self.balance}")

# acc1=bank_account(123456789,"Manmay",10000)
# acc1.deposit(1200)
# acc1.check_balance()
# acc1.withdraw(1000)
# acc1.check_balance()

# acc2=bank_account(123456789,"Manmay",20000)
# acc2.deposit(1200)
# acc2.check_balance()
# acc2.withdraw(1000)
# acc2.check_balance()



# #2. Create a book class. 
# class Book:
#     title=""
#     author=""
#     reviews=list()
    
#     #constructor
#     def __init__(self,title,author,reviews):
#         self.title=title
#         self.author=author
#         self.reviews=reviews
    

#     def add_reviews(self,new_review):
#         self.reviews.append(new_review)
#         print("New review has been added")
    

#     def count_reviews(self):
#         print(f"Count of review is : {len(self.reviews)}")
    

#     def display_reviews(self):
#         print("List of reviews are : ")
#         # print(self.reviews)
#         for i in self.reviews:
#             print(i,end=" , ")

# c1=Book("Europe","Germany",["one","two"])
# c1.display_reviews()
# c1.add_reviews("three");
# c1.display_reviews()


# #3.practise of private attribute
# class Student:
#     def __init__(self):
#         pass
#     def setter(self,name,roll,marks):
#         if(len(name)==0):
#             print("name can't be empty")
#             return
#         if(roll<1 and roll>100):
#             print("Roll must be in between 1 and 100")
#             return
#         if(marks<0):
#             print("Marks can't be negative")
#             return
        
#         self.__name=name
#         self.__marks=marks
#         self.__roll=roll

#     def getter(self):
#         print(f"Name of the student is : {self.__name}, roll : {self.__roll} and marks is : {self.__marks}")
#         return

# stu1=Student()
# stu1.setter("Anwesha",1,98)

# stu2=Student()
# stu2.setter("Manmay",2,96)

# stu1.getter()
# stu2.getter()


# # 5. Inheritance Question. 
# class Vehicle:
#     brand=""
#     model=""
#     def __init__(self,brand,model): 
#         self.brand=brand
#         self.model=model

# class Car(Vehicle):
#     def __init__(self,brand,model,seat):
#         super().__init__(brand,model)
#         self.seat=seat

#     def printDetails(self):
#         print(f"Brand : {self.brand},Model: {self.model},eng_cc: {self.seat}")

# class Bike(Vehicle):
#     def __init__(self,brand,model,eng_cc):
#         super().__init__(brand,model)
#         self.eng_cc=eng_cc

#     def printDetails(self):
#         print(f"Brand : {self.brand},Model: {self.model},eng_cc: {self.eng_cc}")


# car1=Car("Maruti","Suzuki","1")
# car2=Car("Honda","Showroom","2")

# bike1=Bike("b1","b2",23400)
# bike2=Bike("b3","b4",4000)

# car1.printDetails()
# car2.printDetails()
# bike1.printDetails()
# bike2.printDetails()


# #Abstraction
# from abc import ABC,abstractmethod
# class Employee:
#     def __init__(self,hrs,per_hr_wage):
#         self.hrs=hrs
#         self.per_hr_wage=per_hr_wage
    
#     @abstractmethod
#     def calc_salary(self):
#         pass

# class Intern(Employee):
#     def __init__(self,hrs,per_hr_wage):
#         super().__init__(hrs,per_hr_wage)
    
#     def calc_salary(self):
#         self.salary=self.hrs*self.per_hr_wage*0.75
#         print(f"Intern Salary is : {self.salary}")

# i1=Intern(4,4)
# i1.calc_salary()


# #8. Track how many player object has been created 
# class Player:
#     player_ct=0
#     def __init__(self,name,level):
#         self.name=name
#         self.level=level
#         Player.player_ct+=1
# p1=Player("Anwesha",3)
# p2=Player("Manmay",4)
# p3=Player("Manmay",4)
# print(f"No. of palyers in the game are : {Player.player_ct}")


#9 . Multiple Inheritance

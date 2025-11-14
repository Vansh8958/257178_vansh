# data encapsulation-> Binding data + mathods together
# 🛡️ Encapsulation in Python (OOP)
# Encapsulation is one of the core principles of Object-Oriented Programming (OOP). It refers to the bundling of data and methods that operate on that data within a single unit (class), and restricting direct access to some of the object's components.

# 🔐 Key Concepts of Encapsulation
# - Data hiding: Internal object details are hidden from the outside world.
# - Access control: You control how data is accessed or modified using public, protected, and private members.
# - Improved security and maintainability: Prevents unintended interference and misuse of internal data.

class Person:
    def __init__(self,name,age):
     self.name=name
     self.__age=age


    def display(self):
        print(f"name:{self.name}")
p1=Person("Vansh Takayia",18)
print(p1.get__age())
# print(p1.name)
p1.display() 
# class Person:
#     def __init__(self, name, age):
#         self.name = name          # Public
#         self._age = age           # Protected
#         self.__ssn = "123-45-6789"  # Private

#     def get_ssn(self):
#         return self.__ssn

#     def set_ssn(self, ssn):
#         self.__ssn = ssn



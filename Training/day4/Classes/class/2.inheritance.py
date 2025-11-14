# 🧬 Inheritance in Python (OOP)
# Inheritance is a fundamental concept in Object-Oriented Programming (OOP) that allows one class (called the child or subclass) to inherit the properties and behaviors (methods and attributes) of another class (called the parent or superclass).

# 🔑 Key Benefits of Inheritance
# - Code reuse: Share common functionality across multiple classes.
# - Extensibility: Add or override features in child classes.
# - Hierarchy: Model real-world relationships (e.g., Animal → Dog, Cat).

class Animal:
  def speak(self):
    print("Animal speaks")

class Dog(Animal): #Dog inherits Animal
    def speak(self):
        print("Dog barks🐶🐶🔊🔊🔊🔊")  
class Lion(Animal):#Lion inherits Animal
    def speak(self):
        print("Lion roars🦁🦁🦁🦁")


dog=Dog()
dog.speak()    
lion=Lion()
lion.speak()      
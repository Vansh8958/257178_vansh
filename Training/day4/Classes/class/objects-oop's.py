#class
#constructer :A constructor is a special type of method used in object-oriented programming to initialize newly created objects. Here's a breakdown of what it does and how it works:
# 🧱 What is a Constructor?
# - A constructor is automatically called when an object of a class is created.
# - It sets up the initial state of the object by assigning values to its fields or performing setup procedures.
# - In many programming languages, constructors have the same name as the class (e.g., in C++, Java) or are defined using a special keyword (e.g., __init__ in Python).
# 🛠️ Key Features
# - No return type: Constructors don’t return values—not even void.
# - Overloading: Some languages (like Java and C++) allow multiple constructors with different parameters.
# - Default constructor: A constructor with no parameters.
# - Parameterized constructor: A constructor that takes arguments to initialize the object with specific values.
# A class is a template or blueprint for creating objects. It defines the properties (attributes) and behaviors (methods) that the objects created from the class will have.
# 🔧 Key Features of a Class:
# - Defines attributes (data members) and methods (functions).
# - Does not consume memory until an object is created.
# - Promotes code reusability and modularity.
# 🚗 Object: The Instance
# An object is an instance of a class. It is a real-world entity that has a state and behavior defined by its class.
# 🔧 Key Features of an Object:
# - Created from a class.
# - Has its own identity, state, and behavior.
# - Multiple objects can be created from the same class.


class car:
  def __init__(self,brand,color):
    self.brand=brand #attribute
    self.color=color #attribute


  def drive(self):#method
    print(f"{self.color} {self.brand} is driving 🚗")
        
#object
car1=car("BMW","BLACK")
car2=car("ROLLS ROYCE","WHITE")
car3=car("MAZDA","RED")
car4=car("MCLAREN","GREEN")
car5=car("PAGANI"," YELLOW")

car1.drive()
car2.drive()
car3.drive()
car4.drive()
car5.drive()
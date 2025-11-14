#polymorphism- it is used to perform single action in different ways
class Animal:
 def speak(self):
    print("Animal make different sound")   
class cat(Animal):
    def sound(self):
      return "Meow🐈🐈🐈"

class dog(Animal):
    def sound(self):
      return "Woof🦮🦮🐕🐕‍🦺🐩🐕🐶🐶🐕"       
class sheep(Animal):
    def sound(self):
      return "Baa🐑🐑🐏🐏🐏🐏"        


for animal in [cat(),dog(),sheep()]:
    print(animal.sound()) 


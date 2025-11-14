#task
#create a function take random value using random module
#check of the value is positive or negative and print it
#check if the value is divisble with 5 or not and print it
#check is the number is even or odd

def checker():  
  import random
  value = random.randint(int(input("Enter starting Value :")),int(input("Enter Ending Value :")))
  if value>0:
        print("number is positive:",value)
  else:
        print("number is negative:",value)
  if value % 2 == 0:
        print("number is even:", value)
  else:
        print("number is odd:",value)
  if value % 5== 0:
        print("Number is divible by 5:",value)
  else:
        print("Number is not divible by 5:",value)    

checker()      
    
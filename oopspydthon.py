# class Car:
#   def __init__(self,brand,color):
#     self.brand = brand
#     self.color = color
#   def drive(self):
#     print(f"{self.color}{self.brand}is driving")
# car1=Car("BMW","Black")
# car2=Car("Tesla","white")

# car1.drive()
# car2.drive()
# class car:
#   def __init__(self,brand,length):
#     self.brand =brand
#     self.lenght =length
#   def drive(self):
#    print(f"{self.brand} {self.lenght} is driving")
# car1 =car("BMW","56cm")
# car2 = car("tesla","67cm")

# car1.drive()
# car2.drive()
# class BankAccount:
#   def __init__(self,balance):
#     self.__balance=balance
#   def deposit(self,amount):
#     self_balance+=amount
#   def get_balance(self):
#     return self.__balance
#   account=BankAccount(1000)
#   account.deposite(500)
#   print(account.get_balance())
#   1500

# class Person:
#  def __init__(self,name,age):
#     self.name =name
#     self._age =age 
# p1=Person("rahul",18)
# print(p1.name)
# print(p1._age)

# class Animal:
#     def speak(self):
#         print("Animal speaks")
# class Dog(Animal):
#     def speak(self):
#         print("Dog barks")
# dog=Dog()
# dog.speak()
# class Cat:
#  def sound(self):
#     return"meow"
# class dog:
#  def sound(self):
#     return"Woof"# for animal in [Cat(),dog()]:
#     print(animal.sound())
# class Animal:
#  def speak(self):
#    print("Animal make different sound ")  
# class Dog(Animal):
#  def speak(self):
#     print("Dog barks")
# class cat(Animal):
#  def speak(self):
#     print("Cat meows")
# for pet in ( Dog(),cat()):
#     pet.speak()                                  
# class vehicle(ABC):
#     @abstractmethod
#     def start(self):
#         pass
# class car(vehicle):
#     def start(self):
#         print("car started")
# class bike(vehicle):
#         def start (self):
#         print("bike started")
#                     vehicles=[car(),biike()]
#                     for v in 
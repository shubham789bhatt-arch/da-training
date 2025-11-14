# students_marks = {"rachit":62, "Vaishanvi":75,"shalini":83,"amit":23,"neha0":45, "rahul":85,"preeti":96,}
# for students , marks in students_marks.items():
#    if marks >=90:
#       grade = 'A+'
#    elif marks >=80:
#         grade ='A':
#     elif marks >=70:
#        grade ='B+'
#     elif marks >=60:
#        grade ='B'
#     elif marks >=50 :
#        grade = 'c+'
#         grade = "d"
#    print(f"{students} scored {marks}and grade {grade}.")
# students_marks = {"s":85,"r":96,"A":74,"o":41,}
# for  students , marks in students_marks.item():
#    if marks >= 90:
# function :- 1) Block of code 
#           2) Reusability 
# d#       print(f"My name is  {name}")
# ("Rachit")
# def add(num):
#     return num+num
# result = add(5)
# print("add is",result)
# #def add (num1 , num2 ):
#     return num1+num2
# def sub (num1,num2):
#    return num1-num2
# rsult =sub(78,52)
# print("sub is", result )
# Task 
# Writen a python code on book system 
# make function and store the data in dictionary atleast five books 
# user call the number of the book and that book needd to be display
# hint :
# use if nmber (number of book )in books (dictionary)

# def book_system(): 
#     book= {
#       1: "To kill a mockingbitd by harper lee",
#       2: "1985 by George orwell",
#       3: "The Great Gatsby by d. Scott Fitzgerald",
#       4: "g",
#       5: "o",
#     }
#     print("avialble book :")
#     number = int(input("\nEnter the book number :"))
# if number in book:
#     print (book[number])
# # else:
#     print("The book number is not defined")
# book_system()
# import person 

# a = person .person ["Alice"]
# def book_system():
#     """
#     Manages a collection of books stored in a dictionary, allowing users to retrieve book details.
#     """
#     books = {
#         1: {"title": "The Hitchhiker's Guide to the Galaxy", "author": "Douglas Adams", "year": 1979},
#         2: {"title": "Pride and Prejudice", "author": "Jane Austen", "year": 1813},
#         3: {"title": "1984", "author": "George Orwell", "year": 1949},
#         4: {"title": "To Kill a Mockingbird", "author": "Harper Lee", "year": 1960},
#         5: {"title": "The Great Gatsby", "author": "F. Scott Fitzgerald", "year": 1925}
#     }

#     print("Welcome to the Book System!")
#     while True:
#         try:
#             book_number = int(input("Enter the number of the book you want to view (or 0 to exit): "))
#             if book_number == 0:
#                 print("Exiting the Book System. Goodbye!")
#                 break
#             elif book_number in books:
#                 book_details = books[book_number]
#                 print(f"\nBook Details for Book #{book_number}:")
#                 for key, value in book_details.items():
#                     print(f"{key.capitalize()}: {value}")
#                 print("-" * 30)
#             else:
#                 print("Invalid book number. Please enter a number from the available books.")
#         except ValueError:
#             print("Invalid input. Please enter a valid number.")

# # Call the book_system function to run the program
# book_system()def book_system():
#     """
#     Manages a collection of books stored in a dictionary, allowing users to retrieve book details.
#     """
#     books = {
#         1: {"title": "The Hitchhiker's Guide to the Galaxy", "author": "Douglas Adams", "year": 1979},
#         2: {"title": "Pride and Prejudice", "author": "Jane Austen", "year": 1813},
#         3: {"title": "1984", "author": "George Orwell", "year": 1949},
#         4: {"title": "To Kill a Mockingbird", "author": "Harper Lee", "year": 1960},
#         5: {"title": "The Great Gatsby", "author": "F. Scott Fitzgerald", "year": 1925}
#     }

#     print("Welcome to the Book System!")
#     while True:
#         try:
#             book_number = int(input("Enter the number of the book you want to view (or 0 to exit): "))
#             if book_number == 0:
#                 print("Exiting the Book System. Goodbye!")
#                 break
#             elif book_number in books:
#                 book_details = books[book_number]
#                 print(f"\nBook Details for Book #{book_number}:")
#                 for key, value in book_details.items():
#                     print(f"{key.capitalize()}: {value}")
#                 print("-" * 30)
#             else:
#                 print("Invalid book number. Please enter a number from the available books.")
#         except ValueError:
#             print("Invalid input. Please enter a valid number.")

# # Call the book_system function to run the program
# book_system()def book_system():
#     """
#     Manages a collection of books stored in a dictionary, allowing users to retrieve book details.
#     """
#     books = {
#         1: {"title": "The Hitchhiker's Guide to the Galaxy", "author": "Douglas Adams", "year": 1979},
#         2: {"title": "Pride and Prejudice", "author": "Jane Austen", "year": 1813},
#         3: {"title": "1984", "author": "George Orwell", "year": 1949},
#         4: {"title": "To Kill a Mockingbird", "author": "Harper Lee", "year": 1960},
#         5: {"title": "The Great Gatsby", "author": "F. Scott Fitzgerald", "year": 1925}
#     }

#     print("Welcome to the Book System!")
#     while True:
#         try:
#             book_number = int(input("Enter the number of the book you want to view (or 0 to exit): "))
#             if book_number == 0:
#                 print("Exiting the Book System. Goodbye!")
#                 break
#             elif book_number in books:
#                 book_details = books[book_number]
#                 print(f"\nBook Details for Book #{book_number}:")
#                 for key, value in book_details.items():
#                     print(f"{key.capitalize()}: {value}")
#                 print("-" * 30)
#             else:
#                 print("Invalid book number. Please enter a number from the available books.")
#         except ValueError:
#             print("Invalid input. Please enter a valid number.")

# # Call the book_system function to run the program
# book_system()
# import random 

# print("Random number kbetween 1-10:",random.randint(1,10))
# colors =["Red","Blue","Green"]
# print ("Random colors: ,random . choice (colors)")


# import datetime

# today = datetime.date .today()
# print("Today's date:, today")

# now = datetime.date today()
# print("Current time:", now)
# import random
# today = datetime.date.today()
# print("today's date :" , today)

# now = datetime . datetime .now ()
# print("current tiem:" , now)
# import sys
 
# print("Python version:",sys .version)
# print("Platfrom :", sys .platform)


# import math

# print("Power of 2'3:",pow(2,3))
# print("Square root of 25:",math.sqrt(25))
# print("value of pi:",math.pi)
# print("value of pi:",math.pi)
# print("cell of 4.3:",math.ceil(4.3))
# print("Floor of 4.8:",math.floor(4.8))

# import math

# print("Power of 2^3:",pow(2,3))
# print("Square root of 25:",math.sqrt(25))
# print("value of pi:",math.pi)
# print("value of pi:",math.pi)
# print("cell of 4.3:",math.ceil(4.3))
# print("Floor of 4.8:",math.floor(4.8))
# import math

# print("Power of 2^3:",pow(2,3))
# print("Square root of 25:",math.sqrt(25))
# print("value of pi:",math.pi)
# print("value of pi:",math.pi)
# print("cell of 4.3:",math.ceil(4.3))
# print("Floor of 4.8:",math.floor(4.8))

# Task 
# creat a function atake random value kusiing random module 
# check of the valure is positive or nagetive and print it 
# check if the value is divisisble with 5 or 9 not and print it 
# check if the number is even and odd 

# import random 
# random_number = random.randint(-100, 100)
# print(f"Generated random number: {random_number}")
#  if random_number > 0:
#    print("The number is positive.")
#  elif random_number < 0:
#     print("The number is negative.")
#  else:
#         print("The number is zero.")
#  if random_number % 5 == 0 and random_number != 0:
#         print("The number is divisible by 5.")
#  elif random_number % 9 == 0 and random_number != 0:
#         print("The number is divisible by 9.")
#  else:
#         print("The number is not divisible by 5 or 9 (or is zero).")
#  if random_number % 2 == 0:
#         print("The number is even.")
#  else:
#         print("The number is odd.")
# import random 
# def value():
#     value = random.randit(-100,100)
#     if value >0:
#         print("the value is positive")
#     elif value <0:
#         print("the value is nagetive")


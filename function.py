# What is a function in Python?
# A function is a block of reusable code that performs a specific task. It allows you to break down your code into smaller, manageable pieces, making it easier to read and maintain. Functions can take input parameters, perform operations, and return output.

# why use functions?
# 1.Avoid repetition:
# 2.Make programs clean & organized:



# # function with parameters
# def greet( name ="Student"):
#     print(f"Hello, {name}")
# greet()
# greet("tanu")  
# greet("chunnurwar")


# def add(a, b):
#     return a + b
# result = add(2, 3)
# print(result) 

# Task 1:
# create a function to calclate and return result
# hint:use return statement

# def calculate_area(radius):
#     pi = 3.14
#     area = pi * radius ** 2
#     return area



# Task 2:
# create a function to check if a number is even or odd.


# def check_even_odd(num):
#      if num % 2 == 0:
#          return "Even"
#      else:
#          return "Odd"
# check_even_odd(4)
# check_even_odd(7)

# Task 3:
# create a function to find the factorial of a number.

# def factorial(n):
#     if n == 0 or n == 1:
#         return 1
#     else:
#         return n * factorial(n - 1)

# num = int(input("Enter a number: "))
# result = factorial(num)
# print(result)

# ex:-2

# def factorial(n):
#     result =1
#     i = 1
#     while i <= n:
#         result *= i
#         i += 1
#     return result

# print(factorial(5))

# Task 4:
# create a function to find of three numbers.

# def find_max(a, b, c):
#     if a >= b and a >= c:
#         return a
#     elif b >= a and b >= c:
#         return b
#     else:
#         return c
# print(find_max(10, 20, 15))

# ex:-2
# def find_max(a, b, c):
#     if a >= b and a >= c:
#         return a
#     elif b >= a and b >= c:
#         return b
#     else:
#         return c
# a = float(input("Enter first number: "))
# b = float(input("Enter second number: "))
# c = float(input("Enter third number: "))
# result = find_max(a, b, c)
# print(f"The grates number is: {result}")

# Task 5:
# create a function to check if a string is palindrom 
# def is_palindrome(s):
#     s = s.replace(" ", "").lower() 
#     return s == s[::-1]  

# input_string = input("Enter a string: ")
# result = is_palindrome(input_string)
# if result:
#     print(f"{input_string} is a palindrome.")
# else:
#     print(f"{input_string} is not a palindrome.")


# Task 6:
# create  function to calculate the  area of a circle.
# Hint: area = pi * radius ** 2

# def calculate_area(radius):
#     pi = 3.14
#     area = pi * radius ** 2
#     return area
# radius = float(input("Enter the radius of the circle: "))
# area = calculate_area(radius)
# print(f"The area of the circle is: {area}")



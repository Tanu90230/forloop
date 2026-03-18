# Loop contorl statements: break, continue, pass\

#1. Break
#stops The loop imidiately.

# # example:
# for i in range(1, 6):
#     if i == 3:
#         break
#     print(i)

# 2.continue.
# skip current iteration
# for i in range(1, 6):
#     if i == 3:
#         continue
#     print(i)

# 3.pass
# does nothing (placeholder)
# for i in range(1, 6):

#     if i == 3:
#         pass
#     print(i)

# Task 1
# print number from 1 to 10.
# using a for  loop
# for i in range(1, 10):
#      print(i)

# Task 2
# print even number from 1 to 21
# for i in range(1, 21):   
#     if i % 2 == 0:
#         print(i)

# Task 3
# print odd number from 1 to 15
# for i in range(1, 15):
#     if i % 2 != 0:
#         print(i)

# second way example:
# for i in range(21, 2, -2):
#     print(i)


# Task 4:
# print each character of the string.
# text ="python"
# for char in text:
#     print(char)


# Task 5:
# print all item in the list
# data =["Data", "Science", "AI"]
# for item in data:
#     print(item)

# Task 6:
# find the sum of all number from 1 to 10

# sum =0
# for i in range(1, 11):
#     sum += i
# print(sum)

# Task 7:
# print multiplication table of 5.
# number = 5
# for i in range(1, 11):
#     print(number, "x", i, "=", number * i)

# Task 8:
#  count how many vowels are there in the string.


# text = "Hello World"
# vowels = "aeiouAEIOU"
# for char in text:
#     if char in vowels:
#         count += 1
# print(f"Number of vowels  {count}")


# Task 10:
# print square of number from 1 to 5
for i in range(1, 6):
    print(i**2)
    
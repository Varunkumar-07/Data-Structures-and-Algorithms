
# print("Hello, Varun")
# print("Age:", 21)
# print("Name:", "Varun")
# # print("Hello, Varun)

#---------------------------------------------------------

# name = "Varun"
# age = 21
# age = 22
# print(f"Hello, {name}")
# print("Age:", age)

# city = "Bangalore"
# print("City: ", city)

# # 2name = "x"
# # print(2name)

# print(f"{name} is {age} from {city}")

#---------------------------------------------------------

# a = 21
# b = "21"
# print(type(a))
# print(type(b))

# print(a+a)
# print(b+b)
# print(a + int(b))
# print(str(a) + b)

#---------------------------------------------------------

# name = (input("Enter your name: "))
# print("Hello,", name)
# print(f"Hello, {name}")


# # age = int(input("Enter age: "))
# age = (input("Enter age: "))
# print(type(age))
# print(int(age) + 1)

#---------------------------------------------------------

# a = 17
# b = 5
# print(a + b)   
# print(a - b)   
# print(a * b)   
# print(a / b)   
# print(a // b)  
# print(a % b)   
# print(a ** b)  
# print()

#---------------------------------------------------------

# num = int(input("Enter number: "))
# print ( num % 10)
# print (num // 10)

#---------------------------------------------------------

# num = int(input("Enter number: "))
# if num % 2 == 0:
#     print("Even")
# else:
#     print("Odd")

#---------------------------------------------------------

# num = int(input("Enter number: "))
# if num > 0:
#     print("Positive")
# elif num < 0:
#     print("Negative")
# else:
#     print("Zero")

#---------------------------------------------------------

# marks = int(input("Enter your marks: "))
# if marks < 0 or marks > 100:
#     print("Enter valid marks")
# elif marks >= 90:
#     print("A")
# elif marks >= 75:
#     print("B")
# elif marks >= 50:
#     print("C")
# else:
#     print("Fail")

#---------------------------------------------------------

# for i in range(5):
#     print(i)

# for i in range(0,10,2):
#     print(i)

# for i in range(1,11):
#     print(i)

# for i in range(2,21,2):
#     print(i)

#---------------------------------------------------------

# total = 0
# for i in range(1, 6):
#     total = total + i
# print(total)  

#---------------------------------------------------------

# n = int(input("Enter your number: "))
# total = 0
# for i in range(1,n+1):
#     total += i
# print(total)

#--------------------------------------------------------

# n = int(input("Enter your number: "))
# count = 0
# for i in range(1,n+1):
#     if i % 3 == 0:
#         count += 1
# print(count)

#---------------------------------------------------------

# n = int(input("Enter your number: "))
# count = 0
# for i in range(1,n+1):
#     if i % 5 == 0:
#         count += 1
# print(count)

#---------------------------------------------------------

# n = 1234
# while n > 0:
#     print(n % 10)
#     n = n // 10

#---------------------------------------------------------

# n = int(input("Enter your number: "))
# total = 0
# while n > 0:
#     # print(n % 10)
#     total += n % 10
#     n = n // 10 
# print(total)

#---------------------------------------------------------

# n = int(input("Enter your number: "))
# rev = 0
# while n > 0:
#     d = n % 10
#     rev = rev * 10 + d
#     n = n // 10
# print(rev)

#---------------------------------------------------------

# n = int(input("Enter your number: "))
# rev = 0
# original = n
# while n > 0:
#     d = n % 10
#     rev = rev * 10 + d
#     n = n // 10
# # print(rev)

# if rev == original:
#     print("Palindrome")
# else:
#     print("Not Palindrome")

#---------------------------------------------------------

# for i in range(1, 11):
#     if i == 5:
#         break
#     print(i)

# for i in range(1, 6):
#     if i == 3:
#         continue
#     print(i)

#---------------------------------------------------------

# n = int(input())
# for i in range(2, n):
#     if n % i == 0:
#         print("not prime")
#         break
# else:
#     print("prime")
    
#---------------------------------------------------------

# for i in range(1, 4):
#     for j in range(1, 4):
#         print(i, j)

#---------------------------------------------------------

# n = int(input("Enter your number: "))
# for i in range(1, n+1):
#     for j in range(i):
#         print("*", end=" ")
#     print()

#---------------------------------------------------------

# def add(a, b):
#     return a + b

# # result = add(3, 5)
# print(add(3, 5))  

#---------------------------------------------------------

# def is_prime(a):
#     for i in range(2,a):
#         if a % i == 0:
#             return False 
#     else:
#         return True

# print(is_prime(7))
# print(is_prime(9))

#---------------------------------------------------------

# TUPLES

# point = (3, 5)
# print(point[0])      # 3
# x, y = point         # unpacking: x = 3, y = 5
# # point[0] = 9         # TypeError, tuples can't change

# a, b = 1, 2
# print(a,b)
# a, b = b, a     # a = 2, b = 1, no temp variable
# print(a,b)

#---------------------------------------------------------

# def min_max(nums):
#     return min(nums), max(nums)

# low, high = min_max([4, 9, 1, 7])
# print(low, high)   # 1 9

#---------------------------------------------------------

# # SETS

# s = {3, 1, 3, 2}
# print(s)            # {1, 2, 3}  (duplicates removed)
# s.add(5)
# print(2 in s)       # True, and very fast
# print(set([1, 1, 2]))  # {1, 2}

#---------------------------------------------------------
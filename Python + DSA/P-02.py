
# s = "Python"
# print(s[0])    # P
# print(s[5])    # n
# print(s[-1])   # n  (last character)
# print(len(s))  # 6

# x = "Claude"
# print(x[0])
# print(x[-1])
# print(x[6])

#---------------------------------------------------------

# s = "Python"
# print(s[0:3])   # Pyt   (index 0, 1, 2)
# print(s[2:])    # thon  (from 2 to the end)
# print(s[:4])    # Pyth  (from the start to 3)
# print(s[::-1])  # nohtyP (reversed)

# x = input("Enter your word: ")
# print(x[0:-1])

# y = input("Enter your word: ")
# z = y[::-1]
# if y==z:
#     print("Palindrome")
# else:
#     print("Not Palindrome")

# x = input("Enter your word: ")
# print(x[1:-1])

# y = input("Enter your word: ")
# print(y == y[::-1])

#---------------------------------------------------------

# s = "hello"
# for ch in s:
#     print(ch)          # h e l l o (one per line)

# for i in range(len(s)):
    # print(i, s[i])     # 0 h, 1 e, ...

# s = input("Enter your word: ")
# count = 0
# for ch in s:
#     if ch in "aeiou":
#         count += 1
# print(count)

#---------------------------------------------------------

# s = "Hello World"
# print(s.lower())          # hello world
# print(s.upper())          # HELLO WORLD
# print(s.split())          # ['Hello', 'World']
# print(s.replace("o", "0"))  # Hell0 W0rld
# print(s.count("l"))       # 3

# x = input("Enter your word: ")
# y = x.split()
# print(len(y))

#---------------------------------------------------------

# words = ["I", "love", "Python"]
# print(" ".join(words))   # I love Python
# print("-".join(words))   # I-love-Python

# x = input("Enter your word: ")
# y = x.split()
# y = y[::-1]
# print(" ".join(y))

#---------------------------------------------------------

#LISTS

# nums = [5, 2, 8, 1]
# print(nums[0])       # 5
# nums.append(10)      # [5, 2, 8, 1, 10]
# nums[1] = 99         # [5, 99, 8, 1, 10]
# print(len(nums))     # 5
# print(nums)

#---------------------------------------------------------

# nums = [3, 9, 2, 7]
# largest = nums[0]          # start: assume the first is the biggest
# for num in nums:           # look at every number
#     if num > largest:      # found a bigger one?
#         largest = num      # remember it instead

# print(largest)             # 9
# print(nums)

# nums = [-5, -2, -9]
# smallest = nums[0]
# for num in nums:
#     if num < smallest:
#         smallest = num

# print(smallest)

#---------------------------------------------------------

# nums = [1, 2, 3, 4]
# squares = []              # start empty
# for num in nums:
#     squares.append(num * num)
# print(squares)            # [1, 4, 9, 16]

#---------------------------------------------------------

## nums = [1,2,3,4,5,6,7,8,9]
# nums = [1,3,5,7]
# even = []
# for num in nums:
#     if num % 2 == 0:
#         even.append(num)
# print(even)

#---------------------------------------------------------

# nums = [3, 9, 2, 7]
# largest = float('-inf')
# second = float('-inf')

# for num in nums:
#     if num > largest:
#         second = largest                        # old 1st drops to 2nd (must come FIRST)
#         largest = num                           # new 1st
#     elif num > second and num != largest:
#         second = num                            # new 2nd only

# print(second)   # 7

#---------------------------------------------------------

# x = float('-inf')
# print(x)              # -inf
# print(-1000000 > x)   # True
# print(-99999999 > x)  # True, anything beats it

# float('-inf') is negative infinity: a value smaller than every possible number.
# Why use it: you need a starting value that the first real number is guaranteed to beat.

#---------------------------------------------------------

# # nums = [4, 1, 7, 1, 3]
# # nums = [5, 2, 8]
# nums = [2,2]
# Smallest = float('+inf')
# Second = float('+inf')
# for num in nums:
#     if num < Smallest:
#         Second = Smallest
#         Smallest = num
#     elif num < Second and num != Smallest:
#         Second = num
# print(Second)

#---------------------------------------------------------

# grid = [[1, 2], [3, 4], [5, 6]]
# print(grid[0])      # [1, 2]   (first row)
# print(grid[1][0])   # 3        (row 1, column 0)

# for row in grid:
#     print(row)      # each inner list

#---------------------------------------------------------

# nums = [3, 1, 4]
# nums.insert(0, 9)    # [9, 3, 1, 4]  insert at an index
# nums.pop()           # removes the last → [9, 3, 1]
# nums.remove(3)       # removes the first 3 → [9, 1]
# print(4 in nums)     # False  (membership check)
# print(nums + [7, 8]) # [9, 1, 7, 8]  joins two lists

#---------------------------------------------------------

#DICTS

# ages = {"Varun": 21, "Ravi": 23}
# print(ages["Varun"])        # 21
# ages["Anu"] = 20            # add a new key
# ages["Varun"] = 22          # update
# print("Ravi" in ages)       # True (checks keys), O(1)

# for name, age in ages.items():
#     print(name, age)


# counts = {}
# for ch in "banana":
#     counts[ch] = counts.get(ch, 0) + 1
# print(counts)   # {'b': 1, 'a': 3, 'n': 2}

#---------------------------------------------------------

# sentence = "the cat and the hat"
# words = sentence.split()
# counts = {}
# for word in words:
#     counts[word] = counts.get(word, 0) + 1
# print(counts)

#---------------------------------------------------------

#Comprehensions

# # Loop version
# squares = []
# for n in [1, 2, 3, 4]:
#     squares.append(n * n)

# # Comprehension: same result
# squares = [n * n for n in [1, 2, 3, 4]]     # [1, 4, 9, 16]

# # With a filter
# evens = [n for n in nums if n % 2 == 0]

# # Dict version:
# lengths = {w: len(w) for w in ["hi", "cat"]}   # {'hi': 2, 'cat': 3}

#---------------------------------------------------------

# # nums = [1, 2, 3, 4, 5, 6]
# # evens = [n for n in nums if n % 2 == 0]
# # print(evens)

# evens = [n for n in [1, 2, 3, 4, 5, 6] if n % 2 == 0]
# print(evens)

# # nums = {1, 2, 3, 4, 5}
# # squares = [n * n for n in nums]
# # print(squares)

# squares = {n: n * n for n in [1, 2, 3, 4, 5]}
# print(squares)

# upper_words = [w.upper() for w in ["hi", "cat"]]
# print(upper_words)

#---------------------------------------------------------

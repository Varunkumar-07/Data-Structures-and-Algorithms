# s = input("First word: ")
# t = input("Second word: ")

# count_s = {}
# count_t = {}

# for ch in s:
#     count_s[ch] = count_s.get(ch, 0) + 1

# for ch in t:
#     count_t[ch] = count_t.get(ch, 0) + 1

# print(count_s == count_t)



s = input("First word: ")
t = input("Second word: ")

count = {}

for ch in s:
    count[ch] = count.get(ch, 0) + 1

for ch in t:
    count[ch] = count.get(ch, 0) - 1

is_anagram = True
for value in count.values():
    if value != 0:
        is_anagram = False
        break

print(is_anagram)
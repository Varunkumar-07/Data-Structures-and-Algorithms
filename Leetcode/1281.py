n = int(input("Enter your number: "))
digit_sum = 0
digit_product = 1
while n > 0:
    # print(n % 10)
    digit_sum += n % 10
    digit_product *= n % 10
    n = n // 10 
# print(digit_sum)
# print(digit_product)
# final = digit_product - digit_sum
# print(final)
print(digit_product - digit_sum)
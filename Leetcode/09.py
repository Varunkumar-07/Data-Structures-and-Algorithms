n = int(input("Enter a number: "))
rev = 0
Original = n
while n > 0:
    d = n % 10
    rev = rev * 10 + d
    n = n //10

if rev == Original:
    print("True")
else:
    print("False")
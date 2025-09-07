num = int(input('Enter Number: '))
reversed_digit = 0
while num:
    d = num % 10
    reversed_digit = reversed_digit * 10 + d
    num = num // 10
print(reversed_digit)
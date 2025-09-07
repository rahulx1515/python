num = 854123
count = 0
if num == 0:
    count = 1
while num > 0:
    num = num // 10
    count += 1
    print(count)


# Sum of square of each digit of a given number
n = int(input('Enter number '))
s = 0
while n > 0:
    d = n % 10
    s = s + d ** d
    n = n // 10
print(s)

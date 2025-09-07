# Take user input
n = int(input("Enter a number: "))

# Convert the number to a string to easily count the number of digits
num_str = str(n)
num_digits = len(num_str)

# Calculate the sum of digits raised to the power of num_digits
sum_of_powers = 0
for digit in num_str:
    sum_of_powers += int(digit) ** num_digits

# Check if the sum of powers equals the original number
if sum_of_powers == n:
    print(f"{n} is an Armstrong number.")
else:
    print(f"{n} is not an Armstrong number.")

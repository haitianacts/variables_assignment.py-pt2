
# 1. 5 multiplied by 6
num1 = int(input("Enter the first number for multiplication:\n"))
num2 = int(input("Enter the second number for multiplication:\n"))
ans1 = num1 * num2
print("The answer to your query is:", ans1)

# 2. 8 divided by 3
num3 = int(input("Enter the numerator for division:\n"))
num4 = int(input("Enter the denominator for division:\n"))
ans2 = num3 / num4
print("The answer to your query is:", round(ans2, 8))

# 3. 8 divided by 3 without the remainder
ans3 = num3 // num4
print("The answer to your query is:", ans3)

# 4. 8 modulo 3 (remainder only)
ans4 = num3 % num4
print("The answer to your query is:", ans4)

# 5. 4200000 add 23090
num5 = int(input("Enter the first number to add:\n"))
num6 = int(input("Enter the second number to add:\n"))
ans5 = num5 + num6
print("The answer to your query is:", ans5)

# 6. 4200000 subtract 7633
num7 = int(input("Enter the first number to subtract from:\n"))
num8 = int(input("Enter the number to subtract:\n"))
ans6 = num7 - num8
print("The answer to your query is:", ans6)

# Print your name at the end
print("Program written by: Jordan Dejadin")

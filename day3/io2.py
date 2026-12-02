# Write a Python program that takes an employee's basic salary as input.

# Calculate:
# - HRA = 20% of basic salary
# - DA = 10% of basic salary
# - Total Salary = Basic Salary + HRA + DA
# Print the salary breakdown

x = int(input("Enter basic salary: "))
HRA = (20/100) * x
DA = (10/100) * x
Total_Salary = x + HRA + DA

print(int(Total_Salary))




# Write a Python program that takes time in minutes as input and converts it into:
# - Hours
# - Remaining minutes
# For example, if the user enters 150 minutes, the output should be:


x = int(input("Time in minutes: "))
hours = int(x / 60)
remaining_minutes = x % 60

print ("Hours: ", end="")
print (hours)
print ("Remaining Minutes: ", end="")
print (remaining_minutes)

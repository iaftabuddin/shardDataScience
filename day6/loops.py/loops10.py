#Write a program that takes an integer n and prints the cube of every number from 1 to n.
while True:
    num = int(input("n = "))

    while num > 0:
        print(num**3)
        num -= 1
    again = input("Do you want to continue? (y/n): ")
    if again.lower() != 'y':
        break
    else:
        continue
    
        




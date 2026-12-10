#Print numbers from 1 to 50 .For each number, print "Fizz" if it is divisible by 3,
# "Buzz" if it is divisible by 5, and "FizzBuzz" if it is divisible by both 3 and 5.
#  Otherwise, print the number itself.

for num in range(1, 51):
    if num % 3 == 0 and num % 5 == 0:
        print("FizzBuzz")
    elif num % 3 == 0:
        print ("Fizz")
    elif num % 5 == 0:
        print ("Buzz") 
    else:
        print(num)

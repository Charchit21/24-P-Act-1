#Program to check if the number is prime or not
from math import sqrt

number =int(input("Enter the Number: "))
print("/n")

# If given number is greater than 1
if number > 1:
    # Check if the number is divisible from 2 to the number-1
    for i in range(2,number):
        #if divisible by any number the number is not a prime number
        if (number % i)== 0:
            print(number," is not a prime number")
            break
    else:
        print(number," is a prime number")
else:
    print(number," is not a prime number")

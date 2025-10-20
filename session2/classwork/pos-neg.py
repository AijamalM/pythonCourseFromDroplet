num1=int(input("Enter your number: "))
num2=int(input("Enter your divisible number: "))

if num1 > 0 and num1 % num2 == 0:
   print(f"{num1} is positive number and {num1} is divisible by {num2}")
elif num1 > 0 and num1 % num2 != 0:
    print(f"{num1} is a positive number and {num1} is not divisible by {num2}")
elif num1 < 0 and num1 % num2 ==0:
    print(f"{num1} is a negative number and {num1} is divisible by {num2}")  
elif num1 < 0 and num1 % num2 !=0:
    print(f"{num1} is a negative number and {num1} is not divisible by {num2}")          

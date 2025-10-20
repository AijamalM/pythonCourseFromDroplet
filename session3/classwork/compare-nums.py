int1=int(input("Integer 1: "))
int2=int(input("Integer 2: "))

if int1 > int2:
    print(f"{int1} is greater than {int2}")
elif int1 < int2:
    print(f"{int2} is greater than {int1}")
else:
    print(f"{int1} is equal to {int2}")
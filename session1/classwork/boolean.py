false = False
true = True

print(True and True) #true
print(False and False) #false
print(True and False) #false
print(False and True) #false

print( True and False or True and not False)  #true
print(False and not False or False or True and not True) #false

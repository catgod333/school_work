def some_function(var1,name):
    num_modified = var1 + name
    return num_modified


number = input("Enter a number:")
number = float(number)
name = input("Enter a cat:")
name = float(name)
value = some_function(number,name)
print(value)
    
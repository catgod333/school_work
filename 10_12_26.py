#1
total = 0
while total <= 50:
    number = input("Enter the number : ")
    number = int(number)
    total = total + number
print("total is ",total)
#2
num = input("Enter number ")
num = int(num)
while num <= 5:
    num = input("Enter number ")
    num = int(num)
print("The last number your entered was a ",num)
#3
num1 = input("Enter the number : ")
num1 = int(num1)
num2 = input("Enter the second number : ")
num2 = int(num2)
total1 = num1 + num2
keep_looping = "yes"
while keep_looping == "yes":
    num3 = input("Enter the number :")
    total1 = total1 + int(num3)
    keep_looping = input("Add another number? (yes/no)")
print("total =",total1)
#4
total = 1
name = input('Who do you want to invite to a party?: ')
yorn = input('Would you like to invite anybody else? (yes/no): ')
while yorn == 'yes':
    name = input('Who do you want to invite to a party?: ')
    total = total + 1
    yorn = input('Would you like to invite anybody else? (yes/no): ')
if yorn == 'no':
    print(total, 'people are coming to your party')
#5
compnum = 50
Number = input("Enter a number: ")
Number = int(Number)
guess = 1
while Number != 50:
    Number = input("Enter a number: ")
    Number = int(Number)
    if Number < 50:
        print("too small ")
    elif Number > 50:
        print("too big ")
    guess = guess+1
else:
    print("Well done, you took",guess,"attempts")
    
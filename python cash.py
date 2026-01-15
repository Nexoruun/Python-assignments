#Highschool assignments
import math
print("Enter total price:")
price = float(input())
print("enter the total amount of cash received:")
cash = int(input())
while cash < price:
    print("Needs more money")
    print("Enter cash receiced:")
    cash = int(input())
    print('change')

cash = cash * 100
price = price * 100

change = cash - price
twenty = int(change // 2000)
print(twenty,"$20 bill")
change = change % 2000
ten = int(change // 1000)
print(ten,"$10 bill")
change = change % 1000
five = int(change // 500)
print(five,"$5 bill")
change = change % 500
two = int(change // 200)
print(two,"$2 coin")
change = change % 200
one = int(change // 100)
print(one,"$1 coin")
change = change % 100
quarters = int (change // 25)
print(quarters,"quarters")
change = change % 25
dimes = int(change // 10)
print(dimes,"dimes")
change = change % 10
nickels = int(change // 5)
print(nickels,"nickels")
change = change % 5
pennies = int(change // 1)
print(pennies,"pennies")

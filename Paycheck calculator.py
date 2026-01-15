print("please enter your work hours")
hours=int(input())
print('you have a total of',(hours),'hours')
# The inputs the number of hours.
print('please enter total sales')
sales=int(input())
print('you have a total of',(sales),'sales')
# This inputs the number of sales.
totalhours=hours * 10
totalsales=sales * 7
paycheck= totalhours + totalsales
totalhours=hours * 15
totalsales=sales * 0
paycheck2= totalhours + totalsales
totalhours=hours * 5
totalsales=sales * 12
paycheck3= totalhours + totalsales
#this calculates the paycheck
print('paycheck is',max(paycheck,paycheck2,paycheck3))
#This print the max amount you can be paid

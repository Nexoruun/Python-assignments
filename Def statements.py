#Highschool python practice / assignements
#Def_statements.py

def inchestocm(inch):
    return inch*2.54
def cmtoinches(cm):
    return cm/2.54
def feettocm(feet):
    return feet*30
def cmtofeet(cm):
    return cm/30
def yardstom(yards):
    return m/0.91
def mtoyards(m):
    return m/0.91
def milestokm(miles):
    return miles*1.6
def kmtomiles(km):
    return km/1.6
#allows the measurments to be converted
print ("Choose the conversion you want to make")
print ("1.inches to cm")
print ("2.cm to includes")
print ("3.feet to cm")
print ("4.cm to feet")
print ("5.yards to m")
print ("6.m to yards")
print ("7.miles to km")
print ("8.km to miles")
choice=int(input())
#allows user to input the number they would like have converted
print ("what number would you like to convert")
x = float(input())
if choice ==1:
    print(inchestocm(x))
elif choice ==2:
    print(cmtoinches(x))
elif choice ==3:
    print(feettocm(x))
elif choice ==4:
    print(cmtofeet(x))
elif choice ==5:
    print(yardsticm(x))
elif choice ==6:
    print(mtoyards(x))
elif choice ==7:
    print(milestokm(x))
elif choice ==8:
    print(kmtomiles(x))
#gives the output                                 

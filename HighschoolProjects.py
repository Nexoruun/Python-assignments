#Highschool python practice / assignements
#Computer_schecudle.py
print("what time is it?")
time = float (input())
if time < 8.40:
    print("before school")
elif time <= 10.00:
    # we dont need to check if it's after 8:40, because of
    # the if above 
    print("computer sci.")
elif time < 10.10:
    print("break")
elif time <= 11.35:
    print("Marketing")
elif time < 12.25:
    print("Lunch")
elif time <= 13.45:
    print("English")
elif time < 13.55:
    print("break")
elif time <= 15.20:
    print ("Math")
else:
    print("school is over")

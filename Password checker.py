print ("please enter username")
Username=input()
print ("please enter password")
Password=input()
#Allow you to input your password
if Username == "tbd79" and Password == "kryptic":
        print ("Login successful!")
#If passwword is correct then its prints login is successful
elif Username != "tbd79" and Password !="kryptic":
    print("username and password did not match")
#if the username and password is wrong then it prints there both wrong
else:
    print ("Password or username did not match!")
#if only one of them match then it prints one or the other is wrong

#Highschool assignments
print('Enter 5 word messages:')
#this allows to input the different set of five letter word
print('=')
Word1 = input()
print('=')
Word2 = input()
print('=')
Word3 = input()
print('=')
Word4 = input()
print('=')
Word5 = input()
#this set only the middle letter of each word
Firstletter = len(Word1) // 2
Word1 = Word1[Firstletter]

secondletter = len(Word2) // 2 
Word2 = Word2[secondletter]

thridletter = len(Word3) // 2
Word3 = Word3[thridletter]

fourthletter = len(Word4) // 2
Word4 = Word4[fourthletter]

fifthletter = len(Word5) // 2
Word5 = Word5[fifthletter]
#this combind the middle letters form the 5 words into one and prints it
Code = Word1 + Word2 + Word3 + Word4 + Word5
print('secrect code is')
print(Code)

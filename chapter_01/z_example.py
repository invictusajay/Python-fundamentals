#This program says hello and asks for my name.

print('What is your name?') 
myname = input('>')
print('Hello! ' + myname)
print(' the length of your name is: ')
print(len(myname))         
print('What is your age?')
myage= input('>')
print('You will be ' + str(int(myage) + 1) + ' in a year.')

#Part I: Genie Program 1
print('I am a genie. You have three wishes.')
wish1=input('What would you like to wish for?')
wish2=input('What would you like to wish for?')
wish3=input('What would you like to wish for?')
print('Your wishes are' + wish1 +',' +wish2 +' and' +wish3)

#Part II: Genie Program 2
print('I am a genie. You have three wishes.')
question='What would you like to wish for?'
wish1= input (question)
wish2= input(question)
wish3= input(question)
a= wish1
wish1=wish2
wish2=wish3
wish3=a
print('Your wishes are' + wish1 +',' +wish2 +' and' +wish3)

#Challenge
a=8
b=5
a=a+b
b=a-b
a=a-b
print('The value of a is', a)
print('The value of b is', b)

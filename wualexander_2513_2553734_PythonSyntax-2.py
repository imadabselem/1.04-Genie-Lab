#Part one Genie Program 1
print("I am a genie. You have 3 wishes")

FirstWish = input("What would you like to wish for: ")
SecondWish = input("What would you like to wish for: ")
ThirdWish = input("What would you like to wish for: ")

print("Your wish is", FirstWish+"," ,SecondWish + ",","and",ThirdWish)



###Part two Genie Program 2
print("I am a genie. You have 3 wishes")

QuestionVarible = "What would you like to wish for: "

FirstWish = input(QuestionVarible)
SecondWish = input(QuestionVarible)
ThirdWish = input(QuestionVarible)

Scapegoat1 = FirstWish

FirstWish = SecondWish
SecondWish = ThirdWish
ThirdWish = Scapegoat1

print("Your wish is", FirstWish+"," ,SecondWish + ",","and",ThirdWish)


#Challenge
a = 20
b = 10

a = a + b
b = a - b
a = a - b
print("A is now:",a)
print("B is now:",b)

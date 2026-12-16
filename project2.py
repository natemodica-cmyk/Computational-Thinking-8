points = 0

print("Welcome to the math test! Please answer all 5 questions!")
print("Question 1: What is 1+1?")
print("2")
print("11")
print("Window")
print("")
question1 = input("")
if question1 == "2" or question1 == "two":
    print("Correct!")
    points += 1

elif question1 == "11" or question1 == "eleven":
    print("Sorry, that is incorrect.")

else:
    print("Why would you think that!")

print("Question 2: What is 5*9?")
print("63")
print("45")
print("12")
print("")
question2 = input("")
if question2 == "45" or question2 == "forty five":
    print("You got it right!")
    points += 1

elif question2 == "63" or question2 == "sixty three":
    print("Wrong!")

else:
    print("Obviously not!")

print("Question 3: What is 4^2?")
print("16")
print("8")
print("100")
print("")
question3 = input("")
if question3 == "16" or question3 == "sixteen":
    print("Wow! Correct!")
    points += 1

elif question3 == "8" or question3 == "eight":
    print("Close, but no!")

else:
    print("Of course thats wrong!")

print("Question 4: What is 8*15-71?")
print("21")
print("73")
print("49")
print("")
question4 = input("")
if question4 == "49" or question4 == "forty nine":
    print("Right! Amazing!")
    points += 1

elif question4 == "21" or question4 == "twenty one":
    print("You'll get it next time!")

else:
    print("No! Duh!")

print("Question 5: What is (10*4^3)-(13+34)")
print("605")
print("593")
print("-479")
print("")
question5 = input("")
if question5 == "593" or question5 == "five hundred and ninety three":
    print("You got it right!")
    points += 1

elif question5 == "-479" or question5 == "negative four hundred and seventy nine":
    print("Oops! Better  luck next time!")

else:
    print("That is unrealistic")

print("You finished the quiz!")
if points == 0:
    print("You got every question wrong! Go back to math class!")

elif points == 1:
    print("Only one question?! Try again!")

elif points == 2:
    print("Eh, a 2/5 is better than nothing.")

elif points == 3:
    print("3 out of 5. You passed! Barely.")

elif points == 4:
    print("4 questions correct! You are amazing!")

elif points == 5:
    print("Wow! All questions correct! Your a prodigy!")
    print("BONUS QUESTION!!!")
    print("Question 5: What is 6x^2-11x-35")
    print("-3.5")
    print("2")
    print("-10")
    print("")
    question5 = input("")
    if question5 == "-3.5" or question5 == "negative three point five":
        print("You get extra credit!!!")
        
    else:
       print("You got 100%, but failed the bonus question.")

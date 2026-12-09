correct_guess=9
number_of_guesses=0
while number_of_guesses<3:
    guess=int(input("guess a number between 1 and 10: "))
    number_of_guesses+=1
    if guess==correct_guess:
        print("You won!")
        break
else:
    print("try again later")
    
        









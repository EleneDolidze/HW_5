# თამაში უკუსვლაზე
# კომპიუტერი ირჩევს შემთხვევითობის პრინციპით რიცხვს 1-20 მდე, მოთამაშეს აქვს მხოლოდ 5 წამი რიცხვის გამოსაცნობად, თუ 5 წამში სწორ რიცხვს ვერ შეიყვანს, თამაში სრულდება და გამოდის ტექსტი "დრო ამოიწურა, თქვენ დამარცხდით".

from datetime import datetime, timedelta
import random

mynumber = random.randint(1, 20)
#print(mynumber)

print("Welcome to my game!")
print("Guess the number between 1 and 20!")
print("You have 5 seconds to guess it!")

while True:
    answer = input("Write 'start' to start the game or 'exit' to exit the game: ")

    if answer.lower() == 'start':
        beginning_time = datetime.now()
        #print(beginning_time)

        your_guess = input("Enter your guess: ")

        ending_time = datetime.now()
        #print(ending_time)


        if ending_time - beginning_time > timedelta(seconds=5):
            print(f"Time out! You lost! The number was {mynumber}.")
        elif your_guess.isdigit():
            if int(your_guess) == mynumber:
                print(f"You won! The number was {mynumber}.")
            else:
                print(f"Your answer is incorrect! The number was {mynumber}.")
        else:
            print("Enter only numbers between 1 and 20!")

    elif answer.lower() == 'exit':
        print("Exiting the game. Bye!")
        break
    else:
        print("Please write 'start' or 'exit'.")
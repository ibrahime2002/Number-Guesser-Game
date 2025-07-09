import random
play_again = 'y'
difficulty = ''
choice = ['easy','medium','hard']
while play_again == 'y':
    print("Welcome to the number guesser game")
    while difficulty not in choice:
        difficulty = input("Enter the difficulty level; Easy, Medium, Hard: ").lower()
    if difficulty == 'easy':
        max_attempts = 5 
        max_range = 10
    elif difficulty == 'medium':
        max_attempts = 5
        max_range = 20
    elif difficulty == 'hard':
        max_attempts = 5 
        max_range = 50
    num = random.randint(1,max_range)
    attempts = 0
    while attempts < max_attempts:
        try:
            guess = int(input(f"Guess a number between 1 and {max_range}: "))
            if (guess < 1 or guess > max_range):
                print(f"Please enter a number between 1 and {max_range}")
                continue
            attempts +=1
            if(guess == num):
                print("Your answer is correct!")
                break
            elif(guess < num):
                print("Too Low!")
            elif(guess > num):
                print("Too high")
        except ValueError:
            print("Invalid input, please enter a number!")

    else:
        print("The correct answer was: ", num)
    play_again = input("Do you want to play again? type y or n: ").lower()
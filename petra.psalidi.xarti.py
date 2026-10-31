from random import randrange
round = 0
score = [0, 0] # user, computer
history = []
print("Whoever reaches 3 points, wins")
print("Score: " + str(score))
while True:
    round += 1
    print('\nRound ' + str(round))
    # Eisodos xrisri
    user = input("Type rock, paper or scissors: ")
    while user not in ["rock", 'paper', "scissors"]:
        print('Wrong input')
        user = input("rock, paper or scissors: ")
    computer = randrange(0, 3)
    if computer == 0:
        computer_choice = 'rock'
    elif computer == 1:
        computer_choice = 'paper'
    else:
        computer_choice = 'scissors'
    print("\nPlayer: " + user)
    print("Computer: " + str(computer_choice))

    # Who won
    if user == 'rock' and computer == 1:
        winner = 'computer'
        print("Computer won")
    elif user == 'rock' and computer == 2:
        winner = 'user'
        print("User won")
    elif user == 'scissors' and computer == 1:
        winner = 'user'
        print("User won")
    elif user == 'scissors' and computer == 0:
        winner = 'computer'
        print("Computer won")
    elif user == 'paper' and computer == 0:
        winner = 'user'
        print("User won")
    elif user == 'paper' and computer == 2:
        winner = 'computer'
        print("Computer won")
    else:
        winner = 'nobody'
        print("Draw")


    if winner == 'user':
        score[0] += 1
    if winner == 'computer':
        score[1] += 1

    print("Player-Computer: " + str(score[0]) + '-' + str(score[1]))

    history.append('Round: ' + str(round) + ', ' + " User: " + user + ', ' + " Computer: " + computer_choice + ', ' + "Score: " + str(score[0]) + '-' + str(score[1]))

    if score[0] == 3:
        print("Winner: user\n")
        for items in history:
            print(items)
        break
    if score[1] == 3:
        print("Winner: computer\n")
        for items in history:
            print(items)
        break

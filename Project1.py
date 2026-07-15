import time

print("Guess a number from One to Ten")
box = 5
while True:
    player_guess = input("type in your guess:")
    print("The number is...")

    time.sleep(1)
    print(5)
    time.sleep(1)
    print(4)
    time.sleep(1)
    print(3)
    time.sleep(1)
    print(2)
    time.sleep(1)
    print(1)


    if int(player_guess) == 5:
        print("Correct!")
    if not int(player_guess) == 5:
        print("Guess again!")
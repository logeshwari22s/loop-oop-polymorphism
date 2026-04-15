secret_number=4
guess=0
while guess !=secret_number:
    guess=int(input("enter your guess:"))
    if guess==secret_number:
        print("correct! you guessed thr number.")
    else:
        print("wrong guess. try again!")
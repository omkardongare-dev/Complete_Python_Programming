import random

def game():
    print("You are playing the game..")
    score = random.randint(1, 100)

    # Fetch the hiscore

    with open("Chapter-09 Problems/hiscore.txt") as f:
        hiscore = f.read()
        if(hiscore != ""):
            hiscore = int(hiscore)
        else:
            hiscore = 0

        print(f"Your score: {score}")

        if(score>hiscore):
            # write a hiscore to the file

            with open("Chapter-09 Problems/hiscore.txt", "w") as f:
                f.write(str(score))

        return score

game()
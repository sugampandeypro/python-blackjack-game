import random
from art import logo
print(logo)
cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
user_card = []
computer_choice = []
user_choice = random.choice(cards)
user_card.append(user_choice)
user_choice = random.choice(cards)
user_card.append(user_choice)
print(f"Your cards:{user_card}")

computer_choice = []
computer_choice.append(random.choice(cards))
print(f"Computer's card:{computer_choice}")

user=input("Do you want to play a game of Blackjack? Type 'y' or 'n':")
if user=="y":
    ask=True
    while ask:
        user_1 = input("Type 'y' to get another card, type 'n' to pass:").lower()
        if user_1 == "y":
            user_card.append(random.choice(cards))
            user_score=0
            for i in user_card:
                user_score+=i;
            print(f"Your card:{user_card}, Current score:{user_score}")

            computer_score=0
            for i in computer_choice:
                computer_score+=i
            print(f"Computer's card:{computer_choice}, Current score:{computer_score}")

            if user_score>21 :
                if 11 in user_card:
                    user_card[user_card.index(11)]=1
            else:
                ask=False

        if user_1=="n":
            score=True
            while score:
                if computer_score<17:
                    computer_choice.append(random.choice(cards))
                else:
                    score=False

        if user_score > computer_score:
            print(f"User wins with score {user_score}")

        elif user_score < computer_score:
            print(f"Computer wins with score {computer_score}")
        else:
            print("Draw")
if user=="n":
    print("Thank U, Have a good one")
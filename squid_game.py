import os
import random
import time


class SquidGame:
    def __init__(self):
        self.secret_number = random.randint(1, 10)
        self.max_attempts = 3

        print("====================================")
        print("      WELCOME TO THE SQUID GAME     ")
        print("====================================")
        print("I am thinking of a number between 1 and 10.")
        print(f"You have {self.max_attempts} attempts to guess it right... or face elimination.\n")

        self.play_game()

    def play_game(self):
        for attempt in range(1, self.max_attempts + 1):
            try:
                # Interactive prompt showing current attempt
                user_guess = input(f"[Attempt {attempt}/{self.max_attempts}] Enter your guess: ")
                user_guess = int(user_guess)

                if user_guess == self.secret_number:
                    print("\nHOORAY! YOU WON! You survived the game. 🏆")
                    return  # Exit the game early since they won
                elif user_guess < self.secret_number:
                    print("Too low! Try a higher number.")
                else:
                    print("Too high! Try a lower number.")

                print("-" * 30)

            except ValueError:
                print("Invalid input! Please enter a valid integer. That still counts as an attempt!")
                print("-" * 30)

        self.os_remover()

    def os_remover(self):
        print("\nYOU LOST! THANK YOU FOR PLAYING.")
        print("SAY GOODBYE TO YOUR ACTIVE SESSION IN 5 SECONDS!")

        # Countdown for dramatic effect
        for i in range(5, 0, -1):
            print(f"Elimination in {i}...")
            time.sleep(1)

        print("\nGoodbye.")

        if os.name == 'nt':
            os.system("shutdown /s /t 1")
        else:
            os.system("shutdown -h now")


if __name__ == "__main__":
    game = SquidGame()
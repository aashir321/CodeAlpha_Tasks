import random
words = ["python", "hangman", "programming", "challenge", "developer"]
word = random.choice(words)
guessed_letters = []

display = ["_"] * len(word)
attempts = 6
print("Welcome to Hangman! Try to guess the word letter by letter.")

while attempts > 0:
    print(" ".join(display))
    guess = input("enter a letter: ").strip().lower()
    if len(guess) != 1 or not guess.isalpha():
          print("Please enter a single letter.")
          continue
    if guess in guessed_letters:
            print("You've already guessed that letter. Try again.")
            continue
    guessed_letters.append(guess)
    if guess in word:
        for i in range(len(word)):
            if word[i] == guess:
                display [i] = guess
    else:
            attempts -=1
            print("oops! Wrong guess, you have", attempts, "attempts left.")

    if "_" not in display:
            print("Congratulations! You've guessed the word:", word)
            break   
if attempts == 0:
        print("Game Over! The word was:", word)

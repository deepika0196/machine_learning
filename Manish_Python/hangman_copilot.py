import random
stages = [r'''
  +---+
  |   |
  O   |
 /|\  |
 / \  |
      |
=========
''', r'''
  +---+
  |   |
  O   |
 /|\  |
 /    |
      |
=========
''', r'''
  +---+
  |   |
  O   |
 /|\  |
      |
      |
=========
''', r'''
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========
''', r'''
  +---+
  |   |
  O   |
  |   |
      |
      |
=========
''', r'''
  +---+
  |   |
  O   |
      |
      |
      |
=========
''', r'''
  +---+
  |   |
      |
      |
      |
      |
=========
''']
wordlist=["aardvark","baboon","camel"]

def play_hangman():
    chosen_word = random.choice(wordlist).lower()
    word_length = len(chosen_word)

    # Game state
    lives = 6  # 6 incorrect guesses allowed (0 means final stage)
    display = ["_"] * word_length
    guessed_letters = set()

    print("Welcome to Hangman!")
    print("I'm thinking of a word with", word_length, "letters.")
    print(stages[- 1])  # Initial gallows (empty)
    print(" ".join(display))

    while lives > 0:
        guess = input("Guess a letter: ").strip().lower()

        if guess in guessed_letters:
            print(f"You already guessed '{guess}'. Try another letter.")
            continue

        guessed_letters.add(guess)

        # Check guess
        if guess in chosen_word:
            # Reveal all positions of the guessed letter
            for i, ch in enumerate(chosen_word):
                if ch == guess:
                    display[i] = guess
            print("Good guess!")
        else:
            lives -= 1
            print(f"Wrong guess! You lose a life. Lives left: {lives}")

        stage_index = len(stages) - 1 - lives
        print(stages[lives])
        print("Guessed so far:", ", ".join(sorted(guessed_letters)))
        print("Word:", " ".join(display))

        # Win condition
        if "_" not in display:
            print("\n🎉 You win! The word was:", chosen_word)
            return

    # If loop ends with lives == 0, player loses
    print("\n💀 You lose! The word was:", chosen_word)

if __name__ == "__main__":
    play_hangman()



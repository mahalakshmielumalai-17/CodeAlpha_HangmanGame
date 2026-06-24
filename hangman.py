import random

def play_hangman():
    # 1. Predefined list of 5 words
    words = ["python", "coding", "alpha", "intern", "github"]
    secret_word = random.choice(words)
    
    # Using a set for guessed letters makes lookups much faster
    guessed_letters = set()
    attempts_left = 6 # Limit incorrect guesses to 6
    
    print("--- Welcome to Hangman Game! ---")
    print(f"The word has {len(secret_word)} letters.")

    # 2. Main game loop using a while loop
    while attempts_left > 0:
        # Displaying the word with underscores for unguessed letters
        display_word = ""
        for letter in secret_word:
            if letter in guessed_letters:
                display_word += letter + " "
            else:
                display_word += "_ "
        
        print("\nWord: " + display_word.strip())
        print(f"Attempts left: {attempts_left}")
        
        # 3. Basic console input
        guess = input("Guess a letter: ").lower().strip()
        
        # Input validation
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single valid letter.")
            continue
            
        if guess in guessed_letters:
            print("You already guessed that letter!")
            continue
            
        guessed_letters.add(guess)
        
        # 4. If-else logic to check the guess
        if guess not in secret_word:
            attempts_left -= 1
            print(f"Wrong guess! '{guess}' is not in the word.")
        else:
            print(f"Good job! '{guess}' is in the word.")
            
        # Corrected Win Condition Check (Triggers immediately)
        # Checks if all letters in the secret word have been guessed
        if all(letter in guessed_letters for letter in secret_word):
            print(f"\n🎉 Congratulations! You guessed the word correctly: '{secret_word}'")
            break
            
    # Lose condition check
    if attempts_left == 0:
        print(f"\nGame Over! The correct word was: '{secret_word}'")

if __name__ == "__main__":
    play_hangman()

# task is about creating a hangman game in which user has 6 chances to guess the correct word
# List of predefined words
word = ["python","coding", "react","javascript","html","css"]
import random

# Randomly select a word
word = random.choice(word)

# Create blanks
display = ["_"] * len(word)

# Number of wrong guesses allowed
chances = 6

# Store guessed letters
guessed_letters = []

print(" Welcome to Hangman!")
print("Guess the word one letter at a time.")

# Game loop
while chances > 0 and "_" in display:

    print("\nWord:", " ".join(display))
    print("Remaining chances:", chances)

    guess = input("Enter a letter: ").lower()

    # Check if already guessed
    if guess in guessed_letters:
        print("⚠ You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    # Correct guess
    if guess in word:
        print("✅ Correct!")

        for i in range(len(word)):
            if word[i] == guess:
                display[i] = guess

    # Wrong guess
    else:
        chances -= 1
        print("❌ Wrong!")

# Game result
if "_" not in display:
    print("\n🎉 Congratulations!")
    print("You guessed the word:", word)
else:
    print("\n💀 Game Over!")
    print("The correct word was:", word)
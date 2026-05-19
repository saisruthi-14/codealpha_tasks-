import random

words = ["python", "computer", "hangman", "programming", "developer"]

word = random.choice(words)

guessed_letters = []
incorrect_guesses = 0
max_incorrect = 6

hidden_word = ["_"] * len(word)

print("🎮 Welcome to Hangman Game!")
print("Guess the word one letter at a time.")
print("You have 6 incorrect guesses allowed.\n")

while incorrect_guesses < max_incorrect and "_" in hidden_word:
    print("Word:", " ".join(hidden_word))
    print("Incorrect guesses left:", max_incorrect - incorrect_guesses)
    
    guess = input("Enter a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("⚠ Please enter only one alphabet letter.\n")
        continue

    if guess in guessed_letters:
        print("⚠ You already guessed that letter.\n")
        continue

    guessed_letters.append(guess)

    if guess in word:
        print("✅ Correct guess!\n")
        for i in range(len(word)):
            if word[i] == guess:
                hidden_word[i] = guess
    else:
        incorrect_guesses += 1
        print("❌ Wrong guess!\n")

if "_" not in hidden_word:
    print("🎉 Congratulations! You guessed the word:", word)
else:
    print("💀 Game Over! The correct word was:", word)
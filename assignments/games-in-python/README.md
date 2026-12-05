
# 📘 Assignment: Hangman Game Challenge

## 🎯 Objective

Build the classic word-guessing game where players guess letters to reveal a hidden word before running out of attempts. You will practice string manipulation, loops, conditionals, and random selection along the way.

## 📝 Tasks

### 🛠️ Select a Random Word

#### Description
Create a predefined list of words and randomly choose one word each time a new game starts. The chosen word is the hidden word the player must guess.

#### Requirements
Completed program should:

- Store a predefined list of words
- Randomly select a word from the list at the start of each game

### 🛠️ Accept Guesses and Show Progress

#### Description
Ask the player for letter guesses and display the current state of the hidden word after each guess.

#### Requirements
Completed program should:

- Accept one letter guess at a time from the user
- Show the current progress in `_ _ _` format, revealing letters that have been guessed correctly

### 🛠️ Track Attempts and End the Game

#### Description
Keep count of incorrect guesses and decide when the game is over.

#### Requirements
Completed program should:

- Track the number of incorrect guesses remaining
- End the game when the word is fully guessed or no attempts remain
- Display a win or lose message when the game ends

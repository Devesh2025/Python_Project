#!/usr/bin/env python3
"""
Hangman Game
Classic word guessing game with ASCII art
"""

import random

# Word categories
WORD_LISTS = {
    "animals": [
        "elephant", "giraffe", "penguin", "kangaroo", "dolphin", 
        "cheetah", "butterfly", "octopus", "flamingo", "koala"
    ],
    "countries": [
        "australia", "brazil", "canada", "denmark", "egypt",
        "france", "germany", "iceland", "japan", "mexico"
    ],
    "fruits": [
        "apple", "banana", "cherry", "dragonfruit", "elderberry",
        "fig", "grape", "honeydew", "kiwi", "lemon"
    ],
    "technology": [
        "computer", "smartphone", "internet", "software", "keyboard",
        "algorithm", "database", "programming", "cybersecurity", "artificial"
    ],
    "sports": [
        "basketball", "football", "tennis", "baseball", "cricket",
        "swimming", "volleyball", "badminton", "hockey", "boxing"
    ]
}

# Hangman ASCII art stages
HANGMAN_STAGES = [
    """
       --------
       |      |
       |      
       |     
       |      
       |     
    --------
    """,
    """
       --------
       |      |
       |      O
       |     
       |      
       |     
    --------
    """,
    """
       --------
       |      |
       |      O
       |      |
       |      
       |     
    --------
    """,
    """
       --------
       |      |
       |      O
       |     /|
       |      
       |     
    --------
    """,
    """
       --------
       |      |
       |      O
       |     /|\\
       |      
       |     
    --------
    """,
    """
       --------
       |      |
       |      O
       |     /|\\
       |     / 
       |     
    --------
    """,
    """
       --------
       |      |
       |      O
       |     /|\\
       |     / \\
       |     
    --------
    GAME OVER!
    """
]

class HangmanGame:
    def __init__(self, word, category):
        self.word = word.lower()
        self.category = category
        self.guessed_letters = set()
        self.incorrect_guesses = 0
        self.max_incorrect = 6
        self.game_over = False
        self.won = False
    
    def get_display_word(self):
        """Return word with unguessed letters as underscores"""
        return ' '.join(letter if letter in self.guessed_letters else '_' 
                       for letter in self.word)
    
    def guess_letter(self, letter):
        """Process a letter guess"""
        letter = letter.lower()
        
        # Check if already guessed
        if letter in self.guessed_letters:
            return "already_guessed"
        
        # Add to guessed letters
        self.guessed_letters.add(letter)
        
        # Check if letter is in word
        if letter in self.word:
            # Check if word is complete
            if all(letter in self.guessed_letters for letter in self.word):
                self.game_over = True
                self.won = True
            return "correct"
        else:
            self.incorrect_guesses += 1
            if self.incorrect_guesses >= self.max_incorrect:
                self.game_over = True
                self.won = False
            return "incorrect"
    
    def get_hangman_display(self):
        """Get current hangman ASCII art"""
        return HANGMAN_STAGES[self.incorrect_guesses]
    
    def get_guessed_letters_display(self):
        """Get formatted string of guessed letters"""
        if not self.guessed_letters:
            return "None"
        
        sorted_letters = sorted(self.guessed_letters)
        correct = [l for l in sorted_letters if l in self.word]
        incorrect = [l for l in sorted_letters if l not in self.word]
        
        display = ""
        if correct:
            display += "Correct: " + ", ".join(correct.upper())
        if incorrect:
            if display:
                display += " | "
            display += "Incorrect: " + ", ".join(incorrect.upper())
        
        return display
    
    def display_game_state(self):
        """Display current game state"""
        print("\n" + "=" * 60)
        print(f"Category: {self.category.upper()}")
        print("=" * 60)
        print(self.get_hangman_display())
        print("=" * 60)
        print(f"\nWord: {self.get_display_word()}")
        print(f"\nGuessed Letters: {self.get_guessed_letters_display()}")
        print(f"Remaining Guesses: {self.max_incorrect - self.incorrect_guesses}")
        print("=" * 60)

def play_game(word, category):
    """Play a single game of Hangman"""
    game = HangmanGame(word, category)
    
    print("\n🎮 Starting new game!")
    print(f"The word has {len(word)} letters.")
    
    while not game.game_over:
        game.display_game_state()
        
        # Get player input
        guess = input("\nGuess a letter (or type 'quit' to exit): ").strip().lower()
        
        if guess == 'quit':
            print(f"\nThe word was: {word.upper()}")
            return None
        
        # Validate input
        if len(guess) != 1:
            print("Please enter a single letter!")
            continue
        
        if not guess.isalpha():
            print("Please enter a valid letter!")
            continue
        
        # Process guess
        result = game.guess_letter(guess)
        
        if result == "already_guessed":
            print(f"\n⚠️  You already guessed '{guess.upper()}'!")
        elif result == "correct":
            print(f"\n✓ Correct! '{guess.upper()}' is in the word!")
        elif result == "incorrect":
            print(f"\n✗ Wrong! '{guess.upper()}' is not in the word.")
    
    # Game ended - show final state
    game.display_game_state()
    
    if game.won:
        print("\n🎉 CONGRATULATIONS! You won!")
        print(f"The word was: {word.upper()}")
        return True
    else:
        print("\n💀 Game Over! You lost!")
        print(f"The word was: {word.upper()}")
        return False

def display_categories():
    """Display available word categories"""
    print("\n" + "=" * 60)
    print("                WORD CATEGORIES")
    print("=" * 60)
    for i, category in enumerate(WORD_LISTS.keys(), 1):
        word_count = len(WORD_LISTS[category])
        print(f"{i}. {category.title()} ({word_count} words)")
    print("=" * 60)

def display_stats(stats):
    """Display game statistics"""
    if stats['games_played'] == 0:
        print("\nNo games played yet!")
        return
    
    win_rate = (stats['games_won'] / stats['games_played']) * 100
    
    print("\n" + "=" * 60)
    print("                   STATISTICS")
    print("=" * 60)
    print(f"Games Played:  {stats['games_played']}")
    print(f"Games Won:     {stats['games_won']}")
    print(f"Games Lost:    {stats['games_lost']}")
    print(f"Win Rate:      {win_rate:.1f}%")
    print("=" * 60)

def main():
    print("=" * 60)
    print("                 HANGMAN GAME")
    print("=" * 60)
    print("\nGuess the word one letter at a time!")
    print("You have 6 incorrect guesses before game over.")
    
    stats = {
        'games_played': 0,
        'games_won': 0,
        'games_lost': 0
    }
    
    while True:
        print("\n" + "=" * 60)
        print("Main Menu:")
        print("1. Play game")
        print("2. Choose category")
        print("3. View statistics")
        print("4. How to play")
        print("5. Exit")
        print("=" * 60)
        
        choice = input("\nEnter your choice (1-5): ")
        
        if choice == '1':
            # Play with random category
            category = random.choice(list(WORD_LISTS.keys()))
            word = random.choice(WORD_LISTS[category])
            
            result = play_game(word, category)
            
            if result is not None:
                stats['games_played'] += 1
                if result:
                    stats['games_won'] += 1
                else:
                    stats['games_lost'] += 1
        
        elif choice == '2':
            # Choose specific category
            display_categories()
            try:
                cat_choice = int(input("\nSelect category (1-5): "))
                categories = list(WORD_LISTS.keys())
                
                if 1 <= cat_choice <= len(categories):
                    category = categories[cat_choice - 1]
                    word = random.choice(WORD_LISTS[category])
                    
                    result = play_game(word, category)
                    
                    if result is not None:
                        stats['games_played'] += 1
                        if result:
                            stats['games_won'] += 1
                        else:
                            stats['games_lost'] += 1
                else:
                    print("Invalid category selection!")
            except ValueError:
                print("Please enter a valid number!")
        
        elif choice == '3':
            display_stats(stats)
        
        elif choice == '4':
            print("\n" + "=" * 60)
            print("                  HOW TO PLAY")
            print("=" * 60)
            print("""
1. A random word will be chosen from a category
2. You'll see blanks representing each letter
3. Guess one letter at a time
4. Correct guesses reveal the letter's position(s)
5. Incorrect guesses add to the hangman drawing
6. You have 6 incorrect guesses before game over
7. Win by guessing all letters before hangman is complete

Tips:
• Start with common vowels (A, E, I, O, U)
• Then try common consonants (R, S, T, N, L)
• Look for common letter patterns
• Consider the category for clues
            """)
            print("=" * 60)
        
        elif choice == '5':
            display_stats(stats)
            print("\nThanks for playing Hangman! 🎮")
            break
        
        else:
            print("Invalid choice. Please select 1-5.")

if __name__ == "__main__":
    main()

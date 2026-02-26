#!/usr/bin/env python3
"""
Number Guessing Game
Try to guess the secret number with hints
"""

import random

def play_game(min_num=1, max_num=100, max_attempts=None):
    """Play a single round of the guessing game"""
    secret_number = random.randint(min_num, max_num)
    attempts = 0
    guesses = []
    
    print(f"\n🎯 I'm thinking of a number between {min_num} and {max_num}")
    if max_attempts:
        print(f"You have {max_attempts} attempts to guess it!")
    print("=" * 50)
    
    while True:
        attempts += 1
        
        # Check if max attempts reached
        if max_attempts and attempts > max_attempts:
            print(f"\n❌ Game Over! You've used all {max_attempts} attempts.")
            print(f"The secret number was: {secret_number}")
            return False
        
        # Get user input
        try:
            if max_attempts:
                remaining = max_attempts - attempts + 1
                guess = int(input(f"\nAttempt {attempts}/{max_attempts}: Enter your guess: "))
            else:
                guess = int(input(f"\nAttempt {attempts}: Enter your guess: "))
        except ValueError:
            print("Please enter a valid number!")
            attempts -= 1
            continue
        
        # Check if guess is in range
        if guess < min_num or guess > max_num:
            print(f"Please guess a number between {min_num} and {max_num}!")
            attempts -= 1
            continue
        
        # Check if already guessed
        if guess in guesses:
            print(f"You already guessed {guess}! Try a different number.")
            attempts -= 1
            continue
        
        guesses.append(guess)
        
        # Check the guess
        if guess < secret_number:
            difference = secret_number - guess
            print("📈 Too low!", end=" ")
            
            # Give hints based on how close
            if difference <= 5:
                print("(Very close!)")
            elif difference <= 10:
                print("(Close!)")
            elif difference <= 20:
                print("(Getting warmer)")
            else:
                print("(Way off)")
        
        elif guess > secret_number:
            difference = guess - secret_number
            print("📉 Too high!", end=" ")
            
            # Give hints based on how close
            if difference <= 5:
                print("(Very close!)")
            elif difference <= 10:
                print("(Close!)")
            elif difference <= 20:
                print("(Getting warmer)")
            else:
                print("(Way off)")
        
        else:
            print(f"\n🎉 Congratulations! You guessed it!")
            print(f"The number was {secret_number}")
            print(f"It took you {attempts} attempt(s)")
            
            # Score rating
            if attempts == 1:
                print("⭐⭐⭐ PERFECT! First try!")
            elif attempts <= 3:
                print("⭐⭐ Excellent!")
            elif attempts <= 7:
                print("⭐ Good job!")
            else:
                print("Better luck next time!")
            
            return True

def display_stats(stats):
    """Display game statistics"""
    if not stats['games_played']:
        print("\nNo games played yet!")
        return
    
    print("\n" + "=" * 50)
    print("                 STATISTICS")
    print("=" * 50)
    print(f"Games Played: {stats['games_played']}")
    print(f"Games Won: {stats['games_won']}")
    print(f"Win Rate: {stats['games_won']/stats['games_played']*100:.1f}%")
    if stats['total_attempts']:
        print(f"Average Attempts: {stats['total_attempts']/stats['games_won']:.1f}")
    print("=" * 50)

def main():
    print("=" * 50)
    print("           NUMBER GUESSING GAME")
    print("=" * 50)
    
    stats = {
        'games_played': 0,
        'games_won': 0,
        'total_attempts': 0
    }
    
    while True:
        print("\nGame Modes:")
        print("1. Easy (1-50, unlimited attempts)")
        print("2. Medium (1-100, 10 attempts)")
        print("3. Hard (1-200, 8 attempts)")
        print("4. Custom")
        print("5. View Statistics")
        print("6. Exit")
        
        choice = input("\nSelect mode (1-6): ")
        
        if choice == '1':
            stats['games_played'] += 1
            won = play_game(1, 50)
            if won:
                stats['games_won'] += 1
        
        elif choice == '2':
            stats['games_played'] += 1
            won = play_game(1, 100, 10)
            if won:
                stats['games_won'] += 1
        
        elif choice == '3':
            stats['games_played'] += 1
            won = play_game(1, 200, 8)
            if won:
                stats['games_won'] += 1
        
        elif choice == '4':
            try:
                min_num = int(input("Minimum number: "))
                max_num = int(input("Maximum number: "))
                attempts_input = input("Max attempts (press Enter for unlimited): ")
                max_attempts = int(attempts_input) if attempts_input else None
                
                if min_num >= max_num:
                    print("Minimum must be less than maximum!")
                    continue
                
                stats['games_played'] += 1
                won = play_game(min_num, max_num, max_attempts)
                if won:
                    stats['games_won'] += 1
            
            except ValueError:
                print("Invalid input!")
        
        elif choice == '5':
            display_stats(stats)
        
        elif choice == '6':
            display_stats(stats)
            print("\nThanks for playing!")
            break
        
        else:
            print("Invalid choice. Please select 1-6.")

if __name__ == "__main__":
    main()

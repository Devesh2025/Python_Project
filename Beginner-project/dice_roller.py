#!/usr/bin/env python3
"""
Dice Roller
Roll dice with customizable number of sides and quantity
"""

import random

def roll_dice(num_dice=1, num_sides=6):
    """Roll specified number of dice with specified sides"""
    rolls = [random.randint(1, num_sides) for _ in range(num_dice)]
    return rolls

def display_dice_art(value):
    """Display ASCII art for dice (only for 6-sided dice)"""
    dice_art = {
        1: [
            " ┌─────────┐ ",
            " │         │ ",
            " │    ●    │ ",
            " │         │ ",
            " └─────────┘ "
        ],
        2: [
            " ┌─────────┐ ",
            " │ ●       │ ",
            " │         │ ",
            " │       ● │ ",
            " └─────────┘ "
        ],
        3: [
            " ┌─────────┐ ",
            " │ ●       │ ",
            " │    ●    │ ",
            " │       ● │ ",
            " └─────────┘ "
        ],
        4: [
            " ┌─────────┐ ",
            " │ ●     ● │ ",
            " │         │ ",
            " │ ●     ● │ ",
            " └─────────┘ "
        ],
        5: [
            " ┌─────────┐ ",
            " │ ●     ● │ ",
            " │    ●    │ ",
            " │ ●     ● │ ",
            " └─────────┘ "
        ],
        6: [
            " ┌─────────┐ ",
            " │ ●     ● │ ",
            " │ ●     ● │ ",
            " │ ●     ● │ ",
            " └─────────┘ "
        ]
    }
    return dice_art.get(value, [f" [{value}] "])

def display_dice(rolls, sides):
    """Display the rolled dice"""
    if sides == 6 and len(rolls) <= 5:
        # Display ASCII art for 6-sided dice
        dice_lines = [display_dice_art(roll) for roll in rolls]
        for i in range(5):
            print("  ".join(dice[i] for dice in dice_lines))
    else:
        # Simple display for other dice or many dice
        print("\nRolled:", " ".join(f"[{roll}]" for roll in rolls))

def main():
    print("=" * 50)
    print("              DICE ROLLER")
    print("=" * 50)
    
    while True:
        print("\nOptions:")
        print("1. Roll dice")
        print("2. Custom roll")
        print("3. Quick rolls")
        print("4. Exit")
        
        choice = input("\nEnter your choice (1-4): ")
        
        if choice == '1':
            # Standard roll (1d6)
            rolls = roll_dice(1, 6)
            print("\nRolling 1d6...")
            display_dice(rolls, 6)
            print(f"\nResult: {rolls[0]}")
        
        elif choice == '2':
            try:
                num_dice = int(input("Number of dice: "))
                num_sides = int(input("Number of sides: "))
                
                if num_dice < 1 or num_sides < 2:
                    print("Error: Number of dice must be ≥1 and sides must be ≥2")
                    continue
                
                if num_dice > 100:
                    print("Error: Maximum 100 dice allowed")
                    continue
                
                rolls = roll_dice(num_dice, num_sides)
                print(f"\nRolling {num_dice}d{num_sides}...")
                display_dice(rolls, num_sides)
                print(f"\nTotal: {sum(rolls)}")
                if num_dice > 1:
                    print(f"Average: {sum(rolls)/len(rolls):.2f}")
                    print(f"Highest: {max(rolls)}")
                    print(f"Lowest: {min(rolls)}")
            
            except ValueError:
                print("Error: Please enter valid numbers")
        
        elif choice == '3':
            print("\nQuick Rolls:")
            print("1. 1d6 (standard die)")
            print("2. 2d6 (board games)")
            print("3. 1d20 (D&D)")
            print("4. 3d6 (character stats)")
            
            quick = input("\nSelect quick roll (1-4): ")
            
            quick_rolls = {
                '1': (1, 6),
                '2': (2, 6),
                '3': (1, 20),
                '4': (3, 6)
            }
            
            if quick in quick_rolls:
                num, sides = quick_rolls[quick]
                rolls = roll_dice(num, sides)
                print(f"\nRolling {num}d{sides}...")
                display_dice(rolls, sides)
                print(f"\nTotal: {sum(rolls)}")
            else:
                print("Invalid selection")
        
        elif choice == '4':
            print("\nThanks for rolling!")
            break
        
        else:
            print("Invalid choice. Please select 1-4.")

if __name__ == "__main__":
    main()

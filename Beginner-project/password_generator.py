#!/usr/bin/env python3
"""
Password Generator
Generate secure random passwords with customizable options
"""

import random
import string
import secrets

def generate_password(length=12, use_uppercase=True, use_lowercase=True, 
                     use_digits=True, use_symbols=True, exclude_ambiguous=False):
    """Generate a random password with specified criteria"""
    
    # Character sets
    lowercase = string.ascii_lowercase
    uppercase = string.ascii_uppercase
    digits = string.digits
    symbols = "!@#$%^&*()_+-=[]{}|;:,.<>?"
    
    # Ambiguous characters to exclude
    ambiguous = "il1Lo0O"
    
    # Build character pool
    char_pool = ""
    required_chars = []
    
    if use_lowercase:
        char_pool += lowercase
        required_chars.append(secrets.choice(lowercase))
    
    if use_uppercase:
        char_pool += uppercase
        required_chars.append(secrets.choice(uppercase))
    
    if use_digits:
        char_pool += digits
        required_chars.append(secrets.choice(digits))
    
    if use_symbols:
        char_pool += symbols
        required_chars.append(secrets.choice(symbols))
    
    if not char_pool:
        return "Error: No character types selected!"
    
    # Exclude ambiguous characters if requested
    if exclude_ambiguous:
        char_pool = ''.join(c for c in char_pool if c not in ambiguous)
    
    # Generate password
    if length < len(required_chars):
        length = len(required_chars)
    
    # Fill remaining length with random characters
    password_chars = required_chars + [secrets.choice(char_pool) 
                                       for _ in range(length - len(required_chars))]
    
    # Shuffle to avoid predictable patterns
    random.shuffle(password_chars)
    
    return ''.join(password_chars)

def calculate_entropy(password):
    """Calculate password entropy (bits)"""
    char_pool_size = 0
    
    if any(c.islower() for c in password):
        char_pool_size += 26
    if any(c.isupper() for c in password):
        char_pool_size += 26
    if any(c.isdigit() for c in password):
        char_pool_size += 10
    if any(c in "!@#$%^&*()_+-=[]{}|;:,.<>?" for c in password):
        char_pool_size += 23
    
    import math
    entropy = len(password) * math.log2(char_pool_size) if char_pool_size > 0 else 0
    return entropy

def check_password_strength(password):
    """Evaluate password strength"""
    score = 0
    feedback = []
    
    # Length check
    if len(password) >= 16:
        score += 3
    elif len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
    else:
        feedback.append("Password is too short (minimum 8 characters)")
    
    # Character variety
    if any(c.islower() for c in password):
        score += 1
    else:
        feedback.append("Add lowercase letters")
    
    if any(c.isupper() for c in password):
        score += 1
    else:
        feedback.append("Add uppercase letters")
    
    if any(c.isdigit() for c in password):
        score += 1
    else:
        feedback.append("Add numbers")
    
    if any(c in "!@#$%^&*()_+-=[]{}|;:,.<>?" for c in password):
        score += 2
    else:
        feedback.append("Add special characters")
    
    # Determine strength
    if score >= 7:
        strength = "Very Strong 🔒🔒🔒"
        color = "green"
    elif score >= 5:
        strength = "Strong 🔒🔒"
        color = "blue"
    elif score >= 3:
        strength = "Moderate 🔒"
        color = "yellow"
    else:
        strength = "Weak ⚠️"
        color = "red"
    
    entropy = calculate_entropy(password)
    
    return strength, entropy, feedback, score

def generate_passphrase(num_words=4, separator="-", capitalize=False):
    """Generate a memorable passphrase"""
    # Word list (subset for demonstration)
    words = [
        "apple", "banana", "cherry", "dragon", "eagle", "forest", "guitar",
        "harbor", "island", "jungle", "knight", "lemon", "mountain", "ninja",
        "ocean", "planet", "queen", "river", "sunset", "tiger", "umbrella",
        "valley", "wizard", "yellow", "zebra", "anchor", "bridge", "castle",
        "diamond", "engine", "flame", "garden", "hammer", "ink", "jade"
    ]
    
    selected_words = [secrets.choice(words) for _ in range(num_words)]
    
    if capitalize:
        selected_words = [word.capitalize() for word in selected_words]
    
    passphrase = separator.join(selected_words)
    
    # Add a number for extra security
    passphrase += separator + str(secrets.randbelow(100))
    
    return passphrase

def display_password_info(password):
    """Display detailed information about generated password"""
    print("\n" + "=" * 60)
    print("                 GENERATED PASSWORD")
    print("=" * 60)
    print(f"\n  {password}\n")
    print("=" * 60)
    
    strength, entropy, feedback, score = check_password_strength(password)
    
    print(f"\nStrength: {strength}")
    print(f"Entropy:  {entropy:.1f} bits")
    print(f"Length:   {len(password)} characters")
    
    # Character composition
    lowercase = sum(1 for c in password if c.islower())
    uppercase = sum(1 for c in password if c.isupper())
    digits = sum(1 for c in password if c.isdigit())
    symbols = sum(1 for c in password if c in "!@#$%^&*()_+-=[]{}|;:,.<>?")
    
    print(f"\nComposition:")
    print(f"  Lowercase: {lowercase}")
    print(f"  Uppercase: {uppercase}")
    print(f"  Digits:    {digits}")
    print(f"  Symbols:   {symbols}")
    
    if feedback:
        print(f"\nSuggestions:")
        for item in feedback:
            print(f"  • {item}")
    
    print("=" * 60)

def main():
    print("=" * 60)
    print("              PASSWORD GENERATOR")
    print("=" * 60)
    print("\nGenerate strong, secure passwords for your accounts")
    
    while True:
        print("\n" + "=" * 60)
        print("Options:")
        print("1. Generate password (quick)")
        print("2. Generate password (custom)")
        print("3. Generate passphrase")
        print("4. Generate multiple passwords")
        print("5. Check password strength")
        print("6. Password tips")
        print("7. Exit")
        print("=" * 60)
        
        choice = input("\nEnter your choice (1-7): ")
        
        if choice == '1':
            # Quick generation with defaults
            password = generate_password(length=16)
            display_password_info(password)
        
        elif choice == '2':
            # Custom generation
            try:
                print("\nCustomize your password:")
                length = int(input("Length (8-128): "))
                
                if length < 8 or length > 128:
                    print("Length must be between 8 and 128!")
                    continue
                
                print("\nInclude:")
                use_uppercase = input("Uppercase letters (A-Z)? (y/n): ").lower() == 'y'
                use_lowercase = input("Lowercase letters (a-z)? (y/n): ").lower() == 'y'
                use_digits = input("Numbers (0-9)? (y/n): ").lower() == 'y'
                use_symbols = input("Symbols (!@#$%...)? (y/n): ").lower() == 'y'
                exclude_ambiguous = input("Exclude ambiguous characters (il1Lo0O)? (y/n): ").lower() == 'y'
                
                password = generate_password(
                    length=length,
                    use_uppercase=use_uppercase,
                    use_lowercase=use_lowercase,
                    use_digits=use_digits,
                    use_symbols=use_symbols,
                    exclude_ambiguous=exclude_ambiguous
                )
                
                if "Error" in password:
                    print(f"\n{password}")
                else:
                    display_password_info(password)
            
            except ValueError:
                print("\nError: Please enter valid numbers!")
        
        elif choice == '3':
            # Generate passphrase
            try:
                num_words = int(input("\nNumber of words (3-8): "))
                if num_words < 3 or num_words > 8:
                    print("Please choose between 3 and 8 words!")
                    continue
                
                separator = input("Separator (-, _, .): ") or "-"
                capitalize = input("Capitalize words? (y/n): ").lower() == 'y'
                
                passphrase = generate_passphrase(num_words, separator, capitalize)
                display_password_info(passphrase)
                print("\nPassphrases are easier to remember but still secure!")
            
            except ValueError:
                print("\nError: Please enter a valid number!")
        
        elif choice == '4':
            # Generate multiple passwords
            try:
                count = int(input("\nHow many passwords to generate? (1-20): "))
                if count < 1 or count > 20:
                    print("Please choose between 1 and 20!")
                    continue
                
                length = int(input("Password length (8-32): "))
                if length < 8 or length > 32:
                    print("Length must be between 8 and 32!")
                    continue
                
                print("\n" + "=" * 60)
                print(f"           GENERATED PASSWORDS (Length: {length})")
                print("=" * 60)
                
                for i in range(count):
                    password = generate_password(length=length)
                    print(f"{i+1:2}. {password}")
                
                print("=" * 60)
            
            except ValueError:
                print("\nError: Please enter valid numbers!")
        
        elif choice == '5':
            # Check password strength
            password = input("\nEnter password to check: ")
            if password:
                display_password_info(password)
        
        elif choice == '6':
            # Password tips
            print("\n" + "=" * 60)
            print("                PASSWORD SECURITY TIPS")
            print("=" * 60)
            print("""
1. Use at least 12 characters (16+ recommended)
2. Include uppercase, lowercase, numbers, and symbols
3. Avoid dictionary words, names, and common patterns
4. Don't reuse passwords across different accounts
5. Use a password manager to store passwords securely
6. Enable two-factor authentication (2FA) when available
7. Change passwords if you suspect a breach
8. Never share passwords via email or text
9. Avoid writing passwords down on paper
10. Use passphrases for easier memorization

Examples of WEAK passwords:
  • password123
  • qwerty
  • 123456
  • admin
  • yourname2024

Examples of STRONG passwords:
  • mK9$pL2@vN4#xR8
  • Tr0pic@l-P@r@dise!42
  • correct-horse-battery-staple-77
            """)
            print("=" * 60)
        
        elif choice == '7':
            print("\nStay secure! 🔒")
            break
        
        else:
            print("Invalid choice. Please select 1-7.")

if __name__ == "__main__":
    main()

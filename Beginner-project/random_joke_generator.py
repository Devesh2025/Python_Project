#!/usr/bin/env python3
"""
Random Joke Generator
Generate random jokes from various categories
"""

import random

# Joke database organized by category
JOKES = {
    "programming": [
        {
            "setup": "Why do programmers prefer dark mode?",
            "punchline": "Because light attracts bugs!"
        },
        {
            "setup": "How many programmers does it take to change a light bulb?",
            "punchline": "None. It's a hardware problem!"
        },
        {
            "setup": "Why do Java developers wear glasses?",
            "punchline": "Because they can't C#!"
        },
        {
            "setup": "What's a programmer's favorite hangout place?",
            "punchline": "Foo Bar!"
        },
        {
            "setup": "Why did the programmer quit his job?",
            "punchline": "Because he didn't get arrays!"
        },
        {
            "setup": "What do you call a programmer from Finland?",
            "punchline": "Nerdic!"
        },
        {
            "setup": "Why do programmers always mix up Halloween and Christmas?",
            "punchline": "Because Oct 31 equals Dec 25!"
        },
        {
            "setup": "What's a programmer's favorite song?",
            "punchline": "While My Guitar Gently Loops!"
        }
    ],
    
    "dad_jokes": [
        {
            "setup": "What do you call a fake noodle?",
            "punchline": "An impasta!"
        },
        {
            "setup": "Why don't eggs tell jokes?",
            "punchline": "They'd crack each other up!"
        },
        {
            "setup": "What do you call a bear with no teeth?",
            "punchline": "A gummy bear!"
        },
        {
            "setup": "Why don't scientists trust atoms?",
            "punchline": "Because they make up everything!"
        },
        {
            "setup": "What did the ocean say to the beach?",
            "punchline": "Nothing, it just waved!"
        },
        {
            "setup": "Why did the scarecrow win an award?",
            "punchline": "He was outstanding in his field!"
        },
        {
            "setup": "What do you call cheese that isn't yours?",
            "punchline": "Nacho cheese!"
        },
        {
            "setup": "Why couldn't the bicycle stand up by itself?",
            "punchline": "It was two tired!"
        },
        {
            "setup": "What do you call a dog magician?",
            "punchline": "A labracadabrador!"
        },
        {
            "setup": "Why did the coffee file a police report?",
            "punchline": "It got mugged!"
        }
    ],
    
    "knock_knock": [
        {
            "setup": "Knock knock. Who's there? Interrupting cow.",
            "punchline": "Interrupting cow w... MOOOOO!"
        },
        {
            "setup": "Knock knock. Who's there? Lettuce.",
            "punchline": "Lettuce who? Lettuce in, it's cold out here!"
        },
        {
            "setup": "Knock knock. Who's there? Boo.",
            "punchline": "Boo who? Don't cry, it's just a joke!"
        },
        {
            "setup": "Knock knock. Who's there? Dishes.",
            "punchline": "Dishes who? Dishes a nice place you got here!"
        },
        {
            "setup": "Knock knock. Who's there? Tank.",
            "punchline": "Tank who? You're welcome!"
        }
    ],
    
    "science": [
        {
            "setup": "What did one DNA strand say to the other?",
            "punchline": "Do these genes make me look fat?"
        },
        {
            "setup": "Why can't you trust an atom?",
            "punchline": "They make up everything!"
        },
        {
            "setup": "What do you call an educated tube?",
            "punchline": "A graduated cylinder!"
        },
        {
            "setup": "Why did the physicist break up with the biologist?",
            "punchline": "There was no chemistry!"
        },
        {
            "setup": "What do you do with a sick chemist?",
            "punchline": "If you can't helium, and you can't curium, you might as well barium!"
        },
        {
            "setup": "Why are chemists excellent at solving problems?",
            "punchline": "They have all the solutions!"
        }
    ],
    
    "animals": [
        {
            "setup": "What do you call a sleeping bull?",
            "punchline": "A bulldozer!"
        },
        {
            "setup": "Why do fish live in salt water?",
            "punchline": "Because pepper makes them sneeze!"
        },
        {
            "setup": "What do you call an alligator in a vest?",
            "punchline": "An investigator!"
        },
        {
            "setup": "Why don't elephants use computers?",
            "punchline": "They're afraid of the mouse!"
        },
        {
            "setup": "What do you call a pile of cats?",
            "punchline": "A meowtain!"
        },
        {
            "setup": "Why don't oysters donate to charity?",
            "punchline": "Because they're shellfish!"
        },
        {
            "setup": "What do you call a bear in the rain?",
            "punchline": "A drizzly bear!"
        }
    ],
    
    "food": [
        {
            "setup": "What did the grape say when it got stepped on?",
            "punchline": "Nothing, it just let out a little wine!"
        },
        {
            "setup": "Why did the tomato turn red?",
            "punchline": "Because it saw the salad dressing!"
        },
        {
            "setup": "What's orange and sounds like a parrot?",
            "punchline": "A carrot!"
        },
        {
            "setup": "Why did the cookie go to the doctor?",
            "punchline": "Because it felt crumbly!"
        },
        {
            "setup": "What do you call a sad strawberry?",
            "punchline": "A blueberry!"
        }
    ]
}

# One-liner jokes
ONE_LINERS = [
    "I told my wife she was drawing her eyebrows too high. She looked surprised.",
    "Parallel lines have so much in common. It's a shame they'll never meet.",
    "I'm reading a book about anti-gravity. It's impossible to put down!",
    "I used to be addicted to soap, but I'm clean now.",
    "A jumper cable walks into a bar. The bartender says, 'I'll serve you, but don't start anything.'",
    "I wondered why the baseball was getting bigger. Then it hit me.",
    "I'm on a seafood diet. I see food and I eat it.",
    "Why don't skeletons fight each other? They don't have the guts.",
    "I would tell you a chemistry joke but I know I wouldn't get a reaction.",
    "Time flies like an arrow. Fruit flies like a banana."
]

def get_random_joke(category=None):
    """Get a random joke from specified category or any category"""
    if category and category in JOKES:
        joke = random.choice(JOKES[category])
    elif category == "one_liner":
        return {"type": "one_liner", "joke": random.choice(ONE_LINERS)}
    else:
        # Random category
        category = random.choice(list(JOKES.keys()))
        joke = random.choice(JOKES[category])
    
    return {"type": "setup_punchline", "category": category, **joke}

def display_joke(joke_data):
    """Display a joke with formatting"""
    print("\n" + "=" * 60)
    
    if joke_data["type"] == "one_liner":
        print("                    ONE-LINER")
        print("=" * 60)
        print(f"\n{joke_data['joke']}\n")
    else:
        print(f"              {joke_data['category'].upper()} JOKE")
        print("=" * 60)
        print(f"\n{joke_data['setup']}")
        input("\n[Press Enter for punchline]")
        print(f"\n{joke_data['punchline']}\n")
    
    print("=" * 60)

def display_categories():
    """Display available joke categories"""
    print("\n" + "=" * 60)
    print("              JOKE CATEGORIES")
    print("=" * 60)
    
    all_categories = list(JOKES.keys()) + ["one_liner"]
    
    for i, category in enumerate(all_categories, 1):
        if category == "one_liner":
            count = len(ONE_LINERS)
        else:
            count = len(JOKES[category])
        print(f"{i}. {category.replace('_', ' ').title():<20} ({count} jokes)")
    
    print("=" * 60)

def get_joke_of_the_day():
    """Get a consistent 'joke of the day' based on current date"""
    from datetime import datetime
    
    # Use date as seed for consistent daily joke
    today = datetime.now().date()
    seed = int(today.strftime("%Y%m%d"))
    random.seed(seed)
    
    joke = get_random_joke()
    
    # Reset random seed
    random.seed()
    
    return joke

def joke_search(keyword):
    """Search for jokes containing a keyword"""
    keyword = keyword.lower()
    results = []
    
    for category, jokes in JOKES.items():
        for joke in jokes:
            if keyword in joke['setup'].lower() or keyword in joke['punchline'].lower():
                results.append({**joke, "category": category, "type": "setup_punchline"})
    
    for joke in ONE_LINERS:
        if keyword in joke.lower():
            results.append({"joke": joke, "type": "one_liner"})
    
    return results

def main():
    print("=" * 60)
    print("           RANDOM JOKE GENERATOR")
    print("=" * 60)
    print("\nGet ready to laugh! 😄")
    
    joke_count = 0
    
    while True:
        print("\n" + "=" * 60)
        print("Options:")
        print("1. Random joke")
        print("2. Choose category")
        print("3. Joke of the day")
        print("4. Tell me 5 jokes")
        print("5. Search jokes")
        print("6. View statistics")
        print("7. Exit")
        print("=" * 60)
        
        choice = input("\nEnter your choice (1-7): ")
        
        if choice == '1':
            # Random joke
            joke = get_random_joke()
            display_joke(joke)
            joke_count += 1
        
        elif choice == '2':
            # Choose category
            display_categories()
            
            categories = list(JOKES.keys()) + ["one_liner"]
            try:
                cat_choice = int(input(f"\nSelect category (1-{len(categories)}): "))
                
                if 1 <= cat_choice <= len(categories):
                    category = categories[cat_choice - 1]
                    joke = get_random_joke(category)
                    display_joke(joke)
                    joke_count += 1
                else:
                    print("Invalid category selection!")
            except ValueError:
                print("Please enter a valid number!")
        
        elif choice == '3':
            # Joke of the day
            from datetime import datetime
            today = datetime.now().strftime("%A, %B %d, %Y")
            
            print("\n" + "=" * 60)
            print(f"            JOKE OF THE DAY")
            print(f"               {today}")
            print("=" * 60)
            
            joke = get_joke_of_the_day()
            print()  # Extra line
            display_joke(joke)
            joke_count += 1
        
        elif choice == '4':
            # Tell 5 jokes
            print("\n🎭 Here come 5 random jokes!\n")
            
            for i in range(5):
                print(f"\n--- Joke {i+1}/5 ---")
                joke = get_random_joke()
                display_joke(joke)
                
                if i < 4:
                    input("\n[Press Enter for next joke]")
            
            joke_count += 5
        
        elif choice == '5':
            # Search jokes
            keyword = input("\nEnter keyword to search: ").strip()
            
            if keyword:
                results = joke_search(keyword)
                
                if results:
                    print(f"\n Found {len(results)} joke(s) containing '{keyword}':")
                    
                    for i, joke in enumerate(results, 1):
                        print(f"\n--- Result {i} ---")
                        display_joke(joke)
                        
                        if i < len(results):
                            more = input("\n[Press Enter for next result, 'q' to stop] ")
                            if more.lower() == 'q':
                                break
                else:
                    print(f"\n No jokes found containing '{keyword}'")
        
        elif choice == '6':
            # Statistics
            total_jokes = sum(len(jokes) for jokes in JOKES.values()) + len(ONE_LINERS)
            
            print("\n" + "=" * 60)
            print("                  STATISTICS")
            print("=" * 60)
            print(f"Total jokes in database: {total_jokes}")
            print(f"Jokes you've seen today: {joke_count}")
            print(f"\nJokes by category:")
            
            for category, jokes in JOKES.items():
                print(f"  {category.replace('_', ' ').title():<20} {len(jokes)} jokes")
            print(f"  One-liners:{' '*11} {len(ONE_LINERS)} jokes")
            
            print("=" * 60)
        
        elif choice == '7':
            print("\n" + "=" * 60)
            print(f"You enjoyed {joke_count} joke(s) today!")
            print("Keep smiling! 😊")
            print("=" * 60)
            break
        
        else:
            print("Invalid choice. Please select 1-7.")

if __name__ == "__main__":
    main()

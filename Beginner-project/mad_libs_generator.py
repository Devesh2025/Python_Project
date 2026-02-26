#!/usr/bin/env python3
"""
Mad Libs Generator
Create funny stories by filling in the blanks
"""

import random

# Mad Libs templates
MAD_LIBS_TEMPLATES = {
    "adventure": {
        "title": "The Great Adventure",
        "story": """
Once upon a time, there was a {adjective1} {noun1} named {name}. 
One day, {name} decided to go on an adventure to the {adjective2} {place}. 
{name} packed a {noun2}, a {noun3}, and a {adjective3} {noun4}.

On the way, {name} met a {adjective4} {animal} who said, "{exclamation}! 
I need your help! The evil {noun5} has stolen my {noun6}!"

{name} {verb1} quickly to help. After {verb2}ing for {number} hours, 
they finally found the {noun5} {verb3}ing in a {adjective5} cave.

"{exclamation}!" shouted {name}, pulling out the {noun4}. After a {adjective6} 
battle, {name} defeated the {noun5} and returned the {noun6} to the {animal}.

The {animal} was so {emotion} that they gave {name} a magical {noun7} 
as a reward. And they all lived {adverb} ever after!
        """
    },
    
    "school": {
        "title": "A Crazy Day at School",
        "story": """
Today was a {adjective1} day at {place} School. My teacher, Mr./Mrs. {name}, 
walked into the classroom wearing a {adjective2} {noun1} on their head!

"Good morning, {adjective3} students!" they said {adverb1}. "Today we're going 
to learn about {noun2}s. Please take out your {noun3}s and turn to page {number}."

Suddenly, a {adjective4} {animal} ran into the room! It started to {verb1} 
on top of my desk. Everyone started to {verb2} {adverb2}.

The principal, whose name is {name2}, came running in. "{exclamation}! What's 
going on here?" they {verb3}ed. They tried to catch the {animal} with a {noun4}, 
but it was too {adjective5}!

Finally, the janitor came in with a {noun5} and a {noun6}. After {number2} 
minutes of {adjective6} chaos, they caught the {animal}.

It was the most {adjective7} day of school ever! I can't wait to tell my 
{noun7} about it when I get home!
        """
    },
    
    "vacation": {
        "title": "The Vacation of a Lifetime",
        "story": """
Last summer, my family and I went on a {adjective1} vacation to {place}. 
We drove there in our {adjective2} {noun1}, which took {number} hours.

When we arrived, the first thing we saw was a {adjective3} {noun2} 
{verb1}ing in the {place2}. "{exclamation}! This is {adjective4}!" 
I said to my {noun3}.

Every day, we would wake up and {verb2} before breakfast. Then we'd go to 
the beach and {verb3} in the {adjective5} water. We built a {adjective6} 
{noun4} out of sand that looked like a {animal}.

One day, we decided to {verb4} to a {adjective7} mountain. At the top, 
we could see {number2} {noun5}s! The view was so {adjective8} that we 
took {number3} pictures.

On our last day, we ate {adjective9} {noun6} and {noun7} at a {adjective10} 
restaurant. The waiter was so {emotion} when we tipped them with a {noun8}.

I'll never forget this {adjective11} vacation. It was {adverb} the best 
trip ever!
        """
    },
    
    "superhero": {
        "title": "The Amazing Superhero",
        "story": """
In the city of {place}, there lived a {adjective1} superhero named {name}. 
By day, {name} was just a normal {noun1}, but by night, they became the 
{adjective2} {animal}-{noun2}!

One {adjective3} evening, {name} heard a {adjective4} {noun3} coming from 
downtown. "{exclamation}!" they shouted, {verb1}ing into their {adjective5} 
costume.

The villain, Dr. {name2}, was threatening to {verb2} the entire city with 
their {adjective6} {noun4}! "No one can stop me!" laughed Dr. {name2} {adverb1}.

But {name} arrived just in time! Using their power to {verb3} {noun5}s, 
they fought {adverb2} against Dr. {name2}. The battle lasted for {number} 
minutes!

Finally, {name} used their ultimate move: the {adjective7} {noun6} Attack! 
Dr. {name2} was defeated and taken away by {number2} {adjective8} police officers.

The mayor gave {name} a {adjective9} {noun7} and declared them the most 
{adjective10} hero in all of {place}. And from that day on, everyone felt 
{emotion} knowing that {name} was watching over them!
        """
    }
}

# Word type prompts
WORD_PROMPTS = {
    'adjective': 'Enter an adjective (e.g., silly, big, colorful)',
    'noun': 'Enter a noun (e.g., cat, table, banana)',
    'verb': 'Enter a verb (e.g., run, jump, dance)',
    'adverb': 'Enter an adverb (e.g., quickly, happily, loudly)',
    'animal': 'Enter an animal (e.g., elephant, dragon, penguin)',
    'place': 'Enter a place (e.g., park, castle, Mars)',
    'name': 'Enter a name (e.g., Bob, Sally, Zorg)',
    'exclamation': 'Enter an exclamation (e.g., Wow, Yikes, Woohoo)',
    'number': 'Enter a number (e.g., 42, 100, 7)',
    'emotion': 'Enter an emotion (e.g., happy, sad, excited)'
}

def extract_placeholders(story):
    """Extract unique placeholders from story template"""
    import re
    placeholders = re.findall(r'\{([^}]+)\}', story)
    
    # Group by base type (e.g., adjective1, adjective2 -> adjective)
    word_types = []
    seen = set()
    
    for placeholder in placeholders:
        if placeholder not in seen:
            seen.add(placeholder)
            word_types.append(placeholder)
    
    return word_types

def get_word_type(placeholder):
    """Get the base word type from a placeholder"""
    import re
    # Remove numbers from the end
    match = re.match(r'([a-zA-Z]+)', placeholder)
    if match:
        return match.group(1)
    return placeholder

def collect_words(word_types):
    """Collect words from user for each placeholder"""
    words = {}
    print("\n" + "=" * 50)
    print("Fill in the blanks to create your Mad Lib!")
    print("=" * 50)
    
    for i, word_type in enumerate(word_types, 1):
        base_type = get_word_type(word_type)
        prompt = WORD_PROMPTS.get(base_type, f'Enter a {base_type}')
        
        word = input(f"\n[{i}/{len(word_types)}] {prompt}: ").strip()
        while not word:
            word = input("Please enter a word: ").strip()
        
        words[word_type] = word
    
    return words

def display_story(title, story, words):
    """Display the completed Mad Lib story"""
    print("\n" + "=" * 60)
    print(f"           {title.upper()}")
    print("=" * 60)
    
    completed_story = story.format(**words)
    print(completed_story)
    
    print("=" * 60)

def main():
    print("=" * 60)
    print("              MAD LIBS GENERATOR")
    print("=" * 60)
    print("\nCreate hilarious stories by filling in the blanks!")
    
    while True:
        print("\n" + "=" * 60)
        print("Select a Mad Lib:")
        print("=" * 60)
        
        templates = list(MAD_LIBS_TEMPLATES.keys())
        for i, template_name in enumerate(templates, 1):
            title = MAD_LIBS_TEMPLATES[template_name]['title']
            print(f"{i}. {title}")
        
        print(f"{len(templates) + 1}. Random")
        print(f"{len(templates) + 2}. Exit")
        
        try:
            choice = int(input(f"\nEnter your choice (1-{len(templates) + 2}): "))
            
            if choice == len(templates) + 2:
                print("\nThanks for playing Mad Libs!")
                break
            
            if choice == len(templates) + 1:
                # Random template
                template_name = random.choice(templates)
            elif 1 <= choice <= len(templates):
                template_name = templates[choice - 1]
            else:
                print("Invalid choice!")
                continue
            
            # Get template
            template = MAD_LIBS_TEMPLATES[template_name]
            title = template['title']
            story = template['story']
            
            # Extract placeholders and collect words
            word_types = extract_placeholders(story)
            words = collect_words(word_types)
            
            # Display completed story
            display_story(title, story, words)
            
            # Ask if user wants to save
            save = input("\nWould you like to save this story? (y/n): ")
            if save.lower() == 'y':
                filename = input("Enter filename (without .txt): ") + ".txt"
                with open(filename, 'w') as f:
                    f.write(f"{title}\n")
                    f.write("=" * 60 + "\n\n")
                    f.write(story.format(**words))
                print(f"Story saved to {filename}")
            
        except ValueError:
            print("Please enter a valid number!")
        except KeyboardInterrupt:
            print("\n\nExiting Mad Libs...")
            break

if __name__ == "__main__":
    main()

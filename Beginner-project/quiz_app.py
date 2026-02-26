#!/usr/bin/env python3
"""
Quiz App
Multiple choice quiz with different categories
"""

import random
import json
import os

# Quiz questions database
QUIZ_DATA = {
    "general_knowledge": [
        {
            "question": "What is the capital of France?",
            "options": ["London", "Paris", "Berlin", "Madrid"],
            "answer": 1
        },
        {
            "question": "Which planet is known as the Red Planet?",
            "options": ["Venus", "Jupiter", "Mars", "Saturn"],
            "answer": 2
        },
        {
            "question": "Who painted the Mona Lisa?",
            "options": ["Vincent van Gogh", "Leonardo da Vinci", "Pablo Picasso", "Michelangelo"],
            "answer": 1
        },
        {
            "question": "What is the largest ocean on Earth?",
            "options": ["Atlantic Ocean", "Indian Ocean", "Arctic Ocean", "Pacific Ocean"],
            "answer": 3
        },
        {
            "question": "In which year did World War II end?",
            "options": ["1943", "1944", "1945", "1946"],
            "answer": 2
        }
    ],
    "science": [
        {
            "question": "What is the chemical symbol for gold?",
            "options": ["Go", "Gd", "Au", "Ag"],
            "answer": 2
        },
        {
            "question": "What is the speed of light?",
            "options": ["300,000 km/s", "150,000 km/s", "450,000 km/s", "200,000 km/s"],
            "answer": 0
        },
        {
            "question": "What is the powerhouse of the cell?",
            "options": ["Nucleus", "Ribosome", "Mitochondria", "Chloroplast"],
            "answer": 2
        },
        {
            "question": "What is H2O commonly known as?",
            "options": ["Oxygen", "Hydrogen", "Water", "Carbon Dioxide"],
            "answer": 2
        },
        {
            "question": "How many bones are in the adult human body?",
            "options": ["186", "206", "226", "246"],
            "answer": 1
        }
    ],
    "programming": [
        {
            "question": "Which language is known as the 'language of the web'?",
            "options": ["Python", "Java", "JavaScript", "C++"],
            "answer": 2
        },
        {
            "question": "What does HTML stand for?",
            "options": ["Hyper Text Markup Language", "High Tech Modern Language", 
                       "Home Tool Markup Language", "Hyperlinks and Text Markup Language"],
            "answer": 0
        },
        {
            "question": "Which symbol is used for single-line comments in Python?",
            "options": ["//", "#", "/*", "<!--"],
            "answer": 1
        },
        {
            "question": "What is the time complexity of binary search?",
            "options": ["O(n)", "O(log n)", "O(n²)", "O(1)"],
            "answer": 1
        },
        {
            "question": "Which company developed Java?",
            "options": ["Microsoft", "Apple", "Sun Microsystems", "Google"],
            "answer": 2
        }
    ],
    "geography": [
        {
            "question": "What is the smallest country in the world?",
            "options": ["Monaco", "Vatican City", "San Marino", "Liechtenstein"],
            "answer": 1
        },
        {
            "question": "Which river is the longest in the world?",
            "options": ["Amazon", "Nile", "Yangtze", "Mississippi"],
            "answer": 1
        },
        {
            "question": "Mount Everest is located in which mountain range?",
            "options": ["Andes", "Alps", "Himalayas", "Rockies"],
            "answer": 2
        },
        {
            "question": "What is the capital of Australia?",
            "options": ["Sydney", "Melbourne", "Canberra", "Brisbane"],
            "answer": 2
        },
        {
            "question": "Which country has the most islands?",
            "options": ["Indonesia", "Philippines", "Sweden", "Japan"],
            "answer": 2
        }
    ]
}

class QuizApp:
    def __init__(self):
        self.score = 0
        self.questions_asked = 0
        self.current_category = None
    
    def display_categories(self):
        """Display available quiz categories"""
        print("\n" + "=" * 50)
        print("              QUIZ CATEGORIES")
        print("=" * 50)
        for i, category in enumerate(QUIZ_DATA.keys(), 1):
            print(f"{i}. {category.replace('_', ' ').title()}")
        print("=" * 50)
    
    def ask_question(self, question_data):
        """Ask a single question and check answer"""
        self.questions_asked += 1
        
        print(f"\n{'='*50}")
        print(f"Question {self.questions_asked}")
        print(f"{'='*50}")
        print(f"\n{question_data['question']}\n")
        
        # Display options
        for i, option in enumerate(question_data['options']):
            print(f"{i + 1}. {option}")
        
        # Get answer
        while True:
            try:
                answer = int(input("\nYour answer (1-4): ")) - 1
                if 0 <= answer <= 3:
                    break
                print("Please enter a number between 1 and 4!")
            except ValueError:
                print("Please enter a valid number!")
        
        # Check answer
        if answer == question_data['answer']:
            print("\n✓ Correct! 🎉")
            self.score += 1
            return True
        else:
            correct_answer = question_data['options'][question_data['answer']]
            print(f"\n✗ Wrong! The correct answer was: {correct_answer}")
            return False
    
    def run_quiz(self, category, num_questions=5):
        """Run a quiz for a specific category"""
        self.score = 0
        self.questions_asked = 0
        self.current_category = category
        
        questions = QUIZ_DATA[category].copy()
        random.shuffle(questions)
        questions = questions[:num_questions]
        
        print(f"\n🎓 Starting {category.replace('_', ' ').title()} Quiz")
        print(f"You will be asked {len(questions)} questions.\n")
        input("Press Enter to begin...")
        
        for question in questions:
            self.ask_question(question)
        
        # Display results
        self.display_results()
    
    def display_results(self):
        """Display quiz results"""
        percentage = (self.score / self.questions_asked) * 100
        
        print("\n" + "=" * 50)
        print("              QUIZ RESULTS")
        print("=" * 50)
        print(f"Score: {self.score}/{self.questions_asked}")
        print(f"Percentage: {percentage:.1f}%")
        
        # Grade
        if percentage >= 90:
            print("Grade: A+ 🌟 Outstanding!")
        elif percentage >= 80:
            print("Grade: A 🎯 Excellent!")
        elif percentage >= 70:
            print("Grade: B 👍 Good job!")
        elif percentage >= 60:
            print("Grade: C 📚 Keep learning!")
        else:
            print("Grade: D 💪 Don't give up!")
        
        print("=" * 50)

def main():
    quiz = QuizApp()
    
    print("=" * 50)
    print("           WELCOME TO QUIZ APP")
    print("=" * 50)
    
    while True:
        print("\nOptions:")
        print("1. Take a quiz")
        print("2. Random quiz (all categories)")
        print("3. Exit")
        
        choice = input("\nEnter your choice (1-3): ")
        
        if choice == '1':
            quiz.display_categories()
            try:
                cat_choice = int(input("\nSelect category (1-4): ")) - 1
                categories = list(QUIZ_DATA.keys())
                
                if 0 <= cat_choice < len(categories):
                    category = categories[cat_choice]
                    
                    # Ask number of questions
                    max_questions = len(QUIZ_DATA[category])
                    num_q = input(f"\nNumber of questions (1-{max_questions}, default 5): ")
                    num_questions = int(num_q) if num_q else 5
                    num_questions = min(num_questions, max_questions)
                    
                    quiz.run_quiz(category, num_questions)
                else:
                    print("Invalid category selection!")
            except ValueError:
                print("Please enter a valid number!")
        
        elif choice == '2':
            # Random mix of questions from all categories
            all_questions = []
            for questions in QUIZ_DATA.values():
                all_questions.extend(questions)
            
            random.shuffle(all_questions)
            num_questions = min(10, len(all_questions))
            
            quiz.score = 0
            quiz.questions_asked = 0
            quiz.current_category = "Mixed"
            
            print(f"\n🎲 Starting Random Quiz - {num_questions} questions")
            input("\nPress Enter to begin...")
            
            for question in all_questions[:num_questions]:
                quiz.ask_question(question)
            
            quiz.display_results()
        
        elif choice == '3':
            print("\nThank you for playing! Keep learning! 📚")
            break
        
        else:
            print("Invalid choice. Please select 1-3.")

if __name__ == "__main__":
    main()

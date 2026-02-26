#!/usr/bin/env python3
"""
To-Do List (CLI)
A command-line interface for managing your tasks
"""

import json
import os
from datetime import datetime

class TodoList:
    def __init__(self, filename='todos.json'):
        self.filename = filename
        self.todos = self.load_todos()
    
    def load_todos(self):
        """Load todos from file"""
        if os.path.exists(self.filename):
            try:
                with open(self.filename, 'r') as f:
                    return json.load(f)
            except:
                return []
        return []
    
    def save_todos(self):
        """Save todos to file"""
        with open(self.filename, 'w') as f:
            json.dump(self.todos, f, indent=2)
    
    def add_task(self, task):
        """Add a new task"""
        todo = {
            'id': len(self.todos) + 1,
            'task': task,
            'completed': False,
            'created': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }
        self.todos.append(todo)
        self.save_todos()
        print(f"✓ Task added: {task}")
    
    def view_tasks(self):
        """Display all tasks"""
        if not self.todos:
            print("\nNo tasks found. Your to-do list is empty!")
            return
        
        print("\n" + "=" * 60)
        print("                    YOUR TO-DO LIST")
        print("=" * 60)
        
        for todo in self.todos:
            status = "✓" if todo['completed'] else "○"
            task_display = f"\033[9m{todo['task']}\033[0m" if todo['completed'] else todo['task']
            print(f"{status} [{todo['id']}] {task_display}")
        print("=" * 60)
    
    def complete_task(self, task_id):
        """Mark a task as completed"""
        for todo in self.todos:
            if todo['id'] == task_id:
                todo['completed'] = True
                self.save_todos()
                print(f"✓ Task {task_id} marked as completed!")
                return
        print(f"Task {task_id} not found.")
    
    def delete_task(self, task_id):
        """Delete a task"""
        for i, todo in enumerate(self.todos):
            if todo['id'] == task_id:
                deleted = self.todos.pop(i)
                # Reindex remaining tasks
                for j, todo in enumerate(self.todos):
                    todo['id'] = j + 1
                self.save_todos()
                print(f"✓ Task deleted: {deleted['task']}")
                return
        print(f"Task {task_id} not found.")
    
    def clear_completed(self):
        """Remove all completed tasks"""
        initial_count = len(self.todos)
        self.todos = [todo for todo in self.todos if not todo['completed']]
        # Reindex
        for i, todo in enumerate(self.todos):
            todo['id'] = i + 1
        self.save_todos()
        removed = initial_count - len(self.todos)
        print(f"✓ Removed {removed} completed task(s).")

def main():
    todo_list = TodoList()
    
    print("=" * 60)
    print("              WELCOME TO TO-DO LIST CLI")
    print("=" * 60)
    
    while True:
        print("\nCommands:")
        print("1. Add task")
        print("2. View tasks")
        print("3. Complete task")
        print("4. Delete task")
        print("5. Clear completed tasks")
        print("6. Exit")
        
        choice = input("\nEnter your choice (1-6): ")
        
        if choice == '1':
            task = input("Enter task description: ")
            if task.strip():
                todo_list.add_task(task)
            else:
                print("Task cannot be empty!")
        
        elif choice == '2':
            todo_list.view_tasks()
        
        elif choice == '3':
            try:
                task_id = int(input("Enter task ID to complete: "))
                todo_list.complete_task(task_id)
            except ValueError:
                print("Please enter a valid task ID number.")
        
        elif choice == '4':
            try:
                task_id = int(input("Enter task ID to delete: "))
                todo_list.delete_task(task_id)
            except ValueError:
                print("Please enter a valid task ID number.")
        
        elif choice == '5':
            confirm = input("Clear all completed tasks? (y/n): ")
            if confirm.lower() == 'y':
                todo_list.clear_completed()
        
        elif choice == '6':
            print("\nThank you for using To-Do List CLI!")
            break
        
        else:
            print("Invalid choice. Please select 1-6.")

if __name__ == "__main__":
    main()

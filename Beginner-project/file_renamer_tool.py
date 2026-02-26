#!/usr/bin/env python3
"""
File Renamer Tool
Batch rename files with various patterns and options
"""

import os
import re
from pathlib import Path
from datetime import datetime

class FileRenamer:
    def __init__(self, directory="."):
        self.directory = Path(directory)
        self.files = []
        self.preview_mode = True
    
    def scan_directory(self, pattern="*"):
        """Scan directory for files matching pattern"""
        self.files = list(self.directory.glob(pattern))
        return [f.name for f in self.files if f.is_file()]
    
    def rename_add_prefix(self, prefix):
        """Add prefix to filenames"""
        changes = []
        for file in self.files:
            if file.is_file():
                new_name = f"{prefix}{file.name}"
                changes.append((file.name, new_name))
        return changes
    
    def rename_add_suffix(self, suffix):
        """Add suffix before file extension"""
        changes = []
        for file in self.files:
            if file.is_file():
                stem = file.stem
                ext = file.suffix
                new_name = f"{stem}{suffix}{ext}"
                changes.append((file.name, new_name))
        return changes
    
    def rename_replace(self, find, replace):
        """Replace text in filenames"""
        changes = []
        for file in self.files:
            if file.is_file():
                new_name = file.name.replace(find, replace)
                if new_name != file.name:
                    changes.append((file.name, new_name))
        return changes
    
    def rename_sequential(self, base_name, start_number=1, padding=3):
        """Rename files with sequential numbers"""
        changes = []
        for i, file in enumerate(self.files, start=start_number):
            if file.is_file():
                ext = file.suffix
                new_name = f"{base_name}_{str(i).zfill(padding)}{ext}"
                changes.append((file.name, new_name))
        return changes
    
    def rename_lowercase(self):
        """Convert filenames to lowercase"""
        changes = []
        for file in self.files:
            if file.is_file():
                new_name = file.name.lower()
                if new_name != file.name:
                    changes.append((file.name, new_name))
        return changes
    
    def rename_uppercase(self):
        """Convert filenames to uppercase"""
        changes = []
        for file in self.files:
            if file.is_file():
                new_name = file.name.upper()
                if new_name != file.name:
                    changes.append((file.name, new_name))
        return changes
    
    def rename_title_case(self):
        """Convert filenames to title case"""
        changes = []
        for file in self.files:
            if file.is_file():
                stem = file.stem.title()
                ext = file.suffix
                new_name = f"{stem}{ext}"
                if new_name != file.name:
                    changes.append((file.name, new_name))
        return changes
    
    def rename_remove_spaces(self, replacement="_"):
        """Remove or replace spaces in filenames"""
        changes = []
        for file in self.files:
            if file.is_file():
                new_name = file.name.replace(" ", replacement)
                if new_name != file.name:
                    changes.append((file.name, new_name))
        return changes
    
    def rename_remove_special_chars(self):
        """Remove special characters from filenames"""
        changes = []
        for file in self.files:
            if file.is_file():
                # Keep only alphanumeric, dash, underscore, dot
                stem = re.sub(r'[^a-zA-Z0-9_.-]', '', file.stem)
                new_name = f"{stem}{file.suffix}"
                if new_name != file.name:
                    changes.append((file.name, new_name))
        return changes
    
    def rename_add_date(self, date_format="%Y%m%d", position="prefix"):
        """Add current date to filenames"""
        date_str = datetime.now().strftime(date_format)
        changes = []
        
        for file in self.files:
            if file.is_file():
                if position == "prefix":
                    new_name = f"{date_str}_{file.name}"
                else:
                    new_name = f"{file.stem}_{date_str}{file.suffix}"
                changes.append((file.name, new_name))
        
        return changes
    
    def apply_changes(self, changes):
        """Apply the rename changes"""
        success_count = 0
        errors = []
        
        for old_name, new_name in changes:
            old_path = self.directory / old_name
            new_path = self.directory / new_name
            
            try:
                # Check if target already exists
                if new_path.exists():
                    errors.append(f"{old_name} -> {new_name} (file already exists)")
                    continue
                
                old_path.rename(new_path)
                success_count += 1
            except Exception as e:
                errors.append(f"{old_name} -> {new_name} (error: {str(e)})")
        
        return success_count, errors

def display_changes(changes):
    """Display preview of rename changes"""
    if not changes:
        print("\nNo changes to make.")
        return
    
    print("\n" + "=" * 80)
    print("                         RENAME PREVIEW")
    print("=" * 80)
    print(f"{'Original Name':<35} -> {'New Name':<35}")
    print("-" * 80)
    
    for old_name, new_name in changes:
        print(f"{old_name:<35} -> {new_name:<35}")
    
    print("=" * 80)
    print(f"Total files to rename: {len(changes)}")
    print("=" * 80)

def main():
    print("=" * 80)
    print("                        FILE RENAMER TOOL")
    print("=" * 80)
    
    # Get working directory
    print("\nCurrent directory:", os.getcwd())
    change_dir = input("Change directory? (y/n): ")
    
    if change_dir.lower() == 'y':
        new_dir = input("Enter directory path: ").strip()
        if os.path.isdir(new_dir):
            os.chdir(new_dir)
            print(f"Changed to: {os.getcwd()}")
        else:
            print("Invalid directory. Using current directory.")
    
    renamer = FileRenamer()
    
    while True:
        print("\n" + "=" * 80)
        print("Options:")
        print("1. List files in directory")
        print("2. Add prefix to filenames")
        print("3. Add suffix to filenames")
        print("4. Find and replace in filenames")
        print("5. Sequential numbering")
        print("6. Change case (lowercase/uppercase/title)")
        print("7. Remove/replace spaces")
        print("8. Remove special characters")
        print("9. Add date to filenames")
        print("10. Exit")
        print("=" * 80)
        
        choice = input("\nEnter your choice (1-10): ")
        
        if choice == '1':
            # List files
            pattern = input("\nFile pattern (e.g., *.txt, *, image*): ") or "*"
            files = renamer.scan_directory(pattern)
            
            print("\n" + "=" * 80)
            print(f"Files matching '{pattern}':")
            print("=" * 80)
            
            if files:
                for i, file in enumerate(files, 1):
                    print(f"{i}. {file}")
                print(f"\nTotal: {len(files)} file(s)")
            else:
                print("No files found.")
            
            print("=" * 80)
        
        elif choice == '2':
            # Add prefix
            pattern = input("\nFile pattern (e.g., *.txt, *): ") or "*"
            renamer.scan_directory(pattern)
            
            prefix = input("Enter prefix: ").strip()
            if prefix:
                changes = renamer.rename_add_prefix(prefix)
                display_changes(changes)
                
                if changes:
                    confirm = input("\nApply changes? (y/n): ")
                    if confirm.lower() == 'y':
                        success, errors = renamer.apply_changes(changes)
                        print(f"\n✓ Successfully renamed {success} file(s)")
                        if errors:
                            print(f"✗ {len(errors)} error(s):")
                            for error in errors:
                                print(f"  {error}")
        
        elif choice == '3':
            # Add suffix
            pattern = input("\nFile pattern (e.g., *.txt, *): ") or "*"
            renamer.scan_directory(pattern)
            
            suffix = input("Enter suffix: ").strip()
            if suffix:
                changes = renamer.rename_add_suffix(suffix)
                display_changes(changes)
                
                if changes:
                    confirm = input("\nApply changes? (y/n): ")
                    if confirm.lower() == 'y':
                        success, errors = renamer.apply_changes(changes)
                        print(f"\n✓ Successfully renamed {success} file(s)")
                        if errors:
                            print(f"✗ {len(errors)} error(s)")
        
        elif choice == '4':
            # Find and replace
            pattern = input("\nFile pattern (e.g., *.txt, *): ") or "*"
            renamer.scan_directory(pattern)
            
            find = input("Find text: ").strip()
            replace = input("Replace with: ").strip()
            
            if find:
                changes = renamer.rename_replace(find, replace)
                display_changes(changes)
                
                if changes:
                    confirm = input("\nApply changes? (y/n): ")
                    if confirm.lower() == 'y':
                        success, errors = renamer.apply_changes(changes)
                        print(f"\n✓ Successfully renamed {success} file(s)")
        
        elif choice == '5':
            # Sequential numbering
            pattern = input("\nFile pattern (e.g., *.txt, *): ") or "*"
            renamer.scan_directory(pattern)
            
            base_name = input("Base name: ").strip()
            try:
                start_num = int(input("Start number (default 1): ") or "1")
                padding = int(input("Number padding (default 3): ") or "3")
                
                changes = renamer.rename_sequential(base_name, start_num, padding)
                display_changes(changes)
                
                if changes:
                    confirm = input("\nApply changes? (y/n): ")
                    if confirm.lower() == 'y':
                        success, errors = renamer.apply_changes(changes)
                        print(f"\n✓ Successfully renamed {success} file(s)")
            except ValueError:
                print("Invalid number input!")
        
        elif choice == '6':
            # Change case
            pattern = input("\nFile pattern (e.g., *.txt, *): ") or "*"
            renamer.scan_directory(pattern)
            
            print("\nCase options:")
            print("1. Lowercase")
            print("2. UPPERCASE")
            print("3. Title Case")
            
            case_choice = input("Select (1-3): ")
            
            if case_choice == '1':
                changes = renamer.rename_lowercase()
            elif case_choice == '2':
                changes = renamer.rename_uppercase()
            elif case_choice == '3':
                changes = renamer.rename_title_case()
            else:
                print("Invalid choice!")
                continue
            
            display_changes(changes)
            
            if changes:
                confirm = input("\nApply changes? (y/n): ")
                if confirm.lower() == 'y':
                    success, errors = renamer.apply_changes(changes)
                    print(f"\n✓ Successfully renamed {success} file(s)")
        
        elif choice == '7':
            # Remove/replace spaces
            pattern = input("\nFile pattern (e.g., *.txt, *): ") or "*"
            renamer.scan_directory(pattern)
            
            replacement = input("Replace spaces with (default '_'): ").strip() or "_"
            changes = renamer.rename_remove_spaces(replacement)
            display_changes(changes)
            
            if changes:
                confirm = input("\nApply changes? (y/n): ")
                if confirm.lower() == 'y':
                    success, errors = renamer.apply_changes(changes)
                    print(f"\n✓ Successfully renamed {success} file(s)")
        
        elif choice == '8':
            # Remove special characters
            pattern = input("\nFile pattern (e.g., *.txt, *): ") or "*"
            renamer.scan_directory(pattern)
            
            changes = renamer.rename_remove_special_chars()
            display_changes(changes)
            
            if changes:
                confirm = input("\nApply changes? (y/n): ")
                if confirm.lower() == 'y':
                    success, errors = renamer.apply_changes(changes)
                    print(f"\n✓ Successfully renamed {success} file(s)")
        
        elif choice == '9':
            # Add date
            pattern = input("\nFile pattern (e.g., *.txt, *): ") or "*"
            renamer.scan_directory(pattern)
            
            print("\nDate format:")
            print("1. YYYYMMDD (e.g., 20260225)")
            print("2. YYYY-MM-DD (e.g., 2026-02-25)")
            print("3. DD-MM-YYYY (e.g., 25-02-2026)")
            
            format_choice = input("Select format (1-3): ")
            
            formats = {
                '1': "%Y%m%d",
                '2': "%Y-%m-%d",
                '3': "%d-%m-%Y"
            }
            
            date_format = formats.get(format_choice, "%Y%m%d")
            
            print("\nPosition:")
            print("1. Prefix (date_filename.ext)")
            print("2. Suffix (filename_date.ext)")
            
            position_choice = input("Select position (1-2): ")
            position = "prefix" if position_choice == "1" else "suffix"
            
            changes = renamer.rename_add_date(date_format, position)
            display_changes(changes)
            
            if changes:
                confirm = input("\nApply changes? (y/n): ")
                if confirm.lower() == 'y':
                    success, errors = renamer.apply_changes(changes)
                    print(f"\n✓ Successfully renamed {success} file(s)")
        
        elif choice == '10':
            print("\nGoodbye! 📁")
            break
        
        else:
            print("Invalid choice. Please select 1-10.")

if __name__ == "__main__":
    main()

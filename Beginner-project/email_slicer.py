#!/usr/bin/env python3
"""
Email Slicer
Extract username and domain from email addresses
"""

import re

class EmailSlicer:
    def __init__(self):
        self.email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    
    def validate_email(self, email):
        """Validate email format"""
        return re.match(self.email_pattern, email) is not None
    
    def slice_email(self, email):
        """Slice email into components"""
        if not self.validate_email(email):
            return None
        
        # Split at @ symbol
        parts = email.split('@')
        username = parts[0]
        domain = parts[1]
        
        # Further split domain
        domain_parts = domain.split('.')
        domain_name = '.'.join(domain_parts[:-1])
        tld = domain_parts[-1]
        
        return {
            'email': email,
            'username': username,
            'domain': domain,
            'domain_name': domain_name,
            'tld': tld
        }
    
    def analyze_username(self, username):
        """Analyze username components"""
        analysis = {
            'length': len(username),
            'has_numbers': any(c.isdigit() for c in username),
            'has_dots': '.' in username,
            'has_underscore': '_' in username,
            'has_hyphen': '-' in username,
            'has_plus': '+' in username
        }
        
        # Try to extract name parts
        if '.' in username:
            parts = username.split('.')
            analysis['possible_parts'] = parts
        elif '_' in username:
            parts = username.split('_')
            analysis['possible_parts'] = parts
        
        return analysis
    
    def get_domain_info(self, domain):
        """Get information about domain"""
        common_providers = {
            'gmail.com': 'Google Gmail',
            'yahoo.com': 'Yahoo Mail',
            'outlook.com': 'Microsoft Outlook',
            'hotmail.com': 'Microsoft Hotmail',
            'icloud.com': 'Apple iCloud',
            'protonmail.com': 'ProtonMail',
            'aol.com': 'AOL Mail',
            'mail.com': 'Mail.com',
            'zoho.com': 'Zoho Mail',
            'yandex.com': 'Yandex Mail'
        }
        
        provider = common_providers.get(domain.lower(), 'Unknown Provider')
        
        return {
            'provider': provider,
            'is_common': domain.lower() in common_providers
        }

def display_email_slice(slice_data):
    """Display sliced email information"""
    print("\n" + "=" * 60)
    print("                  EMAIL ANALYSIS")
    print("=" * 60)
    print(f"Full Email:      {slice_data['email']}")
    print("-" * 60)
    print(f"Username:        {slice_data['username']}")
    print(f"Domain:          {slice_data['domain']}")
    print(f"Domain Name:     {slice_data['domain_name']}")
    print(f"TLD:             .{slice_data['tld']}")
    print("=" * 60)

def display_detailed_analysis(slice_data, username_analysis, domain_info):
    """Display detailed email analysis"""
    print("\n" + "=" * 60)
    print("              DETAILED EMAIL ANALYSIS")
    print("=" * 60)
    print(f"\n📧 Full Email: {slice_data['email']}\n")
    
    print("👤 Username Analysis:")
    print(f"   Username:         {slice_data['username']}")
    print(f"   Length:           {username_analysis['length']} characters")
    print(f"   Contains numbers: {'Yes' if username_analysis['has_numbers'] else 'No'}")
    print(f"   Contains dots:    {'Yes' if username_analysis['has_dots'] else 'No'}")
    print(f"   Contains '_':     {'Yes' if username_analysis['has_underscore'] else 'No'}")
    print(f"   Contains '-':     {'Yes' if username_analysis['has_hyphen'] else 'No'}")
    print(f"   Contains '+':     {'Yes' if username_analysis['has_plus'] else 'No'}")
    
    if 'possible_parts' in username_analysis:
        print(f"   Possible parts:   {', '.join(username_analysis['possible_parts'])}")
    
    print(f"\n🌐 Domain Analysis:")
    print(f"   Full domain:      {slice_data['domain']}")
    print(f"   Domain name:      {slice_data['domain_name']}")
    print(f"   TLD:              .{slice_data['tld']}")
    print(f"   Provider:         {domain_info['provider']}")
    print(f"   Common provider:  {'Yes' if domain_info['is_common'] else 'No'}")
    
    print("=" * 60)

def batch_process_emails(emails):
    """Process multiple emails"""
    slicer = EmailSlicer()
    results = []
    
    print("\n" + "=" * 80)
    print("                        BATCH PROCESSING")
    print("=" * 80)
    print(f"{'Email':<35} {'Username':<20} {'Domain':<20}")
    print("-" * 80)
    
    for email in emails:
        email = email.strip()
        if not email:
            continue
        
        slice_data = slicer.slice_email(email)
        if slice_data:
            results.append(slice_data)
            print(f"{email:<35} {slice_data['username']:<20} {slice_data['domain']:<20}")
        else:
            print(f"{email:<35} {'INVALID EMAIL':<40}")
    
    print("=" * 80)
    print(f"Processed: {len(results)} valid email(s) out of {len(emails)}")
    print("=" * 80)
    
    return results

def generate_email_variations(username, domain):
    """Generate common email variations"""
    variations = [
        f"{username}@{domain}",
        f"{username}.personal@{domain}",
        f"{username}.work@{domain}",
        f"{username}+spam@{domain}",
        f"{username}+newsletter@{domain}"
    ]
    
    return variations

def suggest_professional_email(name, domain):
    """Suggest professional email formats"""
    name = name.strip().lower()
    parts = name.split()
    
    suggestions = []
    
    if len(parts) >= 2:
        first = parts[0]
        last = parts[-1]
        
        suggestions.append(f"{first}.{last}@{domain}")
        suggestions.append(f"{first}{last}@{domain}")
        suggestions.append(f"{first[0]}{last}@{domain}")
        suggestions.append(f"{first}.{last[0]}@{domain}")
        suggestions.append(f"{last}.{first}@{domain}")
    else:
        suggestions.append(f"{name}@{domain}")
        suggestions.append(f"contact.{name}@{domain}")
    
    return suggestions

def main():
    slicer = EmailSlicer()
    
    print("=" * 60)
    print("                 EMAIL SLICER")
    print("=" * 60)
    print("\nExtract username and domain from email addresses")
    
    while True:
        print("\n" + "=" * 60)
        print("Options:")
        print("1. Slice single email")
        print("2. Detailed email analysis")
        print("3. Batch process emails")
        print("4. Generate email variations")
        print("5. Suggest professional email")
        print("6. Validate email format")
        print("7. Exit")
        print("=" * 60)
        
        choice = input("\nEnter your choice (1-7): ")
        
        if choice == '1':
            # Slice single email
            email = input("\nEnter email address: ").strip()
            
            if email:
                slice_data = slicer.slice_email(email)
                
                if slice_data:
                    display_email_slice(slice_data)
                else:
                    print("\n❌ Invalid email format!")
        
        elif choice == '2':
            # Detailed analysis
            email = input("\nEnter email address: ").strip()
            
            if email:
                slice_data = slicer.slice_email(email)
                
                if slice_data:
                    username_analysis = slicer.analyze_username(slice_data['username'])
                    domain_info = slicer.get_domain_info(slice_data['domain'])
                    display_detailed_analysis(slice_data, username_analysis, domain_info)
                else:
                    print("\n❌ Invalid email format!")
        
        elif choice == '3':
            # Batch process
            print("\nEnter email addresses (one per line, empty line to finish):")
            emails = []
            
            while True:
                email = input().strip()
                if not email:
                    break
                emails.append(email)
            
            if emails:
                results = batch_process_emails(emails)
                
                # Offer to save results
                save = input("\nSave results to file? (y/n): ")
                if save.lower() == 'y':
                    filename = input("Enter filename: ") or "email_results.txt"
                    
                    with open(filename, 'w') as f:
                        f.write("Email Analysis Results\n")
                        f.write("=" * 80 + "\n\n")
                        
                        for result in results:
                            f.write(f"Email:    {result['email']}\n")
                            f.write(f"Username: {result['username']}\n")
                            f.write(f"Domain:   {result['domain']}\n")
                            f.write(f"TLD:      {result['tld']}\n")
                            f.write("-" * 80 + "\n")
                    
                    print(f"\n✓ Results saved to {filename}")
        
        elif choice == '4':
            # Generate variations
            username = input("\nEnter username: ").strip()
            domain = input("Enter domain: ").strip()
            
            if username and domain:
                variations = generate_email_variations(username, domain)
                
                print("\n" + "=" * 60)
                print("             EMAIL VARIATIONS")
                print("=" * 60)
                
                for i, email in enumerate(variations, 1):
                    print(f"{i}. {email}")
                
                print("=" * 60)
        
        elif choice == '5':
            # Suggest professional email
            name = input("\nEnter full name: ").strip()
            domain = input("Enter domain: ").strip()
            
            if name and domain:
                suggestions = suggest_professional_email(name, domain)
                
                print("\n" + "=" * 60)
                print("          PROFESSIONAL EMAIL SUGGESTIONS")
                print("=" * 60)
                
                for i, email in enumerate(suggestions, 1):
                    print(f"{i}. {email}")
                
                print("=" * 60)
                print("\nTip: Use firstname.lastname format for professional emails")
        
        elif choice == '6':
            # Validate email
            email = input("\nEnter email address to validate: ").strip()
            
            if email:
                is_valid = slicer.validate_email(email)
                
                print("\n" + "=" * 60)
                if is_valid:
                    print("✓ Valid email format")
                else:
                    print("✗ Invalid email format")
                    print("\nValid email format:")
                    print("  • username@domain.tld")
                    print("  • Can contain letters, numbers, dots, underscores, +, -")
                    print("  • Must have @ symbol")
                    print("  • Must have valid domain with TLD")
                print("=" * 60)
        
        elif choice == '7':
            print("\nGoodbye! 📧")
            break
        
        else:
            print("Invalid choice. Please select 1-7.")

if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
Tip Calculator
Calculate tips and split bills among multiple people
"""

def calculate_tip(bill_amount, tip_percentage):
    """Calculate tip amount and total"""
    tip_amount = bill_amount * (tip_percentage / 100)
    total = bill_amount + tip_amount
    return tip_amount, total

def split_bill(total, num_people):
    """Split the total bill among people"""
    per_person = total / num_people
    return per_person

def display_bill_breakdown(bill_amount, tip_percentage, tip_amount, total, 
                          num_people=1, per_person=None):
    """Display a formatted bill breakdown"""
    print("\n" + "=" * 50)
    print("              BILL BREAKDOWN")
    print("=" * 50)
    print(f"Subtotal:        ${bill_amount:>10.2f}")
    print(f"Tip ({tip_percentage}%):       ${tip_amount:>10.2f}")
    print("-" * 50)
    print(f"Total:           ${total:>10.2f}")
    
    if num_people > 1 and per_person:
        print("=" * 50)
        print(f"Split {num_people} ways:    ${per_person:>10.2f} per person")
    
    print("=" * 50)

def get_tip_suggestion(service_quality):
    """Suggest tip percentage based on service quality"""
    suggestions = {
        'poor': 10,
        'okay': 15,
        'good': 18,
        'great': 20,
        'excellent': 25
    }
    return suggestions.get(service_quality.lower(), 15)

def main():
    print("=" * 50)
    print("             TIP CALCULATOR")
    print("=" * 50)
    
    while True:
        print("\nOptions:")
        print("1. Calculate tip")
        print("2. Calculate tip with bill split")
        print("3. Quick tip reference")
        print("4. Service quality guide")
        print("5. Exit")
        
        choice = input("\nEnter your choice (1-5): ")
        
        if choice in ['1', '2']:
            try:
                # Get bill amount
                bill_amount = float(input("\nEnter bill amount: $"))
                
                if bill_amount <= 0:
                    print("Bill amount must be greater than 0!")
                    continue
                
                # Get tip percentage
                print("\nTip options:")
                print("1. Enter custom percentage")
                print("2. Choose based on service quality")
                print("3. Standard percentages")
                
                tip_choice = input("\nSelect option (1-3): ")
                
                if tip_choice == '1':
                    tip_percentage = float(input("Enter tip percentage: "))
                
                elif tip_choice == '2':
                    print("\nService quality:")
                    print("poor | okay | good | great | excellent")
                    quality = input("How was the service? ")
                    tip_percentage = get_tip_suggestion(quality)
                    print(f"Suggested tip: {tip_percentage}%")
                
                elif tip_choice == '3':
                    print("\nStandard tips:")
                    print("1. 10% (Minimum)")
                    print("2. 15% (Standard)")
                    print("3. 18% (Good)")
                    print("4. 20% (Great)")
                    print("5. 25% (Exceptional)")
                    
                    std_choice = input("Select (1-5): ")
                    std_tips = {'1': 10, '2': 15, '3': 18, '4': 20, '5': 25}
                    tip_percentage = std_tips.get(std_choice, 15)
                
                else:
                    print("Invalid option. Using 15% as default.")
                    tip_percentage = 15
                
                # Calculate tip and total
                tip_amount, total = calculate_tip(bill_amount, tip_percentage)
                
                # Handle bill splitting for choice 2
                if choice == '2':
                    num_people = int(input("\nNumber of people: "))
                    if num_people < 1:
                        print("Number of people must be at least 1!")
                        continue
                    
                    per_person = split_bill(total, num_people)
                    display_bill_breakdown(bill_amount, tip_percentage, tip_amount, 
                                         total, num_people, per_person)
                else:
                    display_bill_breakdown(bill_amount, tip_percentage, tip_amount, total)
                
                # Additional calculations
                print("\nAdditional info:")
                print(f"Tip per dollar: ${tip_amount/bill_amount:.4f}")
                print(f"Effective rate: {(total/bill_amount - 1)*100:.2f}%")
            
            except ValueError:
                print("Error: Please enter valid numbers!")
        
        elif choice == '3':
            # Quick reference for different bill amounts
            print("\n" + "=" * 70)
            print("                    QUICK TIP REFERENCE")
            print("=" * 70)
            print(f"{'Bill':<12} {'10%':<12} {'15%':<12} {'18%':<12} {'20%':<12} {'25%':<12}")
            print("-" * 70)
            
            sample_bills = [10, 20, 30, 50, 75, 100, 150, 200]
            for bill in sample_bills:
                tips = [bill * pct / 100 for pct in [10, 15, 18, 20, 25]]
                print(f"${bill:<11}", end="")
                for tip in tips:
                    print(f"${tip:<11.2f}", end="")
                print()
            
            print("=" * 70)
            print("Note: Add the tip to the bill amount for the total.")
        
        elif choice == '4':
            # Service quality tipping guide
            print("\n" + "=" * 50)
            print("          SERVICE QUALITY TIP GUIDE")
            print("=" * 50)
            print("Poor Service:        10-12%")
            print("  - Slow, inattentive, mistakes")
            print()
            print("Okay Service:        15%")
            print("  - Standard, nothing special")
            print()
            print("Good Service:        18%")
            print("  - Attentive, friendly")
            print()
            print("Great Service:       20%")
            print("  - Excellent attention, personable")
            print()
            print("Excellent Service:   25%+")
            print("  - Exceptional, went above & beyond")
            print("=" * 50)
            print("\nRemember: Tipping is customary but voluntary.")
            print("Tip based on service quality and your budget.")
        
        elif choice == '5':
            print("\nThank you for using Tip Calculator!")
            break
        
        else:
            print("Invalid choice. Please select 1-5.")

if __name__ == "__main__":
    main()

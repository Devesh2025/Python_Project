#!/usr/bin/env python3
"""
BMI Calculator
Calculate Body Mass Index and provide health category information
"""

def calculate_bmi(weight_kg, height_m):
    """Calculate BMI given weight in kg and height in meters"""
    bmi = weight_kg / (height_m ** 2)
    return bmi

def get_bmi_category(bmi):
    """Determine BMI category"""
    if bmi < 16:
        return "Severe Thinness", "🔴"
    elif bmi < 17:
        return "Moderate Thinness", "🟠"
    elif bmi < 18.5:
        return "Mild Thinness", "🟡"
    elif bmi < 25:
        return "Normal", "🟢"
    elif bmi < 30:
        return "Overweight", "🟡"
    elif bmi < 35:
        return "Obese Class I", "🟠"
    elif bmi < 40:
        return "Obese Class II", "🔴"
    else:
        return "Obese Class III", "🔴"

def get_health_recommendation(bmi):
    """Get health recommendations based on BMI"""
    if bmi < 18.5:
        return """
        Recommendations:
        • Consult with a healthcare provider
        • Consider a balanced, nutrient-rich diet
        • Include strength training exercises
        • Monitor your weight regularly
        """
    elif bmi < 25:
        return """
        Recommendations:
        • Maintain your healthy weight
        • Continue regular physical activity
        • Keep eating a balanced diet
        • Annual health check-ups
        """
    elif bmi < 30:
        return """
        Recommendations:
        • Consider losing 5-10% of your weight
        • Increase physical activity (150 min/week)
        • Reduce portion sizes
        • Choose healthier food options
        • Consult a healthcare provider
        """
    else:
        return """
        Recommendations:
        • Consult a healthcare provider immediately
        • Develop a weight management plan
        • Regular physical activity (as advised)
        • Consider dietary counseling
        • Monitor health markers regularly
        """

def pounds_to_kg(pounds):
    """Convert pounds to kilograms"""
    return pounds * 0.453592

def feet_inches_to_meters(feet, inches):
    """Convert feet and inches to meters"""
    total_inches = (feet * 12) + inches
    return total_inches * 0.0254

def display_bmi_chart():
    """Display BMI categories chart"""
    print("\n" + "=" * 60)
    print("                   BMI CATEGORIES CHART")
    print("=" * 60)
    print("BMI Range          Category                Health Risk")
    print("-" * 60)
    print("< 16.0             Severe Thinness         High")
    print("16.0 - 16.9        Moderate Thinness       Medium")
    print("17.0 - 18.4        Mild Thinness           Low")
    print("18.5 - 24.9        Normal                  Minimal")
    print("25.0 - 29.9        Overweight              Low")
    print("30.0 - 34.9        Obese Class I           Medium")
    print("35.0 - 39.9        Obese Class II          High")
    print("≥ 40.0             Obese Class III         Very High")
    print("=" * 60)

def display_result(weight, height, bmi, category, indicator):
    """Display BMI calculation results"""
    print("\n" + "=" * 60)
    print("                    YOUR BMI RESULTS")
    print("=" * 60)
    print(f"Weight:      {weight:.2f} kg")
    print(f"Height:      {height:.2f} m ({height*100:.1f} cm)")
    print(f"\nBMI:         {bmi:.1f}")
    print(f"Category:    {category} {indicator}")
    print("=" * 60)

def calculate_ideal_weight_range(height_m):
    """Calculate ideal weight range for given height"""
    # Using BMI range 18.5 - 24.9 for normal weight
    min_weight = 18.5 * (height_m ** 2)
    max_weight = 24.9 * (height_m ** 2)
    return min_weight, max_weight

def main():
    print("=" * 60)
    print("                   BMI CALCULATOR")
    print("=" * 60)
    print("\nBody Mass Index (BMI) is a measure of body fat based on")
    print("height and weight that applies to adult men and women.")
    
    while True:
        print("\n" + "=" * 60)
        print("Options:")
        print("1. Calculate BMI (Metric: kg, meters)")
        print("2. Calculate BMI (Imperial: pounds, feet/inches)")
        print("3. View BMI Chart")
        print("4. Calculate Ideal Weight Range")
        print("5. Exit")
        print("=" * 60)
        
        choice = input("\nEnter your choice (1-5): ")
        
        if choice in ['1', '2']:
            try:
                if choice == '1':
                    # Metric units
                    weight = float(input("\nEnter your weight (kg): "))
                    height = float(input("Enter your height (m): "))
                    
                    if weight <= 0 or height <= 0:
                        print("Weight and height must be positive numbers!")
                        continue
                    
                    if height > 3:
                        print("Height seems unusually high. Please enter height in meters.")
                        continue
                
                else:
                    # Imperial units
                    weight_lbs = float(input("\nEnter your weight (pounds): "))
                    feet = int(input("Enter your height (feet): "))
                    inches = float(input("Enter additional inches: "))
                    
                    if weight_lbs <= 0 or feet < 0 or inches < 0:
                        print("Please enter valid positive numbers!")
                        continue
                    
                    weight = pounds_to_kg(weight_lbs)
                    height = feet_inches_to_meters(feet, inches)
                
                # Calculate BMI
                bmi = calculate_bmi(weight, height)
                category, indicator = get_bmi_category(bmi)
                
                # Display results
                display_result(weight, height, bmi, category, indicator)
                
                # Health recommendations
                print(get_health_recommendation(bmi))
                
                # Ideal weight range
                min_weight, max_weight = calculate_ideal_weight_range(height)
                print(f"\nYour ideal weight range: {min_weight:.1f} - {max_weight:.1f} kg")
                
                if choice == '2':
                    min_lbs = min_weight / 0.453592
                    max_lbs = max_weight / 0.453592
                    print(f"                        ({min_lbs:.1f} - {max_lbs:.1f} lbs)")
            
            except ValueError:
                print("\nError: Please enter valid numbers!")
        
        elif choice == '3':
            display_bmi_chart()
        
        elif choice == '4':
            try:
                print("\nCalculate ideal weight range:")
                print("1. Enter height in meters")
                print("2. Enter height in feet/inches")
                
                unit_choice = input("Choose (1-2): ")
                
                if unit_choice == '1':
                    height = float(input("Enter height (m): "))
                else:
                    feet = int(input("Enter feet: "))
                    inches = float(input("Enter inches: "))
                    height = feet_inches_to_meters(feet, inches)
                
                min_weight, max_weight = calculate_ideal_weight_range(height)
                
                print("\n" + "=" * 60)
                print(f"For height: {height:.2f} m ({height*100:.1f} cm)")
                print(f"\nIdeal weight range (BMI 18.5-24.9):")
                print(f"  Metric:   {min_weight:.1f} - {max_weight:.1f} kg")
                print(f"  Imperial: {min_weight/0.453592:.1f} - {max_weight/0.453592:.1f} lbs")
                print("=" * 60)
            
            except ValueError:
                print("\nError: Please enter valid numbers!")
        
        elif choice == '5':
            print("\nStay healthy! 💪")
            break
        
        else:
            print("Invalid choice. Please select 1-5.")

if __name__ == "__main__":
    main()

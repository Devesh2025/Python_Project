#!/usr/bin/env python3
"""
Currency Converter
Convert between different currencies with live exchange rates
Note: This version uses sample rates. For real-time rates, you'd need an API.
"""

import json
from datetime import datetime

# Sample exchange rates (base: USD)
# In production, these would be fetched from an API like exchangerate-api.com
EXCHANGE_RATES = {
    "USD": 1.0,      # US Dollar
    "EUR": 0.92,     # Euro
    "GBP": 0.79,     # British Pound
    "JPY": 149.50,   # Japanese Yen
    "AUD": 1.52,     # Australian Dollar
    "CAD": 1.36,     # Canadian Dollar
    "CHF": 0.88,     # Swiss Franc
    "CNY": 7.24,     # Chinese Yuan
    "INR": 83.12,    # Indian Rupee
    "MXN": 17.08,    # Mexican Peso
    "BRL": 4.97,     # Brazilian Real
    "ZAR": 18.65,    # South African Rand
    "KRW": 1338.50,  # South Korean Won
    "SGD": 1.34,     # Singapore Dollar
    "NZD": 1.64,     # New Zealand Dollar
    "HKD": 7.83,     # Hong Kong Dollar
    "SEK": 10.36,    # Swedish Krona
    "NOK": 10.58,    # Norwegian Krone
    "RUB": 92.50,    # Russian Ruble
    "TRY": 32.15,    # Turkish Lira
}

CURRENCY_NAMES = {
    "USD": "US Dollar",
    "EUR": "Euro",
    "GBP": "British Pound",
    "JPY": "Japanese Yen",
    "AUD": "Australian Dollar",
    "CAD": "Canadian Dollar",
    "CHF": "Swiss Franc",
    "CNY": "Chinese Yuan",
    "INR": "Indian Rupee",
    "MXN": "Mexican Peso",
    "BRL": "Brazilian Real",
    "ZAR": "South African Rand",
    "KRW": "South Korean Won",
    "SGD": "Singapore Dollar",
    "NZD": "New Zealand Dollar",
    "HKD": "Hong Kong Dollar",
    "SEK": "Swedish Krona",
    "NOK": "Norwegian Krone",
    "RUB": "Russian Ruble",
    "TRY": "Turkish Lira",
}

def convert_currency(amount, from_currency, to_currency):
    """Convert amount from one currency to another"""
    # Convert to USD first (base currency)
    amount_in_usd = amount / EXCHANGE_RATES[from_currency]
    
    # Convert from USD to target currency
    converted_amount = amount_in_usd * EXCHANGE_RATES[to_currency]
    
    return converted_amount

def display_currencies():
    """Display available currencies"""
    print("\n" + "=" * 60)
    print("                AVAILABLE CURRENCIES")
    print("=" * 60)
    
    currencies = list(EXCHANGE_RATES.keys())
    for i in range(0, len(currencies), 3):
        row = currencies[i:i+3]
        for code in row:
            print(f"{code} - {CURRENCY_NAMES[code]:<25}", end="")
        print()
    
    print("=" * 60)

def get_exchange_rate(from_currency, to_currency):
    """Get exchange rate between two currencies"""
    return (EXCHANGE_RATES[to_currency] / EXCHANGE_RATES[from_currency])

def display_conversion(amount, from_currency, to_currency, result):
    """Display conversion result"""
    rate = get_exchange_rate(from_currency, to_currency)
    
    print("\n" + "=" * 60)
    print("              CONVERSION RESULT")
    print("=" * 60)
    print(f"From: {amount:.2f} {from_currency} ({CURRENCY_NAMES[from_currency]})")
    print(f"To:   {result:.2f} {to_currency} ({CURRENCY_NAMES[to_currency]})")
    print("-" * 60)
    print(f"Exchange Rate: 1 {from_currency} = {rate:.6f} {to_currency}")
    print(f"               1 {to_currency} = {1/rate:.6f} {from_currency}")
    print("=" * 60)

def quick_reference():
    """Display quick conversion reference for common amounts"""
    print("\n" + "=" * 70)
    print("              QUICK CONVERSION REFERENCE (Base: USD)")
    print("=" * 70)
    
    amounts = [1, 10, 100, 1000]
    popular_currencies = ["EUR", "GBP", "JPY", "CAD", "AUD", "INR"]
    
    # Header
    print(f"{'Currency':<15}", end="")
    for amount in amounts:
        print(f"${amount:<12}", end="")
    print()
    print("-" * 70)
    
    # Conversion table
    for currency in popular_currencies:
        print(f"{currency} - {CURRENCY_NAMES[currency]:<20}"[:15], end="")
        for amount in amounts:
            result = convert_currency(amount, "USD", currency)
            print(f"{result:<12.2f}", end="")
        print()
    
    print("=" * 70)

def compare_currencies(amount, base_currency):
    """Compare value across multiple currencies"""
    print("\n" + "=" * 60)
    print(f"     {amount} {base_currency} IN DIFFERENT CURRENCIES")
    print("=" * 60)
    
    results = []
    for currency in EXCHANGE_RATES.keys():
        if currency != base_currency:
            converted = convert_currency(amount, base_currency, currency)
            results.append((currency, converted))
    
    # Sort by converted amount
    results.sort(key=lambda x: x[1], reverse=True)
    
    for currency, value in results:
        print(f"{currency} - {CURRENCY_NAMES[currency]:<25} {value:>12.2f}")
    
    print("=" * 60)

def main():
    print("=" * 60)
    print("             CURRENCY CONVERTER")
    print("=" * 60)
    print("\nNote: Exchange rates are sample values.")
    print(f"Last updated: {datetime.now().strftime('%Y-%m-%d %H:%M')}")
    
    while True:
        print("\n" + "=" * 60)
        print("Options:")
        print("1. Convert currency")
        print("2. View all currencies")
        print("3. Quick reference table")
        print("4. Compare across currencies")
        print("5. Get exchange rate")
        print("6. Exit")
        print("=" * 60)
        
        choice = input("\nEnter your choice (1-6): ")
        
        if choice == '1':
            try:
                # Get input
                print("\nEnter currency codes (e.g., USD, EUR, GBP)")
                from_currency = input("From currency: ").upper().strip()
                to_currency = input("To currency: ").upper().strip()
                
                # Validate currencies
                if from_currency not in EXCHANGE_RATES:
                    print(f"Error: '{from_currency}' is not a valid currency code")
                    continue
                if to_currency not in EXCHANGE_RATES:
                    print(f"Error: '{to_currency}' is not a valid currency code")
                    continue
                
                amount = float(input(f"Amount in {from_currency}: "))
                
                if amount < 0:
                    print("Amount cannot be negative!")
                    continue
                
                # Convert
                result = convert_currency(amount, from_currency, to_currency)
                display_conversion(amount, from_currency, to_currency, result)
                
            except ValueError:
                print("Error: Please enter a valid number for amount")
        
        elif choice == '2':
            display_currencies()
        
        elif choice == '3':
            quick_reference()
        
        elif choice == '4':
            try:
                print("\nEnter currency code to compare from:")
                base_currency = input("Currency: ").upper().strip()
                
                if base_currency not in EXCHANGE_RATES:
                    print(f"Error: '{base_currency}' is not a valid currency code")
                    continue
                
                amount = float(input(f"Amount in {base_currency}: "))
                compare_currencies(amount, base_currency)
                
            except ValueError:
                print("Error: Please enter a valid number")
        
        elif choice == '5':
            try:
                from_currency = input("\nFrom currency: ").upper().strip()
                to_currency = input("To currency: ").upper().strip()
                
                if from_currency not in EXCHANGE_RATES or to_currency not in EXCHANGE_RATES:
                    print("Error: Invalid currency code(s)")
                    continue
                
                rate = get_exchange_rate(from_currency, to_currency)
                print(f"\n1 {from_currency} = {rate:.6f} {to_currency}")
                print(f"1 {to_currency} = {1/rate:.6f} {from_currency}")
                
            except Exception as e:
                print(f"Error: {e}")
        
        elif choice == '6':
            print("\nThank you for using Currency Converter!")
            break
        
        else:
            print("Invalid choice. Please select 1-6.")

if __name__ == "__main__":
    main()

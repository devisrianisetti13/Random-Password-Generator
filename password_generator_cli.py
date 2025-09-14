#!/usr/bin/env python3
"""
Random Password Generator - Command Line Interface
A beginner-friendly password generator with customizable options.
"""

import random
import string
import sys
import argparse


class PasswordGenerator:
    """A class to generate random passwords based on user preferences."""
    
    def __init__(self):
        self.lowercase = string.ascii_lowercase
        self.uppercase = string.ascii_uppercase
        self.digits = string.digits
        self.symbols = "!@#$%^&*()_+-=[]{}|;:,.<>?"
        
    def get_character_set(self, include_lowercase=True, include_uppercase=True, 
                         include_digits=True, include_symbols=True, custom_chars=""):
        """
        Build character set based on user preferences.
        
        Args:
            include_lowercase (bool): Include lowercase letters
            include_uppercase (bool): Include uppercase letters
            include_digits (bool): Include digits
            include_symbols (bool): Include symbols
            custom_chars (str): Custom characters to include
            
        Returns:
            str: Combined character set
        """
        char_set = ""
        
        if include_lowercase:
            char_set += self.lowercase
        if include_uppercase:
            char_set += self.uppercase
        if include_digits:
            char_set += self.digits
        if include_symbols:
            char_set += self.symbols
        if custom_chars:
            char_set += custom_chars
            
        return char_set
    
    def generate_password(self, length, char_set, exclude_chars=""):
        """
        Generate a random password.
        
        Args:
            length (int): Password length
            char_set (str): Character set to use
            exclude_chars (str): Characters to exclude
            
        Returns:
            str: Generated password
        """
        # Remove excluded characters
        if exclude_chars:
            char_set = ''.join(c for c in char_set if c not in exclude_chars)
        
        if not char_set:
            raise ValueError("No characters available for password generation!")
        
        if length < 1:
            raise ValueError("Password length must be at least 1!")
            
        password = ''.join(random.choice(char_set) for _ in range(length))
        return password
    
    def validate_password_strength(self, password):
        """
        Validate password strength based on common security rules.
        
        Args:
            password (str): Password to validate
            
        Returns:
            dict: Validation results with strength score and feedback
        """
        score = 0
        feedback = []
        
        # Length check
        if len(password) >= 8:
            score += 1
        else:
            feedback.append("Password should be at least 8 characters long")
            
        # Character variety checks
        has_lower = any(c.islower() for c in password)
        has_upper = any(c.isupper() for c in password)
        has_digit = any(c.isdigit() for c in password)
        has_symbol = any(c in self.symbols for c in password)
        
        if has_lower:
            score += 1
        else:
            feedback.append("Include lowercase letters")
            
        if has_upper:
            score += 1
        else:
            feedback.append("Include uppercase letters")
            
        if has_digit:
            score += 1
        else:
            feedback.append("Include numbers")
            
        if has_symbol:
            score += 1
        else:
            feedback.append("Include symbols")
        
        # Determine strength level
        if score <= 2:
            strength = "Weak"
        elif score <= 4:
            strength = "Medium"
        else:
            strength = "Strong"
            
        return {
            "score": score,
            "max_score": 5,
            "strength": strength,
            "feedback": feedback
        }


def get_user_input():
    """Get user input for password generation."""
    print("=== Random Password Generator ===\n")
    
    # Get password length
    while True:
        try:
            length = int(input("Enter password length (8-128): "))
            if 8 <= length <= 128:
                break
            else:
                print("Please enter a length between 8 and 128.")
        except ValueError:
            print("Please enter a valid number.")
    
    # Get character preferences
    print("\nCharacter set options:")
    include_lowercase = input("Include lowercase letters? (y/n, default: y): ").lower() != 'n'
    include_uppercase = input("Include uppercase letters? (y/n, default: y): ").lower() != 'n'
    include_digits = input("Include numbers? (y/n, default: y): ").lower() != 'n'
    include_symbols = input("Include symbols? (y/n, default: y): ").lower() != 'n'
    
    # Get custom characters
    custom_chars = input("Enter any custom characters to include (optional): ")
    
    # Get characters to exclude
    exclude_chars = input("Enter characters to exclude (optional): ")
    
    return length, include_lowercase, include_uppercase, include_digits, include_symbols, custom_chars, exclude_chars


def main():
    """Main function to run the password generator."""
    parser = argparse.ArgumentParser(description="Generate random passwords")
    parser.add_argument("-l", "--length", type=int, default=12, help="Password length (default: 12)")
    parser.add_argument("--no-lower", action="store_true", help="Exclude lowercase letters")
    parser.add_argument("--no-upper", action="store_true", help="Exclude uppercase letters")
    parser.add_argument("--no-digits", action="store_true", help="Exclude digits")
    parser.add_argument("--no-symbols", action="store_true", help="Exclude symbols")
    parser.add_argument("--custom", type=str, default="", help="Custom characters to include")
    parser.add_argument("--exclude", type=str, default="", help="Characters to exclude")
    parser.add_argument("--count", type=int, default=1, help="Number of passwords to generate")
    parser.add_argument("--interactive", action="store_true", help="Run in interactive mode")
    
    args = parser.parse_args()
    
    generator = PasswordGenerator()
    
    if args.interactive:
        # Interactive mode
        length, include_lower, include_upper, include_digits, include_symbols, custom_chars, exclude_chars = get_user_input()
    else:
        # Command line mode
        length = args.length
        include_lower = not args.no_lower
        include_upper = not args.no_upper
        include_digits = not args.no_digits
        include_symbols = not args.no_symbols
        custom_chars = args.custom
        exclude_chars = args.exclude
    
    try:
        # Generate character set
        char_set = generator.get_character_set(
            include_lowercase=include_lower,
            include_uppercase=include_upper,
            include_digits=include_digits,
            include_symbols=include_symbols,
            custom_chars=custom_chars
        )
        
        if not char_set:
            print("Error: No character set available. Please include at least one character type.")
            return
        
        print(f"\nGenerating {args.count} password(s)...")
        print("=" * 50)
        
        # Generate passwords
        for i in range(args.count):
            password = generator.generate_password(length, char_set, exclude_chars)
            print(f"Password {i+1}: {password}")
            
            # Show strength analysis
            if args.interactive or args.count == 1:
                strength_info = generator.validate_password_strength(password)
                print(f"Strength: {strength_info['strength']} ({strength_info['score']}/{strength_info['max_score']})")
                if strength_info['feedback']:
                    print("Suggestions:", ", ".join(strength_info['feedback']))
                print()
        
    except ValueError as e:
        print(f"Error: {e}")
        sys.exit(1)
    except KeyboardInterrupt:
        print("\nOperation cancelled by user.")
        sys.exit(0)


if __name__ == "__main__":
    main()

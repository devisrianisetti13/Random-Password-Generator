#!/usr/bin/env python3
"""
Demo script for the Random Password Generator
Shows examples of both CLI and GUI functionality
"""

import subprocess
import sys
import os


def run_cli_demo():
    """Run CLI demo with various examples."""
    print("=" * 60)
    print("🔐 RANDOM PASSWORD GENERATOR - CLI DEMO")
    print("=" * 60)
    
    examples = [
        {
            "title": "1. Basic 16-character password",
            "command": [sys.executable, "password_generator_cli.py", "-l", "16"]
        },
        {
            "title": "2. Password without symbols",
            "command": [sys.executable, "password_generator_cli.py", "-l", "12", "--no-symbols"]
        },
        {
            "title": "3. Multiple passwords with custom characters",
            "command": [sys.executable, "password_generator_cli.py", "-l", "20", "--custom", "!@#$%", "--count", "3"]
        },
        {
            "title": "4. Password excluding confusing characters",
            "command": [sys.executable, "password_generator_cli.py", "-l", "14", "--exclude", "0O1lI"]
        }
    ]
    
    for example in examples:
        print(f"\n{example['title']}")
        print("-" * 40)
        try:
            result = subprocess.run(example['command'], capture_output=True, text=True, timeout=10)
            if result.returncode == 0:
                print(result.stdout)
            else:
                print(f"Error: {result.stderr}")
        except subprocess.TimeoutExpired:
            print("Command timed out")
        except Exception as e:
            print(f"Error running command: {e}")
        
        input("Press Enter to continue to next example...")


def run_gui_demo():
    """Run GUI demo."""
    print("\n" + "=" * 60)
    print("🖥️  RANDOM PASSWORD GENERATOR - GUI DEMO")
    print("=" * 60)
    print("\nStarting the GUI application...")
    print("The GUI will open in a new window.")
    print("\nTry these features in the GUI:")
    print("• Adjust the length slider")
    print("• Toggle character types on/off")
    print("• Enable security rules")
    print("• Add custom characters")
    print("• Generate multiple passwords")
    print("• Copy passwords to clipboard")
    print("• View password history")
    
    try:
        subprocess.run([sys.executable, "password_generator_gui.py"])
    except Exception as e:
        print(f"Error starting GUI: {e}")


def main():
    """Main demo function."""
    print("Welcome to the Random Password Generator Demo!")
    print("\nThis demo will show you both the command-line and GUI versions.")
    
    while True:
        print("\n" + "=" * 40)
        print("Choose a demo option:")
        print("1. Command Line Interface (CLI) Demo")
        print("2. Graphical User Interface (GUI) Demo")
        print("3. Exit")
        print("=" * 40)
        
        choice = input("Enter your choice (1-3): ").strip()
        
        if choice == "1":
            run_cli_demo()
        elif choice == "2":
            run_gui_demo()
        elif choice == "3":
            print("\nThank you for trying the Random Password Generator!")
            print("For more information, check the README.md file.")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")


if __name__ == "__main__":
    main()

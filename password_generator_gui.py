#!/usr/bin/env python3
"""
Random Password Generator - Graphical User Interface
An advanced password generator with GUI using Tkinter.
"""

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext, simpledialog
import random
import string
import pyperclip
import threading
import time


class PasswordGeneratorGUI:
    """Advanced password generator with graphical user interface."""
    
    def __init__(self, root):
        self.root = root
        self.root.title("Advanced Password Generator")
        self.root.geometry("600x700")
        self.root.resizable(True, True)
        
        # Configure style
        self.setup_styles()
        
        # Character sets
        self.lowercase = string.ascii_lowercase
        self.uppercase = string.ascii_uppercase
        self.digits = string.digits
        self.symbols = "!@#$%^&*()_+-=[]{}|;:,.<>?/~`"
        
        # Create GUI
        self.create_widgets()
        
        # Generate initial password
        self.generate_password()
    
    def setup_styles(self):
        """Configure ttk styles for better appearance."""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Configure custom styles
        style.configure('Title.TLabel', font=('Arial', 16, 'bold'))
        style.configure('Heading.TLabel', font=('Arial', 12, 'bold'))
        style.configure('Password.TEntry', font=('Courier', 12))
        style.configure('Strength.TLabel', font=('Arial', 10, 'bold'))
    
    def create_widgets(self):
        """Create and arrange GUI widgets."""
        # Main container
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        
        # Title
        title_label = ttk.Label(main_frame, text="🔐 Advanced Password Generator", 
                               style='Title.TLabel')
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 20))
        
        # Password display section
        self.create_password_section(main_frame, 1)
        
        # Settings section
        self.create_settings_section(main_frame, 2)
        
        # Security rules section
        self.create_security_section(main_frame, 3)
        
        # Custom characters section
        self.create_custom_section(main_frame, 4)
        
        # Buttons section
        self.create_buttons_section(main_frame, 5)
        
        # Password history section
        self.create_history_section(main_frame, 6)
    
    def create_password_section(self, parent, row):
        """Create password display and strength indicator section."""
        # Password frame
        password_frame = ttk.LabelFrame(parent, text="Generated Password", padding="10")
        password_frame.grid(row=row, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))
        password_frame.columnconfigure(0, weight=1)
        
        # Password entry
        self.password_var = tk.StringVar()
        self.password_entry = ttk.Entry(password_frame, textvariable=self.password_var, 
                                       style='Password.TLabel', state='readonly', width=50)
        self.password_entry.grid(row=0, column=0, sticky=(tk.W, tk.E), padx=(0, 10))
        
        # Copy button
        copy_btn = ttk.Button(password_frame, text="📋 Copy", command=self.copy_to_clipboard)
        copy_btn.grid(row=0, column=1)
        
        # Strength indicator
        self.strength_var = tk.StringVar()
        self.strength_label = ttk.Label(password_frame, textvariable=self.strength_var, 
                                       style='Strength.TLabel')
        self.strength_label.grid(row=1, column=0, columnspan=2, pady=(5, 0))
    
    def create_settings_section(self, parent, row):
        """Create password settings section."""
        settings_frame = ttk.LabelFrame(parent, text="Password Settings", padding="10")
        settings_frame.grid(row=row, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))
        settings_frame.columnconfigure(1, weight=1)
        
        # Length setting
        ttk.Label(settings_frame, text="Length:").grid(row=0, column=0, sticky=tk.W, padx=(0, 10))
        self.length_var = tk.IntVar(value=16)
        length_scale = ttk.Scale(settings_frame, from_=4, to=128, variable=self.length_var, 
                                orient=tk.HORIZONTAL, command=self.on_length_change)
        length_scale.grid(row=0, column=1, sticky=(tk.W, tk.E), padx=(0, 10))
        self.length_label = ttk.Label(settings_frame, text="16")
        self.length_label.grid(row=0, column=2)
        
        # Character type checkboxes
        char_frame = ttk.Frame(settings_frame)
        char_frame.grid(row=1, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(10, 0))
        
        self.include_lowercase = tk.BooleanVar(value=True)
        self.include_uppercase = tk.BooleanVar(value=True)
        self.include_digits = tk.BooleanVar(value=True)
        self.include_symbols = tk.BooleanVar(value=True)
        
        ttk.Checkbutton(char_frame, text="Lowercase (a-z)", variable=self.include_lowercase,
                       command=self.generate_password).grid(row=0, column=0, sticky=tk.W, padx=(0, 20))
        ttk.Checkbutton(char_frame, text="Uppercase (A-Z)", variable=self.include_uppercase,
                       command=self.generate_password).grid(row=0, column=1, sticky=tk.W, padx=(0, 20))
        ttk.Checkbutton(char_frame, text="Numbers (0-9)", variable=self.include_digits,
                       command=self.generate_password).grid(row=1, column=0, sticky=tk.W, padx=(0, 20))
        ttk.Checkbutton(char_frame, text="Symbols (!@#$...)", variable=self.include_symbols,
                       command=self.generate_password).grid(row=1, column=1, sticky=tk.W)
    
    def create_security_section(self, parent, row):
        """Create security rules section."""
        security_frame = ttk.LabelFrame(parent, text="Security Rules", padding="10")
        security_frame.grid(row=row, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))
        
        # Security options
        self.avoid_similar = tk.BooleanVar(value=True)
        self.avoid_ambiguous = tk.BooleanVar(value=True)
        self.require_all_types = tk.BooleanVar(value=True)
        
        ttk.Checkbutton(security_frame, text="Avoid similar characters (0, O, l, 1, I)",
                       variable=self.avoid_similar, command=self.generate_password).grid(row=0, column=0, sticky=tk.W)
        ttk.Checkbutton(security_frame, text="Avoid ambiguous characters",
                       variable=self.avoid_ambiguous, command=self.generate_password).grid(row=1, column=0, sticky=tk.W)
        ttk.Checkbutton(security_frame, text="Require all selected character types",
                       variable=self.require_all_types, command=self.generate_password).grid(row=2, column=0, sticky=tk.W)
    
    def create_custom_section(self, parent, row):
        """Create custom characters section."""
        custom_frame = ttk.LabelFrame(parent, text="Custom Characters", padding="10")
        custom_frame.grid(row=row, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))
        custom_frame.columnconfigure(1, weight=1)
        
        # Include custom characters
        ttk.Label(custom_frame, text="Include:").grid(row=0, column=0, sticky=tk.W, padx=(0, 10))
        self.custom_include_var = tk.StringVar()
        custom_include_entry = ttk.Entry(custom_frame, textvariable=self.custom_include_var)
        custom_include_entry.grid(row=0, column=1, sticky=(tk.W, tk.E), padx=(0, 10))
        
        # Exclude custom characters
        ttk.Label(custom_frame, text="Exclude:").grid(row=1, column=0, sticky=tk.W, padx=(0, 10))
        self.custom_exclude_var = tk.StringVar()
        custom_exclude_entry = ttk.Entry(custom_frame, textvariable=self.custom_exclude_var)
        custom_exclude_entry.grid(row=1, column=1, sticky=(tk.W, tk.E), padx=(0, 10))
        
        # Bind events for real-time generation
        custom_include_entry.bind('<KeyRelease>', lambda e: self.generate_password())
        custom_exclude_entry.bind('<KeyRelease>', lambda e: self.generate_password())
    
    def create_buttons_section(self, parent, row):
        """Create action buttons section."""
        buttons_frame = ttk.Frame(parent)
        buttons_frame.grid(row=row, column=0, columnspan=3, pady=(0, 10))
        
        # Generate button
        generate_btn = ttk.Button(buttons_frame, text="🔄 Generate New", 
                                 command=self.generate_password)
        generate_btn.grid(row=0, column=0, padx=(0, 10))
        
        # Generate multiple button
        multi_btn = ttk.Button(buttons_frame, text="📝 Generate Multiple", 
                              command=self.generate_multiple)
        multi_btn.grid(row=0, column=1, padx=(0, 10))
        
        # Clear history button
        clear_btn = ttk.Button(buttons_frame, text="🗑️ Clear History", 
                              command=self.clear_history)
        clear_btn.grid(row=0, column=2)
    
    def create_history_section(self, parent, row):
        """Create password history section."""
        history_frame = ttk.LabelFrame(parent, text="Password History", padding="10")
        history_frame.grid(row=row, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))
        history_frame.columnconfigure(0, weight=1)
        history_frame.rowconfigure(0, weight=1)
        parent.rowconfigure(row, weight=1)
        
        # History text widget
        self.history_text = scrolledtext.ScrolledText(history_frame, height=8, width=70)
        self.history_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure text widget
        self.history_text.config(state=tk.DISABLED)
    
    def on_length_change(self, value):
        """Handle length scale change."""
        self.length_label.config(text=str(int(float(value))))
        self.generate_password()
    
    def get_character_set(self):
        """Build character set based on current settings."""
        char_set = ""
        
        if self.include_lowercase.get():
            char_set += self.lowercase
        if self.include_uppercase.get():
            char_set += self.uppercase
        if self.include_digits.get():
            char_set += self.digits
        if self.include_symbols.get():
            char_set += self.symbols
        
        # Add custom characters
        custom_include = self.custom_include_var.get()
        if custom_include:
            char_set += custom_include
        
        # Remove excluded characters
        custom_exclude = self.custom_exclude_var.get()
        if custom_exclude:
            char_set = ''.join(c for c in char_set if c not in custom_exclude)
        
        # Apply security rules
        if self.avoid_similar.get():
            similar_chars = "0O1lI"
            char_set = ''.join(c for c in char_set if c not in similar_chars)
        
        if self.avoid_ambiguous.get():
            ambiguous_chars = "{}[]()/\\~,;.<>"
            char_set = ''.join(c for c in char_set if c not in ambiguous_chars)
        
        return char_set
    
    def generate_password(self):
        """Generate a new password based on current settings."""
        try:
            char_set = self.get_character_set()
            
            if not char_set:
                self.password_var.set("No characters available!")
                self.strength_var.set("Error: No character set")
                return
            
            length = self.length_var.get()
            
            # Generate password
            password = ''.join(random.choice(char_set) for _ in range(length))
            
            # Apply security rules
            if self.require_all_types.get():
                password = self.ensure_all_types(password, char_set)
            
            self.password_var.set(password)
            
            # Update strength indicator
            self.update_strength_indicator(password)
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to generate password: {str(e)}")
    
    def ensure_all_types(self, password, char_set):
        """Ensure password contains all selected character types."""
        if not self.require_all_types.get():
            return password
        
        # Check what types are selected
        types_needed = []
        if self.include_lowercase.get():
            types_needed.append(('lowercase', self.lowercase))
        if self.include_uppercase.get():
            types_needed.append(('uppercase', self.uppercase))
        if self.include_digits.get():
            types_needed.append(('digits', self.digits))
        if self.include_symbols.get():
            types_needed.append(('symbols', self.symbols))
        
        # Check if password has all required types
        for type_name, type_chars in types_needed:
            if not any(c in type_chars for c in password):
                # Replace a random character with one from missing type
                pos = random.randint(0, len(password) - 1)
                password = password[:pos] + random.choice(type_chars) + password[pos+1:]
        
        return password
    
    def update_strength_indicator(self, password):
        """Update password strength indicator."""
        score = 0
        feedback = []
        
        # Length check
        if len(password) >= 8:
            score += 1
        else:
            feedback.append("Too short")
        
        if len(password) >= 16:
            score += 1
        
        # Character variety checks
        has_lower = any(c.islower() for c in password)
        has_upper = any(c.isupper() for c in password)
        has_digit = any(c.isdigit() for c in password)
        has_symbol = any(c in self.symbols for c in password)
        
        if has_lower:
            score += 1
        if has_upper:
            score += 1
        if has_digit:
            score += 1
        if has_symbol:
            score += 1
        
        # Determine strength
        if score <= 2:
            strength = "Weak"
            color = "red"
        elif score <= 4:
            strength = "Medium"
            color = "orange"
        else:
            strength = "Strong"
            color = "green"
        
        self.strength_var.set(f"Strength: {strength} ({score}/6)")
        self.strength_label.config(foreground=color)
    
    def copy_to_clipboard(self):
        """Copy current password to clipboard."""
        password = self.password_var.get()
        if password and password != "No characters available!":
            try:
                pyperclip.copy(password)
                self.add_to_history(f"Copied: {password}")
                messagebox.showinfo("Success", "Password copied to clipboard!")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to copy to clipboard: {str(e)}")
        else:
            messagebox.showwarning("Warning", "No password to copy!")
    
    def generate_multiple(self):
        """Generate multiple passwords."""
        try:
            count = int(tk.simpledialog.askinteger("Generate Multiple", 
                                                  "How many passwords to generate?", 
                                                  minvalue=1, maxvalue=50))
            if count:
                passwords = []
                for _ in range(count):
                    char_set = self.get_character_set()
                    length = self.length_var.get()
                    password = ''.join(random.choice(char_set) for _ in range(length))
                    if self.require_all_types.get():
                        password = self.ensure_all_types(password, char_set)
                    passwords.append(password)
                
                # Display in history
                self.add_to_history(f"Generated {count} passwords:")
                for i, pwd in enumerate(passwords, 1):
                    self.add_to_history(f"{i:2d}. {pwd}")
                
                # Copy all to clipboard
                all_passwords = '\n'.join(passwords)
                pyperclip.copy(all_passwords)
                messagebox.showinfo("Success", f"Generated {count} passwords and copied to clipboard!")
                
        except (ValueError, TypeError):
            pass  # User cancelled
    
    def add_to_history(self, text):
        """Add text to password history."""
        self.history_text.config(state=tk.NORMAL)
        timestamp = time.strftime("%H:%M:%S")
        self.history_text.insert(tk.END, f"[{timestamp}] {text}\n")
        self.history_text.see(tk.END)
        self.history_text.config(state=tk.DISABLED)
    
    def clear_history(self):
        """Clear password history."""
        self.history_text.config(state=tk.NORMAL)
        self.history_text.delete(1.0, tk.END)
        self.history_text.config(state=tk.DISABLED)


def main():
    """Main function to run the GUI application."""
    try:
        root = tk.Tk()
        app = PasswordGeneratorGUI(root)
        root.mainloop()
    except ImportError as e:
        if "pyperclip" in str(e):
            print("Error: pyperclip module not found.")
            print("Please install it using: pip install pyperclip")
        else:
            print(f"Error: {e}")
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()

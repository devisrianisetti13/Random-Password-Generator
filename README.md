# 🔐 Random Password Generator

A comprehensive password generator with both command-line and graphical user interface versions, designed for both beginners and advanced users.

## Features

### Command Line Interface (CLI)
- ✅ Customizable password length (4-128 characters)
- ✅ Character set selection (lowercase, uppercase, digits, symbols)
- ✅ Custom character inclusion/exclusion
- ✅ Password strength validation
- ✅ Interactive and non-interactive modes
- ✅ Multiple password generation
- ✅ Command-line arguments support

### Graphical User Interface (GUI)
- ✅ Modern, intuitive interface using Tkinter
- ✅ Real-time password generation
- ✅ Visual strength indicator with color coding
- ✅ Clipboard integration for easy copying
- ✅ Password history tracking
- ✅ Advanced security rules
- ✅ Custom character management
- ✅ Multiple password generation
- ✅ Exclude specific characters

## Installation

1. **Clone or download this repository**
   ```bash
   git clone <repository-url>
   cd Random-Password-Generator
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   - For GUI version: `python password_generator_gui.py`
   - For CLI version: `python password_generator_cli.py`

## Usage

### Command Line Interface

#### Interactive Mode
```bash
python password_generator_cli.py --interactive
```

#### Command Line Arguments
```bash
# Basic usage
python password_generator_cli.py -l 16

# Advanced usage
python password_generator_cli.py -l 20 --no-symbols --custom "!@#" --count 5

# Help
python password_generator_cli.py --help
```

#### Available CLI Options
- `-l, --length`: Password length (default: 12)
- `--no-lower`: Exclude lowercase letters
- `--no-upper`: Exclude uppercase letters
- `--no-digits`: Exclude digits
- `--no-symbols`: Exclude symbols
- `--custom`: Custom characters to include
- `--exclude`: Characters to exclude
- `--count`: Number of passwords to generate
- `--interactive`: Run in interactive mode

### Graphical User Interface

1. **Launch the GUI**
   ```bash
   python password_generator_gui.py
   ```

2. **Configure settings**
   - Adjust password length using the slider
   - Select character types (lowercase, uppercase, digits, symbols)
   - Set security rules (avoid similar/ambiguous characters)
   - Add custom characters or exclude specific ones

3. **Generate passwords**
   - Click "Generate New" for a single password
   - Click "Generate Multiple" for multiple passwords
   - Use "Copy" to copy the current password to clipboard

4. **View history**
   - All generated passwords are saved in the history section
   - Use "Clear History" to remove all entries

## Security Features

### Password Strength Validation
- **Length requirements**: Minimum 8 characters recommended
- **Character variety**: Checks for lowercase, uppercase, digits, and symbols
- **Strength scoring**: 6-point scale (Weak/Medium/Strong)
- **Real-time feedback**: Visual indicators and suggestions

### Security Rules
- **Avoid similar characters**: Excludes confusing characters like 0, O, l, 1, I
- **Avoid ambiguous characters**: Removes characters that might be confused
- **Require all types**: Ensures password contains all selected character types
- **Custom exclusions**: Allow users to exclude specific characters

## Examples

### CLI Examples

```bash
# Generate a 16-character password with all character types
python password_generator_cli.py -l 16

# Generate 5 passwords without symbols
python password_generator_cli.py -l 12 --no-symbols --count 5

# Generate password with custom characters
python password_generator_cli.py -l 20 --custom "!@#$%" --exclude "0O1l"

# Interactive mode
python password_generator_cli.py --interactive
```

### GUI Examples

1. **Basic Usage**
   - Set length to 16
   - Check all character types
   - Click "Generate New"

2. **Advanced Usage**
   - Set length to 24
   - Enable security rules
   - Add custom characters "!@#$%"
   - Exclude "0O1lI"
   - Generate multiple passwords

## File Structure

```
Random-Password-Generator/
├── password_generator_cli.py    # Command-line interface
├── password_generator_gui.py    # Graphical user interface
├── requirements.txt             # Python dependencies
└── README.md                   # This file
```

## Technical Details

### Dependencies
- **Python 3.6+**: Required for all functionality
- **pyperclip**: For clipboard integration in GUI
- **tkinter**: Built-in GUI framework (included with Python)

### Character Sets
- **Lowercase**: a-z (26 characters)
- **Uppercase**: A-Z (26 characters)
- **Digits**: 0-9 (10 characters)
- **Symbols**: !@#$%^&*()_+-=[]{}|;:,.<>?/~` (32 characters)

### Security Considerations
- Uses Python's `random` module for cryptographically secure random generation
- Validates input to prevent errors
- Provides strength analysis for security awareness
- Allows customization for specific security requirements

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is open source and available under the MIT License.

## Troubleshooting

### Common Issues

1. **ImportError: No module named 'pyperclip'**
   ```bash
   pip install pyperclip
   ```

2. **GUI not starting**
   - Ensure you have tkinter installed (usually included with Python)
   - On Linux: `sudo apt-get install python3-tk`

3. **Permission errors on Windows**
   - Run as administrator if needed
   - Check antivirus software settings

### Getting Help

If you encounter any issues:
1. Check the error messages carefully
2. Ensure all dependencies are installed
3. Verify Python version compatibility
4. Check file permissions

## Future Enhancements

- [ ] Password strength meter with visual progress bar
- [ ] Export passwords to file (CSV, JSON, TXT)
- [ ] Password patterns (pronounceable, memorable)
- [ ] Integration with password managers
- [ ] Dark/light theme support
- [ ] Password expiration tracking
- [ ] Batch password generation from templates
- [ ] API for programmatic access

---

**Happy Password Generating! 🔐✨**

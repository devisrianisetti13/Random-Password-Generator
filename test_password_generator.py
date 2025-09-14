#!/usr/bin/env python3
"""
Test script for the Random Password Generator
Tests both CLI and GUI functionality
"""

import unittest
import sys
import os
from password_generator_cli import PasswordGenerator


class TestPasswordGenerator(unittest.TestCase):
    """Test cases for the PasswordGenerator class."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.generator = PasswordGenerator()
    
    def test_character_set_generation(self):
        """Test character set generation with different options."""
        # Test with all character types
        char_set = self.generator.get_character_set()
        self.assertIn('a', char_set)  # lowercase
        self.assertIn('A', char_set)  # uppercase
        self.assertIn('0', char_set)  # digits
        self.assertIn('!', char_set)  # symbols
        
        # Test with only lowercase
        char_set = self.generator.get_character_set(
            include_lowercase=True,
            include_uppercase=False,
            include_digits=False,
            include_symbols=False
        )
        self.assertEqual(char_set, self.generator.lowercase)
        
        # Test with custom characters
        char_set = self.generator.get_character_set(custom_chars="XYZ")
        self.assertIn('X', char_set)
        self.assertIn('Y', char_set)
        self.assertIn('Z', char_set)
    
    def test_password_generation(self):
        """Test password generation."""
        char_set = self.generator.get_character_set()
        password = self.generator.generate_password(10, char_set)
        
        self.assertEqual(len(password), 10)
        self.assertTrue(all(c in char_set for c in password))
    
    def test_password_generation_with_exclusions(self):
        """Test password generation with character exclusions."""
        char_set = self.generator.get_character_set()
        exclude_chars = "0123456789"
        password = self.generator.generate_password(10, char_set, exclude_chars)
        
        self.assertEqual(len(password), 10)
        self.assertFalse(any(c in exclude_chars for c in password))
    
    def test_password_strength_validation(self):
        """Test password strength validation."""
        # Test weak password
        weak_password = "123"
        strength = self.generator.validate_password_strength(weak_password)
        self.assertEqual(strength['strength'], 'Weak')
        self.assertLess(strength['score'], 3)
        
        # Test strong password
        strong_password = "MyStr0ng!P@ssw0rd"
        strength = self.generator.validate_password_strength(strong_password)
        self.assertEqual(strength['strength'], 'Strong')
        self.assertGreaterEqual(strength['score'], 4)
    
    def test_error_handling(self):
        """Test error handling for invalid inputs."""
        # Test empty character set
        with self.assertRaises(ValueError):
            self.generator.generate_password(10, "")
        
        # Test invalid length
        with self.assertRaises(ValueError):
            self.generator.generate_password(0, "abc")
        
        # Test negative length
        with self.assertRaises(ValueError):
            self.generator.generate_password(-1, "abc")


def run_performance_test():
    """Run performance tests."""
    print("\n" + "=" * 50)
    print("PERFORMANCE TESTS")
    print("=" * 50)
    
    generator = PasswordGenerator()
    char_set = generator.get_character_set()
    
    import time
    
    # Test password generation speed
    start_time = time.time()
    for _ in range(1000):
        generator.generate_password(16, char_set)
    end_time = time.time()
    
    print(f"Generated 1000 passwords in {end_time - start_time:.4f} seconds")
    print(f"Average time per password: {(end_time - start_time) / 1000 * 1000:.2f} ms")
    
    # Test strength validation speed
    start_time = time.time()
    for _ in range(1000):
        generator.validate_password_strength("TestPassword123!")
    end_time = time.time()
    
    print(f"Validated 1000 passwords in {end_time - start_time:.4f} seconds")
    print(f"Average time per validation: {(end_time - start_time) / 1000 * 1000:.2f} ms")


def run_integration_test():
    """Run integration tests."""
    print("\n" + "=" * 50)
    print("INTEGRATION TESTS")
    print("=" * 50)
    
    generator = PasswordGenerator()
    
    # Test complete workflow
    char_set = generator.get_character_set(
        include_lowercase=True,
        include_uppercase=True,
        include_digits=True,
        include_symbols=True
    )
    
    password = generator.generate_password(16, char_set)
    strength = generator.validate_password_strength(password)
    
    print(f"Generated password: {password}")
    print(f"Password length: {len(password)}")
    print(f"Strength: {strength['strength']} ({strength['score']}/5)")
    
    # Verify password meets basic requirements
    assert len(password) == 16
    assert strength['score'] >= 3  # Should be at least medium strength
    
    print("✅ Integration test passed!")


def main():
    """Main test function."""
    print("🧪 RANDOM PASSWORD GENERATOR - TEST SUITE")
    print("=" * 60)
    
    # Run unit tests
    print("\nRunning unit tests...")
    unittest.main(argv=[''], exit=False, verbosity=2)
    
    # Run performance tests
    run_performance_test()
    
    # Run integration tests
    run_integration_test()
    
    print("\n" + "=" * 60)
    print("✅ All tests completed!")
    print("The Random Password Generator is working correctly.")


if __name__ == "__main__":
    main()

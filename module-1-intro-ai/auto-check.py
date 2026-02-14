#!/usr/bin/env python3
"""
Auto-check script for Module 1: Introduction to AI & Algorithms
This script validates student submissions for exercises and labs.
"""

import os
import sys
import json
from datetime import datetime

def check_lab1_submission():
    """Check if lab 1 submission exists and has required elements"""
    print("Checking Lab 1 submission...")
    
    # Check if required files exist
    required_files = ['lab1-report.md']
    for file in required_files:
        if os.path.exists(file):
            print(f"✓ {file} found")
        else:
            print(f"✗ {file} not found")
    
    print("Lab 1 check completed.")

def check_exercise_submission():
    """Check if exercise submission exists and has required elements"""
    print("Checking Exercise submission...")
    
    # Check if exercise file exists
    exercise_file = 'exercises.md'
    if os.path.exists(exercise_file):
        print("✓ Exercises file found")
        
        # Check if solutions are provided
        with open(exercise_file, 'r') as f:
            content = f.read()
            
        if 'Exercise 1:' in content and 'Exercise 2:' in content:
            print("✓ Exercise solutions found")
        else:
            print("✗ Exercise solutions not found")
    else:
        print("✗ Exercises file not found")
    
    print("Exercise check completed.")

def main():
    """Main function to run all checks"""
    print("=== Auto-Check for Module 1: Introduction to AI & Algorithms ===")
    print(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print()
    
    # Check lab submission
    check_lab1_submission()
    print()
    
    # Check exercise submission
    check_exercise_submission()
    print()
    
    print("=== Check completed ===")

if __name__ == "__main__":
    main()
#!/usr/bin/env python3
"""
Auto-check script for Grade 5 AI Labspace
This script validates the overall structure and checks if all required components are present.
"""

import os
import sys
import json
from datetime import datetime

def check_structure():
    """Check if all required directories and files exist"""
    print("Checking Grade 5 AI Labspace structure...")
    
    # Required directories
    required_dirs = [
        'module-1-intro-ai',
        'module-2-scratch', 
        'module-3-python-basics',
        'module-4-variables-input',
        'module-5-machine-learning',
        'module-6-ai-ethics',
        'assessments',
        'projects'
    ]
    
    # Check each directory
    for directory in required_dirs:
        if os.path.exists(directory):
            print(f"✓ {directory} directory found")
        else:
            print(f"✗ {directory} directory NOT found")
    
    # Check required files in root
    required_files = [
        'README.md',
        'docker-compose.yml',
        'Dockerfile'
    ]
    
    for file in required_files:
        if os.path.exists(file):
            print(f"✓ {file} found")
        else:
            print(f"✗ {file} NOT found")
    
    print("Structure check completed.")

def check_module_contents(module_name):
    """Check if a module has all required files"""
    print(f"\nChecking {module_name} contents...")
    
    required_files = [
        'README.md',
        'lab1.md',
        'lab2.md',
        'exercises.md'
    ]
    
    for file in required_files:
        if os.path.exists(f"{module_name}/{file}"):
            print(f"✓ {file} found")
        else:
            print(f"✗ {file} NOT found")

def main():
    """Main function to run all checks"""
    print("=== Auto-Check for Grade 5 AI Labspace ===")
    print(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print()
    
    # Check overall structure
    check_structure()
    
    # Check individual modules
    modules = [
        'module-1-intro-ai',
        'module-2-scratch',
        'module-3-python-basics',
        'module-4-variables-input',
        'module-5-machine-learning',
        'module-6-ai-ethics'
    ]
    
    for module in modules:
        if os.path.exists(module):
            check_module_contents(module)
    
    print("\n=== Check completed ===")
    print("If all items show ✓, your labspace is properly structured!")

if __name__ == "__main__":
    main()
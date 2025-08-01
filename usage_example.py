#!/usr/bin/env python3

"""
Example usage of the PyExplorer package
Run this script to see how the ScriptAnalyzer works
"""

import sys
import os

# Add the current directory to Python path so we can import our package
current_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, current_dir)

from pyexplorer import ScriptAnalyzer

def main():
    # Create an instance of the script analyzer
    analyzer = ScriptAnalyzer()
    
    # Analyze the example script
    script_path = "example_test_script.py"
    
    print("Analyzing Python script...")
    print(f"Target file: {script_path}")
    
    # Perform the analysis
    result = analyzer.analyze_file(script_path)
    
    # Print the results in a nicely formatted way
    analyzer.print_analysis(result)
    
    # You can also access the raw data
    print("\nRaw analysis data structure:")
    print("=" * 40)
    for key, value in result.items():
        if key != "imports":  # Don't print the detailed imports structure
            print(f"{key}: {value}")
    
    print(f"\nNumber of packages imported: {len(result.get('imports', []))}")
    
    if result.get('warnings'):
        print(f"Number of warnings/suggestions: {len(result.get('warnings', []))}")

if __name__ == "__main__":
    main()
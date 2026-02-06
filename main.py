#!/usr/bin/env python3
"""
Cybersecurity Course Module Expansion Pipeline
Main entry point for processing text files through multiple LLMs
Cybersecurity Course Module Expansion Pipeline
Text files ko multiple LLMs se process karne ka main entry point
"""

import argparse
import os
import sys

# Add the current directory to Python path to find pipeline module
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from pipeline.orchestrator import process_modules

def main():
    """
    Main function to orchestrate the processing pipeline
    Processing pipeline ko orchestrate karne ka main function
    """
    parser = argparse.ArgumentParser(
        description="Process cybersecurity course modules through multiple LLMs"
        "Cybersecurity course modules ko multiple LLMs se process karein"
    )
    
    parser.add_argument(
        "input_folder",
        help="Path to folder containing text files with course modules"
        "Course modules wale text files ka folder path"
    )
    
    parser.add_argument(
        "--output",
        "-o",
        default="pretrain.jsonl",
        help="Output JSONL filename (default: pretrain.jsonl)"
        "Output JSONL filename (default: pretrain.jsonl)"
    )
    
    args = parser.parse_args()
    
    # Input folder validation - Input folder validation
    if not os.path.exists(args.input_folder):
        print(f"Error: Input folder '{args.input_folder}' does not exist")
        print(f"Error: Input folder '{args.input_folder}' exist nahi karta")
        return
    
    # Process all modules - Sabhi modules ko process karein
    process_modules(args.input_folder, args.output)
    
    print(f"✅ Processing complete! Output saved to {args.output}")
    print(f"✅ Processing complete! Output {args.output} mein save ho gaya")

if __name__ == "__main__":
    main()
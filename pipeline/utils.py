"""
Utility functions for the pipeline
Pipeline ke liye utility functions
"""

import os
import sys
from typing import List
import hashlib

def find_text_files(folder_path: str) -> List[str]:
    """
    Find all .txt files in a folder recursively
    Folder mein sabhi .txt files recursively dhoondhein
    """
    txt_files = []
    
    try:
        for root, _, files in os.walk(folder_path):
            for file in files:
                if file.lower().endswith('.txt'):
                    full_path = os.path.join(root, file)
                    txt_files.append(full_path)
        
        print(f"Found {len(txt_files)} text files in {folder_path}")
        print(f"{folder_path} mein {len(txt_files)} text files mili")
        
    except Exception as e:
        print(f"Error searching for text files: {e}")
        print(f"Text files search karne mein error: {e}")
    
    return txt_files

def calculate_md5(text: str) -> str:
    """
    Calculate MD5 hash of text for deduplication
    Deduplication ke liye text ka MD5 hash calculate karein
    """
    return hashlib.md5(text.encode('utf-8')).hexdigest()

def format_size(size_bytes: int) -> str:
    """
    Format file size in human-readable format
    File size ko human-readable format mein format karein
    """
    for unit in ['B', 'KB', 'MB', 'GB']:
        if size_bytes < 1024.0:
            return f"{size_bytes:.2f} {unit}"
        size_bytes /= 1024.0
    return f"{size_bytes:.2f} TB"

def create_directory(path: str) -> bool:
    """
    Create directory if it doesn't exist
    Directory banaye agar exist nahi karti
    """
    try:
        os.makedirs(path, exist_ok=True)
        return True
    except Exception as e:
        print(f"Error creating directory {path}: {e}")
        print(f"Directory {path} banane mein error: {e}")
        return False

def print_progress_bar(iteration: int, total: int, prefix: str = '', length: int = 50):
    """
    Print a progress bar to console
    Console par progress bar print karein
    """
    percent = ("{0:.1f}").format(100 * (iteration / float(total)))
    filled_length = int(length * iteration // total)
    bar = '█' * filled_length + '░' * (length - filled_length)
    
    sys.stdout.write(f'\r{prefix} |{bar}| {percent}% Complete ({iteration}/{total})')
    sys.stdout.flush()
    
    if iteration == total:
        print()
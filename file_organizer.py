#!/usr/bin/env python3

import os
import shutil
from datetime import datetime

def organize_files(source_dir):
    """Organizes files in the given directory into subfolders based on file type."""
    if not os.path.isdir(source_dir):
        print(f"Error: Source directory '{source_dir}' does not exist.")
        return

    print(f"Starting file organization in: {source_dir}")

    file_types = {
        'Images': ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff', '.webp'],
        'Documents': ['.pdf', '.doc', '.docx', '.txt', '.rtf', '.odt', '.xls', '.xlsx', '.ppt', '.pptx'],
        'Videos': ['.mp4', '.mov', '.avi', '.mkv', '.flv', '.wmv'],
        'Audio': ['.mp3', '.wav', '.aac', '.flac'],
        'Archives': ['.zip', '.rar', '.7z', '.tar', '.gz'],
        'Executables': ['.exe', '.msi', '.dmg', '.app'],
        'Scripts': ['.py', '.sh', '.ps1', '.bat'],
        'Others': [] # Catch-all for files not matching other categories
    }

    for filename in os.listdir(source_dir):
        if os.path.isfile(os.path.join(source_dir, filename)):
            file_extension = os.path.splitext(filename)[1].lower()
            destination_folder = 'Others'

            for folder, extensions in file_types.items():
                if file_extension in extensions:
                    destination_folder = folder
                    break
            
            target_dir = os.path.join(source_dir, destination_folder)
            os.makedirs(target_dir, exist_ok=True)
            
            try:
                shutil.move(os.path.join(source_dir, filename), os.path.join(target_dir, filename))
                print(f"Moved '{filename}' to '{destination_folder}'")
            except shutil.Error as e:
                print(f"Could not move '{filename}': {e}")
            except Exception as e:
                print(f"An unexpected error occurred while moving '{filename}': {e}")

    print("File organization complete.")

if __name__ == "__main__":
    # Example usage: Organize files in the current directory
    # You can change '.' to any other directory path you want to organize
    organize_files('.')


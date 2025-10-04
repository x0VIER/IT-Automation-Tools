#!/usr/bin/env python3

import shutil
import os
import datetime

def create_backup(source_dir, destination_dir):
    """Creates a timestamped backup of the source directory in the destination directory."""
    if not os.path.isdir(source_dir):
        print(f"Error: Source directory '{source_dir}' does not exist.")
        return

    if not os.path.exists(destination_dir):
        os.makedirs(destination_dir)

    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_name = os.path.basename(source_dir) + f"_backup_{timestamp}"
    backup_path = os.path.join(destination_dir, backup_name)

    print(f"Starting backup of '{source_dir}' to '{backup_path}'...")
    try:
        shutil.copytree(source_dir, backup_path)
        print("Backup completed successfully!")
    except shutil.Error as e:
        print(f"Backup failed: {e}")
    except Exception as e:
        print(f"An unexpected error occurred during backup: {e}")

if __name__ == "__main__":
    # Example Usage:
    # To back up a folder named 'my_documents' in the current directory
    # to a 'backups' folder in the current directory:
    
    # Create a dummy source directory and file for testing
    # os.makedirs('my_documents', exist_ok=True)
    # with open('my_documents/test_file.txt', 'w') as f:
    #     f.write('This is a test file.')

    # source = 'my_documents'
    # destination = 'backups'
    # create_backup(source, destination)

    print("Please specify the source and destination directories for the backup.")
    source_input = input("Enter the source directory path: ")
    destination_input = input("Enter the destination directory path: ")
    
    create_backup(source_input, destination_input)


#!/usr/bin/env python3

import os
import shutil
import platform
import logging

# Configure logging
logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")


def clean_windows_temp():
    """Cleans temporary files on Windows."""
    temp_dirs = [
        os.path.join(os.environ.get("TEMP", "")), # User temp
        os.path.join(os.environ.get("WINDIR", ""), "Temp") # System temp
    ]
    
    logging.info("Cleaning Windows temporary files...")
    for temp_dir in temp_dirs:
        if os.path.exists(temp_dir):
            for item in os.listdir(temp_dir):
                item_path = os.path.join(temp_dir, item)
                try:
                    if os.path.isfile(item_path) or os.path.islink(item_path):
                        os.remove(item_path)
                        logging.info(f"Removed file: {item_path}")
                    elif os.path.isdir(item_path):
                        shutil.rmtree(item_path)
                        logging.info(f"Removed directory: {item_path}")
                except Exception as e:
                    logging.info(f"Could not remove {item_path}: {e}")
        else:
            logging.info(f"Temporary directory not found: {temp_dir}")

def clean_linux_temp():
    """Cleans temporary files on Linux."""
    temp_dirs = [
        "/tmp",
        "/var/tmp"
    ]
    
    logging.info("Cleaning Linux temporary files...")
    for temp_dir in temp_dirs:
        if os.path.exists(temp_dir):
            for item in os.listdir(temp_dir):
                item_path = os.path.join(temp_dir, item)
                # Avoid deleting critical system files/directories
                if not item.startswith(".") and item not in ["lost+found"]:
                    try:
                        if os.path.isfile(item_path) or os.path.islink(item_path):
                            os.remove(item_path)
                            logging.info(f"Removed file: {item_path}")
                        elif os.path.isdir(item_path):
                            shutil.rmtree(item_path)
                            logging.info(f"Removed directory: {item_path}")
                    except Exception as e:
                        logging.info(f"Could not remove {item_path}: {e}")
        else:
            logging.info(f"Temporary directory not found: {temp_dir}")

def clean_recycle_bin():
    """Attempts to clean the recycle bin (platform-specific)."""
    if platform.system() == "Windows":
        logging.info("To empty the Recycle Bin on Windows, you typically need to do it manually or use a third-party tool.")
        logging.info("This script does not directly empty the Recycle Bin due to OS-level complexities.")
    elif platform.system() == "Linux":
        logging.info("On Linux, 'Recycle Bin' functionality is often managed by desktop environments (e.g., ~/.local/share/Trash).")
        logging.info("This script does not directly empty the Linux trash due to varying implementations.")
    else:
        logging.info(f"Recycle Bin cleaning not supported for {platform.system()} automatically by this script.")

def main():
    logging.info("Starting system cleanup...")
    
    os_name = platform.system()
    if os_name == "Windows":
        clean_windows_temp()
    elif os_name == "Linux":
        clean_linux_temp()
    else:
        logging.info(f"Operating system {os_name} not explicitly supported for temp file cleaning.")

    clean_recycle_bin()
    logging.info("System cleanup complete.")

if __name__ == "__main__":
    main()


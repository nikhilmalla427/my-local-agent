#!/usr/bin/env python3
"""
organizer.py - Sorts files in a folder by their extension

This script traverses a directory and sorts all files based on their file extensions.
Files are organized into subfolders named after their extensions (e.g., "txt", "md").
"""

import os


def sort_files_by_extension(root_folder):
    """
    Sort files in the specified folder by their extension.
    
    Args:
        root_folder: Path to the root folder containing files to be organized
    
    Returns:
        Dictionary mapping extension folders to lists of file paths
    """
    # Create a dictionary to hold files grouped by extension
    files_by_extension = {}
    
    # Get all files in the root folder (not recursively)
    for filename in os.listdir(root_folder):
        filepath = os.path.join(root_folder, filename)
        
        # Skip if it's not a file (skip directories)
        if os.path.isfile(filepath):
            _, ext = os.path.splitext(filename)
            ext = ext.lower()  # Normalize to lowercase
            
            # If extension folder doesn't exist, create it
            if ext not in files_by_extension:
                files_by_extension[ext] = []
            
            files_by_extension[ext].append(filepath)
    
    return files_by_extension


def organize_folder(root_folder):
    """
    Organize all files in the folder by creating extension subfolders.
    
    Args:
        root_folder: Path to the root folder to be organized
    
    Returns:
        Dictionary mapping extension folders to lists of file paths
    """
    # Get files grouped by extension
    files_by_extension = sort_files_by_extension(root_folder)
    
    # Create subfolders for each extension and move files there
    for ext, filepaths in files_by_extension.items():
        # Skip empty extensions (e.g., .)
        if not ext or ext == '.':
            continue
        
        # Define the folder name based on extension
        folder_name = f"{ext.lstrip('.').lower()}"
        target_folder = os.path.join(root_folder, folder_name)
        
        # Create the folder if it doesn't exist
        os.makedirs(target_folder, exist_ok=True)
        
        # Move files to their respective folders
        for filepath in filepaths:
            filename = os.path.basename(filepath)
            new_filepath = os.path.join(target_folder, filename)
            
            try:
                # Only move if file is not already in the target folder
                if not os.path.exists(new_filepath):
                    os.rename(filepath, new_filepath)
                    print(f"Moved: {filename} -> {folder_name}/")
            except OSError as e:
                print(f"Error moving {filename}: {e}")
    
    return files_by_extension


def main():
    """Main function to run the organizer."""
    # Default folder to organize (can be overridden via command line argument)
    root_folder = '.'  # Current directory
    
    # Check for command line arguments
    import sys
    if len(sys.argv) > 1:
        root_folder = sys.argv[1]
    
    print(f"Organizing files in: {root_folder}")
    print("-" * 50)
    
    # Run the organizer
    files_by_extension = organize_folder(root_folder)
    
    # Print summary
    print("-" * 50)
    print("Organization complete!")
    print(f"\nFiles organized by extension:")
    for ext, filepaths in sorted(files_by_extension.items()):
        count = len(filepaths)
        folder_name = f"{ext.lstrip('.').lower()}" if ext else "(no extension)"
        print(f"  {folder_name}/: {count} file(s)")


if __name__ == '__main__':
    main()
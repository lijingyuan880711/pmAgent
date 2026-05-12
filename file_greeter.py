import os
from pathlib import Path

def greet_files(folder_path="."):
    """
    Read files from a folder and say "hello" to each file.
    
    Args:
        folder_path (str): Path to the folder to read files from. Defaults to current directory.
    """
    try:
        # Convert to Path object for easier handling
        folder = Path(folder_path)
        
        # Check if folder exists
        if not folder.exists():
            print(f"Error: Folder '{folder_path}' does not exist.")
            return
        
        if not folder.is_dir():
            print(f"Error: '{folder_path}' is not a directory.")
            return
        
        # Get all files in the folder
        files = [f for f in folder.iterdir() if f.is_file()]
        
        if not files:
            print(f"No files found in '{folder_path}'")
            return
        
        print(f"Found {len(files)} file(s) in '{folder_path}':\n")
        
        # Say hello to each file
        for file in sorted(files):
            print(f"Hello {file.name}!")
    
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    # Example usage: greet files in current directory
    # You can modify the folder_path parameter to specify a different folder
    greet_files(".")

"""
A simple script to help me organize the files in the download folder on my local
computer using the in-built pathlib module
"""
from pathlib import Path
import shutil
# define the file types and their corresponding extensions
file_types = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".tiff"],
    "Documents": [".pdf", ".docx", ".txt", ".xlsx", ".pptx"],
    "Audio": [".mp3", ".wav", ".flac", ".aac"],
    "Videos": [".mp4", ".avi", ".mov", ".mkv"],
    "Archives": [".zip", ".rar", ".tar", ".gz"],
    "Scripts": [".py", ".js", ".html", ".css"],
    "Executables": [".exe", ".bat", ".sh"],
    "Others": []}

files = []
# define the destination folder for organized files
my_destination = Path.home() / "Downloads"

# validate the destination folder and handle exceptions
try:
    if not my_destination.exists():
        raise FileNotFoundError(f"Folder not found: {my_destination}")

    for file in my_destination.iterdir():
        try:
            if file.is_file():
                files.append(file)
        except OSError as e:
            print(f"Could not inspect '{file}': {e}")

except FileNotFoundError as e:
    print(f"Error: {e}")
except PermissionError:
    print(f"You do not have permission to access {my_destination}")
except OSError as e:
    print(f"Something went wrong while reading the folder: {e}")

print(f"Found {len(files)} files")

def organize_files(files_moved, categories, destination):
    """
    Organizes files in the specified destination folder based on their file types.
    """
    for file in files_moved:
        try:
            # Get the file extension
            file_extension = file.suffix.lower()
            file_moved = False
            for folder_name, extensions in categories.items():
                if file_extension in extensions:
                    key_folder = destination / folder_name
                    key_folder.mkdir(exist_ok=True)  # Create the category folder if it doesn't exist 
                    # M
                    counter = 1
                    main_file = key_folder / file.name
                    while main_file.exists():
                        # If a duplicate is found, rename the file by appending a counter
                        new_name = f"{file.stem} ({counter}){file.suffix}"
                        main_file = key_folder / new_name
                        counter += 1
                    shutil.move(str(file), str(main_file))
                    file_moved = True
                    # break out of the loop once the file has been moved to 
                    # avoid unnecessary checks
                    break
            if not file_moved:
                others_folder = destination / "Others"
                others_folder.mkdir(exist_ok=True)
                counter = 1
                duplicate_other_file = others_folder / file.name
                while duplicate_other_file.exists():
                    new_name = f"{file.stem} ({counter}){file.suffix}"
                    duplicate_other_file = others_folder / new_name
                    counter += 1
                shutil.move(str(file), str(duplicate_other_file))
        except Exception as e:
            print(f"Could not move '{file}': {e}")
if files:
    organize_files(files, file_types, my_destination)
    print("Files organized successfully.")

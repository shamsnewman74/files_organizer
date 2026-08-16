from pathlib import Path

files = []
folders = []
my_destination = Path("C:/Users/USER/Downloads")
for file in my_destination.iterdir():
    if file.is_file():
        files.append(file)
    elif file.is_dir():
        folders.append(file)
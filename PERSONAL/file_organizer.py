from pathlib import Path

file_types = {
    "documents": [".pdf", ".docx", ".txt", ".xlsx"],
    "images": [".jpg", ".jpeg", ".png", ".gif"],
    "videos": [".mp4", ".avi", ".mov"],
    "music": [".mp3", ".wav", ".flac"],
    "archives": [".zip", ".rar", ".tar", ".gz"],
    "scripts": [".py", ".js", ".html", ".css"],
    "executables": [".exe", ".bat", ".sh"],
    "others": []}



separate_files = {separate : [extentions] for separate, extentions in file_types.items()}
print(separate_files["documents"])


files = []
folders = []
my_destination = Path("C:/Users/USER/Downloads")
for file in my_destination.iterdir():
    if file.is_file():
        files.append(file)
    elif file.is_dir():
        folders.append(file)


files = []
folders = []
for file in my_destination.iterdir():
    if file.is_file():
        if file.suffix in separate_files["documents"]:
            separate_files.append(file)
    print(separate_files["documents"])

# print("Documents:", documents)
# print("Images:", images)
# print("Videos:", videos)
# print("Music:", music)
# print("Archives:", archives)
# print("Scripts:", scripts)
# print("Executables:", executables)
# print("Others:", others)
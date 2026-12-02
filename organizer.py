from pathlib import Path
import shutil  # The toolbox for moving files

# The Extension-to-Category Dictionary (Our Filing Cabinet!)
EXTENSION_MAP = {
    ".pdf": "Documents",
    ".txt": "Documents",
    ".docx": "Documents",
    ".csv": "Spreadsheets",
    ".xlsx": "Spreadsheets",
    ".jpg": "Images",
    ".jpeg": "Images",
    ".png": "Images",
    ".py": "Python",
    ".pptx": "Presentations"
}

def organize_files(folder_path):
    directory = Path(folder_path)
    
    # Safety Check: Does this folder actually exist?
    if not directory.exists():
        print(f"Error: The folder '{folder_path}' does not exist!")
        return
    
    print(f"Organizing files in: {directory.resolve()}\n")
    
    # Track how many files we move!
    moved_count = 0
    
    for file in directory.iterdir():
        if file.is_file():
            ext = file.suffix.lower()
            
            # Look up the extension in our dictionary, default to "Other" if not found!
            category = EXTENSION_MAP.get(ext, "Other")
            
            # Build the path for the category folder (e.g., test_files/Images)
            category_folder = directory / category
            category_folder.mkdir(exist_ok=True)
            
            # Build the final destination path for the file (e.g., test_files/Images/sample.png)
            target_path = category_folder / file.name
            
            # SAFETY CHECK: Never overwrite an existing file!
            if target_path.exists():
                print(f"⚠️ Skipped '{file.name}': File already exists in '{category}' folder.")
            else:
                # Bulletproof Move with Try/Except!
                try:
                    shutil.move(str(file), str(target_path))
                    print(f"Moved: '{file.name}' ➔ '{category}/'")
                    moved_count += 1
                except Exception as e:
                    print(f"❌ Error moving '{file.name}': {e}")
                    
    print(f"\n✨ Success! Organized {moved_count} file(s).")

if __name__ == "__main__":
    organize_files("test_files")

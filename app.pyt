import os
import shutil

# --- CONFIGURATION ---
# Replace this with the folder you want to organize
target_folder = "D:\DOWNLOADS"
# ---------------------

# Dictionary to map extensions to folder names
file_types = {
    "Images": [".png", ".jpg", ".jpeg", ".gif", ".bmp"],
    "Documents": [".pdf", ".docx", ".txt", ".xlsx", ".pptx"],
    "Archives": [".zip", ".rar", ".7z"],
    "Code": [".py", ".html", ".css", ".js"],
    "Videos": [".mp4", ".mkv", ".avi"]
}

def organize_folder(path):
    # Change to target directory
    os.chdir(path)
    
    # Iterate through all files in the folder
    for file in os.listdir():
        # Skip directories
        if os.path.isdir(file):
            continue
        
        # Get extension
        _, ext = os.path.splitext(file)
        ext = ext.lower()
        
        # Move file based on extension
        moved = False
        for folder_name, extensions in file_types.items():
            if ext in extensions:
                if not os.path.exists(folder_name):
                    os.mkdir(folder_name)
                shutil.move(file, os.path.join(folder_name, file))
                print(f"Moved {file} to {folder_name}/")
                moved = True
                break
        
        # Move unknown file types to 'Others'
        if not moved:
            if not os.path.exists("Others"):
                os.mkdir("Others")
            shutil.move(file, os.path.join("Others", file))
            print(f"Moved {file} to Others/")

if __name__ == "__main__":
    organize_folder(target_folder)
    print("Organization complete!")

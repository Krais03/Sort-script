import os
import shutil
from tkinter import filedialog
print("Enter the path to folder")
folder = ''
while folder == '':
    folder = filedialog.askdirectory()
    print(folder)
    subfolders = os.listdir(folder)
    for subfolder in subfolders:
        print(subfolder)
        exc = os.path.splitext(subfolder)[1]
        if exc == '':
            subfolder_path = os.path.join(folder, subfolder)
            for file in os.listdir(subfolder_path):
              shutil.move(os.path.join(subfolder_path,file), folder)

import os
import shutil
from tkinter import filedialog
print("Enter the path to folder")
folder = ''
while folder == '':
    folder = filedialog.askdirectory()
    print(folder)
sort_map = {
    '.jpg':'Images',
    '.png':'Images',
    '.jpeg':'Images',
    '.bmp':'Images',
    '.gif':'Images',
    '.tif':'Images',
    '.tiff':'Images',
    '.svg':'Images',
    '.webp':'Images',
    '.doc':'Documents',
    '.pdf':'Documents',
    '.docx':'Documents',
    '.txt':'Documents',
    '.xml':'Documents',
    '.ppt':'Documents',
    '.pptx':'Documents',
    'xlsx':'Documents',
    '.mp4':'Videos',
    '.mov':'Videos',
    '.wmv':'Videos',
    '.mpg':'Videos',
    '.mpeg':'Videos',
    '.wma':'Videos',
    '.m4v':'Videos',
    '.avi':'Videos',
}
for file in os.listdir(folder):
    f_path = os.path.join(folder, file)
    exc = os.path.splitext(file)[1]
    if exc in sort_map:
        subfolder = os.path.join(folder, sort_map[exc])
        os.makedirs(subfolder, exist_ok=True)
        shutil.move(f_path, os.path.join(subfolder, file))

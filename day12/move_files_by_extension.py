import os
import shutil
folder="../day2"
files=os.listdir(folder)
count=0
for file in files:
    full_path=os.path.join(folder,file)
    if os.path.isfile(full_path):
        name, extension=os.path.splitext(file)
        if extension==".txt":
            target_folder="Text"

        elif extension==".py":
            target_folder="Python"

        elif extension in [".jpg",".png",".jpeg"]:
            target_folder="Image"

        else:
            target_folder="Other"

        destination_folder=os.path.join(folder,target_folder)
        new_full_path=os.path.join(destination_folder,file)
        os.makedirs(destination_folder,exist_ok=True)
        shutil.move(full_path,new_full_path)
        count+=1
print(f"Moved {count} files successfully")


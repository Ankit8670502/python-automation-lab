import os
folder="../day2"
files = os.listdir(folder)
count=1
for file in files:
    full_path=os.path.join(folder,file)
    if os.path.isfile(full_path):
        name,extension=os.path.splitext(file)
        new_name=f"{count}{extension}"
        new_full_path=os.path.join(folder,new_name)
        os.rename(full_path,new_full_path)
        print(f"{file}-->{new_name}")
        count+=1
    else:
        print("Folder",file)
print("Renaming Complete")
import os
import shutil
from datetime import datetime

def organize_folder(folder):
    files = os.listdir(folder)
    count = 0

    for file in files:
        full_path = os.path.join(folder, file)

        if os.path.isfile(full_path):
            name, extension = os.path.splitext(file)
            extension = extension.lower()

            if extension == "":
                new_folder_name = "No_Extension"
            else:
                new_folder_name = extension[1:]

            destination_folder = os.path.join(folder, new_folder_name)
            os.makedirs(destination_folder, exist_ok=True)

            new_full_path = os.path.join(destination_folder, file)
            shutil.move(full_path, new_full_path)

            count += 1

    with open("organizer_log.txt", "a") as log:
        log.write(f"{datetime.now()} - {count} files moved\n")




if __name__ == "__main__":
    print("Starting organizer...")
    folder = r"C:\Users\ANKIT SINGH\Videos\Test"
    organize_folder(folder)

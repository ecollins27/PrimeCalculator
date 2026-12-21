import os
import shutil

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CHUNK_SIZE = 250000

print("Getting files . . .")
files = os.listdir(f"{BASE_DIR}/database")
for i, file in enumerate(files):
    if not "-" in file and not file.startswith("dir"):
        dir_name = f"dir{int(file) // CHUNK_SIZE}"
        if not os.path.exists(f"{BASE_DIR}/database/{dir_name}"):
            print(f"Created directory {dir_name}")
            os.mkdir(f"{BASE_DIR}/database/{dir_name}")
        shutil.move(f"{BASE_DIR}/database/{file}", f"{BASE_DIR}/database/{dir_name}/{file}")
    print(f"\r{100 * (i + 1) / len(files)}", end='')

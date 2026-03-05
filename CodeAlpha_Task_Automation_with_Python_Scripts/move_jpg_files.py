import os
import shutil

def unique_destination_path(dest_folder, filename):
    name, ext = os.path.splitext(filename)
    counter = 1
    new_name = filename
    dest_path = os.path.join(dest_folder, new_name)

    while os.path.exists(dest_path):
        new_name = f"{name}({counter}){ext}"
        dest_path = os.path.join(dest_folder, new_name)
        counter += 1

    return dest_path

source_folder = input("Enter source folder path: ").strip().strip('"')
destination_folder = input("Enter destination folder path: ").strip().strip('"')

if not os.path.isdir(source_folder):
    print("Source folder does not exist or is not a folder.")
    raise SystemExit

os.makedirs(destination_folder, exist_ok=True)

moved = 0
skipped = 0
errors = 0

for filename in os.listdir(source_folder):
    source_path = os.path.join(source_folder, filename)

    if not os.path.isfile(source_path):
        skipped += 1
        continue

    lower = filename.lower()
    if not (lower.endswith(".jpg") or lower.endswith(".jpeg")):
        skipped += 1
        continue

    try:
        dest_path = unique_destination_path(destination_folder, filename)
        shutil.move(source_path, dest_path)
        moved += 1
        print("Moved:", filename)
    except Exception as e:
        errors += 1
        print("Failed to move:", filename, "| Reason:", e)

print("\nSummary")
print("Moved files:", moved)
print("Skipped items:", skipped)
print("Errors:", errors)
print("Done.")
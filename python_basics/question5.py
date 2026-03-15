import os
import hashlib
import shutil

def calculate_checksum(file_path):
    hasher = hashlib.sha256()

    try:
        with open(file_path, "rb") as f:
            while chunk := f.read(4096):
                hasher.update(chunk)

        return hasher.hexdigest()

    except Exception as e:
        print(f"Error reading {file_path}: {e}")
        return None

def find_duplicates(directory):

    hashes = {}
    duplicates = []

    for root, dirs, files in os.walk(directory):

        for file in files:
            path = os.path.join(root, file)

            checksum = calculate_checksum(path)

            if checksum:
                if checksum in hashes:
                    duplicates.append((path, hashes[checksum]))
                else:
                    hashes[checksum] = path

    return duplicates

def handle_duplicates(duplicates):

    if not duplicates:
        print("No duplicate files found.")
        return

    print("\nDuplicate files found:\n")

    for i, (dup, original) in enumerate(duplicates):
        print(f"{i}. Duplicate: {dup}")
        print(f"   Original : {original}\n")

    choice = input("Delete duplicates (d), Move duplicates (m), or Skip (s)? ").lower()

    if choice == "d":
        for dup, _ in duplicates:
            try:
                os.remove(dup)
                print(f"Deleted {dup}")
            except Exception as e:
                print(f"Error deleting {dup}: {e}")

    elif choice == "m":

        destination = input("Enter destination folder: ")

        os.makedirs(destination, exist_ok=True)

        for dup, _ in duplicates:
            try:
                shutil.move(dup, destination)
                print(f"Moved {dup} → {destination}")
            except Exception as e:
                print(f"Error moving {dup}: {e}")

    else:
        print("No changes made.")

directory = input("Enter directory to scan: ")

duplicates = find_duplicates(directory)

handle_duplicates(duplicates)
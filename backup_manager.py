"""A command-line backup manager for timestamped file and directory backups."""

import shutil
from pathlib import Path
from datetime import datetime


# get source/destination paths from the user
def get_paths():
    source_input = input("Enter the source file or directory path: ").strip()
    destination_input = input("Enter the destination directory path: ").strip()

    if not source_input or not destination_input:
        print("Error: Source and destination paths are required.")
        raise SystemExit(1)

    source = Path(source_input)
    destination = Path(destination_input)
    return source, destination


# validate the source and destination paths
def validate_paths(source, destination):
    if not source.exists():
        print("Error: Source file/path does not exist.")
        raise SystemExit(1)

    if destination.exists() and not destination.is_dir():
        print("Error: Destination exists but is not a directory.")
        raise SystemExit(1)

    if source.is_dir() and destination.resolve().is_relative_to(source.resolve()):
        print("Error: Destination cannot be inside the source directory.")
        raise SystemExit(1)


# create the backup path with timestamp
def create_backup_path(source, destination):
    timestamp = datetime.now().strftime("%Y-%m-%d_%H:%M:%S")  # timestamp handling
    # naming the backup based on file or directory
    if source.is_file():
        backup_name = f"{source.stem}_{timestamp}{source.suffix}"
    elif source.is_dir():
        backup_name = f"{source.name}_{timestamp}"
    else:
        print("Error: Source is neither a file nor a directory.")
        raise SystemExit(1)
    return destination / backup_name


# perform the backup operation
def perform_backup(source, destination, backup_path):
    if backup_path.exists():
        print(f"Error: Backup named '{backup_path.name}' already exists.")
        raise SystemExit(1)

    try:
        if not destination.exists():
            destination.mkdir(parents=True)  # creates the whole directory chain if none exists => [parents=True]
            print("Destination directory created.")
        if source.is_file():
            shutil.copy2(source, backup_path)
        else:
            shutil.copytree(source, backup_path)
    except PermissionError:
        print("Error: Permission denied while creating the backup.")
        raise SystemExit(1)
    except OSError as error:
        print(f"Error: Backup failed: {error}")
        raise SystemExit(1)


# display success msg 
def display_success(backup_path):
    print("==========================================")
    print("Backup completed successfully!")
    print(f"Backup saved to: {backup_path.resolve()}")


# main coordinator function 
def main():
    print("===== Backup Manager =====")  # start of the program
    source, destination = get_paths()

    print()
    print("Validating paths...")
    print("==========================================")

    validate_paths(source, destination) 
    print("Source and destination are valid.")
    print("Proceeding with backup... \n")

    backup_path = create_backup_path(source, destination)  
    perform_backup(source, destination, backup_path)  
    display_success(backup_path)


if __name__ == "__main__":
    main()


 
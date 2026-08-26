# Backup Manager

A simple command-line backup manager written in Python. It creates timestamped backups of individual files or complete directories.

## Features

* Backs up files and directories
* Creates unique backup names using timestamps
* Preserves file metadata where possible
* Creates missing destination directories
* Validates source and destination paths
* Prevents a directory from being backed up inside itself
* Prevents accidental overwriting
* Handles permission and filesystem errors

## Requirements

* Python 3.9 or newer
* Linux or macOS
* No external packages required

## Usage

Clone the repository or download `backup_manager.py`, then run:

```bash
python backup_manager.py
```

Enter the source and destination paths when prompted:

```text
===== Backup Manager =====
Enter the source file or directory path: /home/user/Documents
Enter the destination directory path: /home/user/Backups
```

Example result:

```text
Backup completed successfully!
Backup saved to: /home/user/Backups/Documents_2026-08-26_10:30:45
```

## How It Works

1. Receives the source and destination paths.
2. Validates that the paths are suitable for backup.
3. Generates a unique timestamped backup name.
4. Copies the file or complete directory.
5. Displays the location of the created backup.

Files are copied using `shutil.copy2()`, while directories are copied recursively using `shutil.copytree()`.

## Project Structure

```text
backup-manager/
├── backup_manager.py
└── README.md
```

## Limitations

* The program currently uses interactive input rather than command-line arguments.
* It creates full backups rather than incremental backups.
* Restore and backup-history features are not currently included.

# File Backup Logger

## Description

File Backup Logger is a Python application that creates backups of selected folders.

The project was developed using Object-Oriented Programming (OOP) and includes a graphical user interface built with Tkinter. It supports normal folder backups and compressed ZIP backups.

## Features

- Select a source folder
- Select a destination folder
- Create a backup with a timestamp
- Create a normal folder backup
- Create a ZIP backup
- Count backed-up files
- Log backup status in a `.log` file
- Handle errors such as missing folders
- Graphical interface with Tkinter
- JSON configuration file

## Technologies Used

- Python
- Tkinter
- pathlib
- shutil
- zipfile
- json
- logging
- datetime

## Project Structure

```text
File-Backup-Logger/
│
├── main.py
├── backup.py
├── config.py
├── config.json
├── logger_config.py
├── gui.py
├── backup.log
└── README.md
```

## Example

### Source Folder

```text
ImportantFiles/
├── document.pdf
├── photo.jpg
└── notes.txt
```

### Normal Backup Result

```text
Backups/
└── backup_2026-06-12_18-30-15/
├── document.pdf
├── photo.jpg
└── notes.txt
```

### ZIP Backup Result

```text
Backups/
└── backup_2026-06-12_18-30-15.zip
```

## How to Run

1. Open the project in VS Code.
2. Run:

```bash
python main.py
```

3. Select a source folder.
4. Select a destination folder.
5. Choose either **Normal Backup** or **ZIP Backup**.
6. Click **Start Backup**.
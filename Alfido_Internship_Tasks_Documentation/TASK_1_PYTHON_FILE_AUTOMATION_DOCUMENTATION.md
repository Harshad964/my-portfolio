# ALFIDO TECH INTERNSHIP - TASK 1 SUBMISSION REPORT
## Topic: Python File Handling, Automation Logic, and Exception Handling

---

### 👨‍💻 Student Information
- **Student Name:** Harshad Shashikant Ayatode
- **College:** SVERI's College of Engineering, Pandharpur
- **Degree:** B.Tech in Computer Science & Engineering (Class of 2027)
- **Role:** Python / Software Developer Intern
- **GitHub Profile:** [https://github.com/Harshad964](https://github.com/Harshad964)
- **Task GitHub Repository Link:** [https://github.com/Harshad964/my-portfolio/tree/main/python-file-automation-project](https://github.com/Harshad964/my-portfolio/tree/main/python-file-automation-project)

---

### 1. Objective & Requirements
- Understand Python file handling (reading/writing `.txt` and `.csv` files).
- Automate file operations (renaming, organizing by extension, and safe deletion).
- Apply robust exception handling (`try-except-else-finally`) to prevent crashes.
- Document code logic thoroughly with comments and execution logs.

---

### 2. Architecture & Implementation Highlights
1. **Safe File Handling:** Uses Python context manager (`with open(...)`) for automatic resource management.
2. **Tabular CSV Processing:** Leverages `csv.writer` and `csv.DictReader` for row parsing and metric extraction.
3. **Automated Batch Renaming:** Prepends timestamped tracking strings (`AUTO_PROCESSED_YYYYMMDD_HHMMSS_<filename>`) via `os.rename()`.
4. **Automated Extension Sorter:** Scans files and moves them into dedicated subdirectories (`archive/txt/`, `archive/csv/`) using `shutil.move()`.
5. **Defensive Error Handling:** Protects against `FileNotFoundError`, `PermissionError`, and `OSError` with detailed logging to `automation.log`.

---

### 3. Core Source Code Snippet (`file_automation.py`)

```python
import os
import shutil
import csv
import logging
from datetime import datetime

def automate_move_by_extension(source_dir: str, target_base_dir: str):
    """Sorts and moves files into categorized subfolders based on extension."""
    try:
        if not os.path.exists(source_dir):
            raise FileNotFoundError(f"Source folder not found: {source_dir}")

        for item in os.listdir(source_dir):
            item_path = os.path.join(source_dir, item)
            if os.path.isfile(item_path):
                _, ext = os.path.splitext(item)
                ext_name = ext.replace(".", "").lower() if ext else "misc"
                target_folder = os.path.join(target_base_dir, ext_name)
                os.makedirs(target_folder, exist_ok=True)
                shutil.move(item_path, os.path.join(target_folder, item))
                logging.info(f"Moved: '{item}' -> '{target_folder}/'")
    except Exception as err:
        logging.error(f"File sorting workflow error: {err}")
```

---

### 4. Verified Execution Output & Screenshots

```text
======================================================================
  PYTHON FILE HANDLING & AUTOMATION ENGINE
  Developer: Harshad Ayatode
======================================================================

--- [Content of system_report.txt] ---
Server Health Check Report
Timestamp: 2026-11-27 09:36:08
Status: Healthy
Memory Usage: 42%
Automated file handling workflow initiated successfully.
--------------------------------------------------

--- [Parsed CSV Data Summary] ---
ID: 101 | Name: Harshad Ayatode    | Dept: Software Engineering | Score: 95.5
ID: 102 | Name: Alex Rivera        | Dept: DevOps & Cloud       | Score: 88.0
ID: 103 | Name: Priya Sharma       | Dept: Data Science         | Score: 92.3
ID: 104 | Name: John Doe           | Dept: Quality Assurance    | Score: 79.8
--------------------------------------------------

--- [Automated File Renaming & Moving Logs] ---
[INFO] Renamed: 'employees.csv' -> 'AUTO_PROCESSED_20261127_093608_employees.csv'
[INFO] Renamed: 'system_report.txt' -> 'AUTO_PROCESSED_20261127_093608_system_report.txt'
[INFO] Moved: 'AUTO_PROCESSED_..._employees.csv' -> 'archive/csv/'
[INFO] Moved: 'AUTO_PROCESSED_..._system_report.txt' -> 'archive/txt/'
[INFO] Successfully deleted: archive/txt/trash_file.txt

--- [Testing Exception Handling on Missing File] ---
[WARNING] File not found for deletion: Cannot delete non-existent file: .../archive/ghost_file.txt
[INFO] Deletion attempt finished for: ghost_file.txt

======================================================================
  ALL AUTOMATION TASKS COMPLETED SUCCESSFULLY
  Activity log saved to: automation.log
======================================================================
```

---

### 5. Task Submission Links
- **Task GitHub URL:** [https://github.com/Harshad964/my-portfolio/tree/main/python-file-automation-project](https://github.com/Harshad964/my-portfolio/tree/main/python-file-automation-project)
- **Direct Script Link:** [https://github.com/Harshad964/my-portfolio/blob/main/python-file-automation-project/file_automation.py](https://github.com/Harshad964/my-portfolio/blob/main/python-file-automation-project/file_automation.py)

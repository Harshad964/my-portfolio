# Python File Handling, Automation, and Exception Handling Project

**Author:** Harshad Ayatode  
**Role:** Aspiring Software Developer  
**GitHub:** [https://github.com/Harshad964](https://github.com/Harshad964)

---

## 📌 Project Overview
This project is an industry-grade demonstration of **Python File Handling, Automation Logic, and Exception Handling**. It simulates an automated data ingestion and file archival system commonly used in backend engineering, data pipelines, and DevOps task automation.

---

## 🚀 Key Features Implemented

### 1. File Handling (TXT & CSV)
- **Text Files:** Context-managed safe read/write operations (`with open(..., mode='r'/'w')`).
- **CSV Files:** Writing structured tabular records with `csv.writer` and safe dictionary-based parsing with `csv.DictReader`.
- Automatic type casting and error handling for malformed data.

### 2. Automation Logic
- **Directory Initialization:** Automated generation of `workspace` and `archive` folders.
- **Batch Renaming:** Inspects files and renames them dynamically with timestamped tracking prefixes (`AUTO_PROCESSED_YYYYMMDD_HHMMSS_<filename>`).
- **Extension-Based Categorization & Moving:** Analyzes file types and moves them into dedicated subfolders (`archive/txt/`, `archive/csv/`) using `shutil.move`.
- **Safe File Deletion:** Programmatic deletion with existence verification using `os.remove`.

### 3. Comprehensive Exception Handling
- `try-except-else-finally` architecture across all operations.
- Specific handling for:
  - `FileNotFoundError`
  - `PermissionError`
  - `OSError`
  - `UnicodeDecodeError`
  - `ValueError` / `TypeError`
- Integrated logging (`logging.FileHandler` & `logging.StreamHandler`) that generates `automation.log` for audit trails.

---

## 📂 Project Directory Structure

```
python-file-automation-project/
├── file_automation.py       # Main Python script with detailed comments
├── automation.log           # Real-time activity log file
├── README.md                # Project documentation and guide
├── workspace/               # Staging workspace directory
└── archive/                 # Automated target archive directory
    ├── csv/
    └── txt/
```

---

## 💻 How to Run the Script

1. **Clone or Download the Repository:**
   ```bash
   git clone https://github.com/Harshad964/python-file-automation-project.git
   cd python-file-automation-project
   ```

2. **Run the Script:**
   ```bash
   python file_automation.py
   ```

3. **Check the Output:**
   - Console displays step-by-step progress, read contents, and parsed CSV tables.
   - Look at `automation.log` for timestamped execution records.

---

## 📸 Sample Input & Output Verification

### Console Output
```text
======================================================================
  PYTHON FILE HANDLING & AUTOMATION ENGINE
  Developer: Harshad Ayatode
======================================================================

--- [Content of system_report.txt] ---
Server Health Check Report
Timestamp: 2026-11-27 09:36:08.403344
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

--- [Testing Exception Handling on Missing File] ---
2026-11-27 09:36:08,418 [WARNING] File not found for deletion: Cannot delete non-existent file: .../archive/ghost_file.txt
2026-11-27 09:36:08,419 [INFO] Deletion attempt finished for: ghost_file.txt

======================================================================
  ALL AUTOMATION TASKS COMPLETED SUCCESSFULLY
  Activity log saved to: automation.log
======================================================================
```

### Automation Log File (`automation.log`)
```log
2026-11-27 09:36:08,402 [INFO] Directory ready: .../workspace
2026-11-27 09:36:08,403 [INFO] Directory ready: .../archive
2026-11-27 09:36:08,403 [INFO] Creating sample text file: .../workspace/system_report.txt
2026-11-27 09:36:08,404 [INFO] Text file written successfully.
2026-11-27 09:36:08,404 [INFO] Creating sample CSV file: .../workspace/employees.csv
2026-11-27 09:36:08,407 [INFO] CSV records written successfully.
2026-11-27 09:36:08,410 [INFO] Renamed: 'employees.csv' -> 'AUTO_PROCESSED_20261127_093608_employees.csv'
2026-11-27 09:36:08,411 [INFO] Renamed: 'system_report.txt' -> 'AUTO_PROCESSED_20261127_093608_system_report.txt'
2026-11-27 09:36:08,412 [INFO] Moved: 'AUTO_PROCESSED_..._employees.csv' -> '.../archive/csv/'
2026-11-27 09:36:08,415 [INFO] Moved: 'AUTO_PROCESSED_..._system_report.txt' -> '.../archive/txt/'
2026-11-27 09:36:08,418 [INFO] Successfully deleted: .../archive/txt/trash_file.txt
```

---

## 🛡️ Exception Handling Explanations

| Exception Caught | Scenario | Resolution Logic |
| :--- | :--- | :--- |
| `FileNotFoundError` | Attempting to read or delete a file that does not exist. | Logs a clear warning without halting the application. |
| `PermissionError` | Restricted directory permissions or file locked by another OS process. | Logs permission denial and skips to the next file. |
| `ValueError` / `TypeError` | Parsing numeric CSV columns containing corrupted/empty string values. | Skips the corrupt row with a warning, keeping other rows intact. |
| `OSError` | Low-level OS filesystem read/write failures. | Handled gracefully and recorded in the audit log. |

---

## 📜 License
This project is open-source and free to use for learning and evaluation.

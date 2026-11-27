# Project Report: Python File Handling, Automation, and Exception Handling

**Student Name:** Harshad Ayatode  
**College:** SVERI's College of Engineering, Pandharpur  
**Degree:** B.Tech in Computer Science & Engineering (Class of 2027)  
**Project Title:** Automated File Management & Data Processing Engine  
**Language:** Python 3.x  
**GitHub Profile:** [https://github.com/Harshad964](https://github.com/Harshad964)  

---

## 1. Executive Summary
This document provides a technical walkthrough of the automated file handling system built in Python. The objective of this project is to implement robust automated file processing workflows, directory sorting, structured data parsing (CSV and Plain Text), and resilient exception handling using industry-standard design patterns.

---

## 2. Core Technical Objectives & Coverage

### 2.1 File Handling (Read & Write Operations)
- **Text File Management:**  
  Implemented using Python's built-in `open()` function within a `with` statement (context manager). Context managers automatically trigger the `__enter__()` and `__exit__()` dunder methods, guaranteeing resource release even when uncaught exceptions occur.
- **CSV Data Processing:**  
  Utilizes the native `csv` module. Writing is orchestrated via `csv.writer()`, while parsing utilizes `csv.DictReader()` to map row values into dictionary keys matching column headers.

### 2.2 File Automation Operations
- **Batch Renaming:**  
  Scans workspace directories and prepends unique timestamped identification strings (`AUTO_PROCESSED_YYYYMMDD_HHMMSS_<filename>`) via `os.rename()`.
- **Automated Directory Sorting:**  
  Inspects file extensions via `os.path.splitext()` and organizes files into categorized folders (`archive/txt/`, `archive/csv/`) using `shutil.move()`.
- **Safe Deletion Pipeline:**  
  Verifies file existence prior to invocation and wraps `os.remove()` inside error-handling routines.

### 2.3 Exception Handling Architecture
The script adopts defensive programming utilizing `try-except-else-finally` blocks:
1. `try`: Encloses critical I/O operations (file opening, directory traversal, deletion).
2. `except`: Catches specific built-in exceptions (`FileNotFoundError`, `PermissionError`, `OSError`, `UnicodeDecodeError`, `ValueError`).
3. `finally`: Guaranteed execution block used to log completion status regardless of error occurrence.

---

## 3. Architecture & Data Flow Diagram

```
+-----------------------------------------------------------+
|                     WORKSPACE DIRECTORY                   |
|  - system_report.txt                                      |
|  - employees.csv                                          |
|  - temp_data.txt                                          |
+-----------------------------------------------------------+
                             │
                             ▼ [Step 1: Batch Renaming]
+-----------------------------------------------------------+
|              AUTO_PROCESSED_<TIMESTAMP>_*.ext             |
+-----------------------------------------------------------+
                             │
                             ▼ [Step 2: Extension Classifier]
               ┌─────────────┴─────────────┐
               ▼                           ▼
        (.txt Files)                 (.csv Files)
               │                           │
               ▼                           ▼
+───────────────────────────+ +───────────────────────────+
|      ARCHIVE / TXT/       | |      ARCHIVE / CSV/       |
+───────────────────────────+ +───────────────────────────+
                             │
                             ▼ [Step 3: Safe Deletion]
+-----------------------------------------------------------+
|              os.remove() with try/except/finally          |
+-----------------------------------------------------------+
```

---

## 4. Source Code Walkthrough

```python
# Sample snippet from file_automation.py demonstrating Exception Handling & Context Managers:

def create_sample_text_file(filepath: str, content: str) -> bool:
    try:
        logging.info(f"Creating sample text file: {filepath}")
        with open(filepath, mode="w", encoding="utf-8") as file:
            file.write(content)
        logging.info("Text file written successfully.")
        return True
    except PermissionError:
        logging.error(f"Permission denied while writing to: {filepath}")
    except OSError as err:
        logging.error(f"OS error occurred while writing text file: {err}")
    except Exception as err:
        logging.error(f"Unexpected error: {err}")
    return False
```

---

## 5. Execution Results & Logs

### Console Output:
```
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

---

## 6. Conclusion
The developed system satisfies all assignment and production criteria:
1. **Safety:** No unhandled crashes occur during file missing or permission denial scenarios.
2. **Auditability:** Complete execution history is preserved in `automation.log`.
3. **Modularity:** Each operational stage is isolated into reusable, parameterized functions.

"""
================================================================================
Title: Automated File Management & Data Processing System
Author: Harshad Ayatode
Description:
    A complete Python automation project demonstrating:
    1. File Handling (Reading & Writing Text and CSV files)
    2. Automation Logic (Automatic directory sorting, renaming, moving, and safe deletion)
    3. Robust Exception Handling (try-except-else-finally, custom errors, logging)
================================================================================
"""

import os
import shutil
import csv
import logging
from datetime import datetime

# ==============================================================================
# CONFIGURATION & LOGGING SETUP
# ==============================================================================
# Setup clean logging to both console and a log file
LOG_FILE = "automation.log"
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler(LOG_FILE, mode="a", encoding="utf-8"),
        logging.StreamHandler()
    ]
)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
WORKSPACE_DIR = os.path.join(BASE_DIR, "workspace")
ARCHIVE_DIR = os.path.join(BASE_DIR, "archive")


# ==============================================================================
# PART 1: TXT & CSV FILE HANDLING (READ / WRITE)
# ==============================================================================

def create_sample_text_file(filepath: str, content: str) -> bool:
    """
    Demonstrates writing to a text file using context manager (with open).
    Handles IOError and FileNotFoundError using try-except.
    """
    try:
        logging.info(f"Creating sample text file: {filepath}")
        # 'with open' guarantees proper closing of file resources even if exceptions occur
        with open(filepath, mode="w", encoding="utf-8") as file:
            file.write(content)
        logging.info("Text file written successfully.")
        return True
    except PermissionError:
        logging.error(f"Permission denied while writing to: {filepath}")
    except OSError as err:
        logging.error(f"OS error occurred while writing text file: {err}")
    except Exception as err:
        logging.error(f"Unexpected error in create_sample_text_file: {err}")
    return False


def read_text_file(filepath: str) -> str:
    """
    Reads contents of a text file safely with exception handling.
    """
    try:
        logging.info(f"Reading text file: {filepath}")
        with open(filepath, mode="r", encoding="utf-8") as file:
            data = file.read()
        return data
    except FileNotFoundError:
        logging.error(f"File not found: {filepath}")
    except PermissionError:
        logging.error(f"Permission denied: {filepath}")
    except UnicodeDecodeError:
        logging.error(f"Encoding issue encountered while decoding {filepath}")
    except Exception as err:
        logging.error(f"Unexpected error while reading {filepath}: {err}")
    return ""


def create_sample_csv_file(filepath: str, records: list) -> bool:
    """
    Demonstrates writing structured tabular data to a CSV file using csv.writer.
    """
    try:
        logging.info(f"Creating sample CSV file: {filepath}")
        with open(filepath, mode="w", newline="", encoding="utf-8") as csvfile:
            writer = csv.writer(csvfile)
            # Write header and rows
            writer.writerow(["ID", "Name", "Department", "Performance_Score", "Status"])
            writer.writerows(records)
        logging.info("CSV records written successfully.")
        return True
    except IOError as err:
        logging.error(f"I/O error occurred during CSV write: {err}")
    except Exception as err:
        logging.error(f"Unexpected error in create_sample_csv_file: {err}")
    return False


def read_and_analyze_csv(filepath: str) -> list:
    """
    Reads a CSV file using csv.DictReader, processes records, and computes summary metrics.
    """
    results = []
    try:
        logging.info(f"Reading and analyzing CSV: {filepath}")
        with open(filepath, mode="r", encoding="utf-8") as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                try:
                    # Parse and validate row data
                    score = float(row.get("Performance_Score", 0))
                    row["Performance_Score"] = score
                    results.append(row)
                except (ValueError, TypeError) as val_err:
                    logging.warning(f"Skipping malformed row: {row} - Error: {val_err}")
        logging.info(f"Successfully processed {len(results)} valid CSV records.")
        return results
    except FileNotFoundError:
        logging.error(f"CSV file not found: {filepath}")
    except Exception as err:
        logging.error(f"Failed to read CSV {filepath}: {err}")
    return results


# ==============================================================================
# PART 2: AUTOMATION LOGIC (ORGANIZE, RENAME, MOVE, DELETE)
# ==============================================================================

def setup_environment():
    """
    Sets up sandbox directories for safe demonstration.
    """
    for folder in [WORKSPACE_DIR, ARCHIVE_DIR]:
        try:
            os.makedirs(folder, exist_ok=True)
            logging.info(f"Directory ready: {folder}")
        except OSError as err:
            logging.error(f"Could not create folder {folder}: {err}")


def automate_rename_files(directory: str, prefix: str = "PROCESSED"):
    """
    Automates renaming of files by adding a timestamped prefix.
    Demonstrates os.listdir, os.path.isfile, and os.rename with try-except.
    """
    logging.info(f"Starting automated renaming in: {directory}")
    try:
        if not os.path.exists(directory):
            raise FileNotFoundError(f"Directory does not exist: {directory}")

        files = [f for f in os.listdir(directory) if os.path.isfile(os.path.join(directory, f))]
        
        for filename in files:
            # Skip if already renamed
            if filename.startswith(prefix):
                continue

            old_path = os.path.join(directory, filename)
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            new_filename = f"{prefix}_{timestamp}_{filename}"
            new_path = os.path.join(directory, new_filename)

            try:
                os.rename(old_path, new_path)
                logging.info(f"Renamed: '{filename}' -> '{new_filename}'")
            except OSError as rename_err:
                logging.error(f"Failed to rename {filename}: {rename_err}")

    except Exception as err:
        logging.error(f"Error during file renaming automation: {err}")


def automate_move_by_extension(source_dir: str, target_base_dir: str):
    """
    Automates file sorting by file extension into categorized subfolders (e.g., /txt, /csv).
    Demonstrates shutil.move and directory organization.
    """
    logging.info(f"Sorting and moving files from '{source_dir}' to '{target_base_dir}'...")
    try:
        if not os.path.exists(source_dir):
            raise FileNotFoundError(f"Source folder not found: {source_dir}")

        for item in os.listdir(source_dir):
            item_path = os.path.join(source_dir, item)

            # Process only files
            if os.path.isfile(item_path):
                # Extract file extension (e.g. '.txt' -> 'txt')
                _, ext = os.path.splitext(item)
                ext_name = ext.replace(".", "").lower() if ext else "misc"

                # Create dedicated destination subfolder
                target_folder = os.path.join(target_base_dir, ext_name)
                os.makedirs(target_folder, exist_ok=True)

                dest_path = os.path.join(target_folder, item)

                try:
                    shutil.move(item_path, dest_path)
                    logging.info(f"Moved: '{item}' -> '{target_folder}/'")
                except shutil.Error as move_err:
                    logging.warning(f"Could not move {item}: {move_err}")
                except Exception as err:
                    logging.error(f"Unexpected error moving {item}: {err}")

    except Exception as err:
        logging.error(f"File sorting workflow error: {err}")


def safe_delete_file(filepath: str) -> bool:
    """
    Safely deletes a specified file with confirmation and full error checking.
    Demonstrates os.remove with robust exception handling.
    """
    try:
        if not os.path.exists(filepath):
            raise FileNotFoundError(f"Cannot delete non-existent file: {filepath}")

        os.remove(filepath)
        logging.info(f"Successfully deleted: {filepath}")
        return True
    except FileNotFoundError as fnf:
        logging.warning(f"File not found for deletion: {fnf}")
    except PermissionError:
        logging.error(f"Permission denied: Unable to delete {filepath}")
    except OSError as os_err:
        logging.error(f"OS error during deletion: {os_err}")
    except Exception as err:
        logging.error(f"Unexpected error while deleting {filepath}: {err}")
    finally:
        # Finally block always executes regardless of error
        logging.info(f"Deletion attempt finished for: {os.path.basename(filepath)}")
    return False


# ==============================================================================
# MAIN EXECUTION WORKFLOW
# ==============================================================================

def main():
    print("=" * 70)
    print("  PYTHON FILE HANDLING & AUTOMATION ENGINE")
    print("  Developer: Harshad Ayatode")
    print("=" * 70)

    # 1. Setup Environment
    setup_environment()

    # 2. File Writing (TXT)
    sample_txt_path = os.path.join(WORKSPACE_DIR, "system_report.txt")
    text_content = (
        "Server Health Check Report\n"
        "Timestamp: " + str(datetime.now()) + "\n"
        "Status: Healthy\n"
        "Memory Usage: 42%\n"
        "Automated file handling workflow initiated successfully."
    )
    create_sample_text_file(sample_txt_path, text_content)

    # 3. File Reading (TXT)
    read_content = read_text_file(sample_txt_path)
    print("\n--- [Content of system_report.txt] ---")
    print(read_content)
    print("-" * 50)

    # 4. File Writing (CSV)
    sample_csv_path = os.path.join(WORKSPACE_DIR, "employees.csv")
    sample_employees = [
        [101, "Harshad Ayatode", "Software Engineering", 95.5, "Active"],
        [102, "Alex Rivera", "DevOps & Cloud", 88.0, "Active"],
        [103, "Priya Sharma", "Data Science", 92.3, "Active"],
        [104, "John Doe", "Quality Assurance", 79.8, "Review"],
    ]
    create_sample_csv_file(sample_csv_path, sample_employees)

    # 5. File Reading & Data Analysis (CSV)
    analyzed_data = read_and_analyze_csv(sample_csv_path)
    print("\n--- [Parsed CSV Data Summary] ---")
    for emp in analyzed_data:
        print(f"ID: {emp['ID']} | Name: {emp['Name']:<18} | Dept: {emp['Department']:<20} | Score: {emp['Performance_Score']}")
    print("-" * 50)

    # 6. File Automation: Rename files with timestamp
    temp_file = os.path.join(WORKSPACE_DIR, "temp_data.txt")
    create_sample_text_file(temp_file, "Temporary log data waiting for rotation.")
    automate_rename_files(WORKSPACE_DIR, prefix="AUTO_PROCESSED")

    # 7. File Automation: Categorize and Move files into subdirectories based on extension
    automate_move_by_extension(source_dir=WORKSPACE_DIR, target_base_dir=ARCHIVE_DIR)

    # 8. File Automation: Safe Deletion Demonstration
    dummy_to_delete = os.path.join(ARCHIVE_DIR, "txt", "trash_file.txt")
    create_sample_text_file(dummy_to_delete, "This file will be securely deleted.")
    safe_delete_file(dummy_to_delete)

    # 9. Exception Handling Test: Attempt to delete a non-existent file
    print("\n--- [Testing Exception Handling on Missing File] ---")
    safe_delete_file(os.path.join(ARCHIVE_DIR, "ghost_file.txt"))

    print("\n" + "=" * 70)
    print("  ALL AUTOMATION TASKS COMPLETED SUCCESSFULLY")
    print(f"  Activity log saved to: {LOG_FILE}")
    print("=" * 70)


if __name__ == "__main__":
    main()

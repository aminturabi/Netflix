import os
import sys

def get_project_root():
    """Returns the absolute path to the project root directory."""
    # Since this file is in src/, the root is one level up.
    return os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def get_data_path(filename="netflix_titles.csv"):
    """Returns the absolute path to a file in the data directory."""
    return os.path.join(get_project_root(), "data", filename)

def get_image_path(filename):
    """Returns the absolute path to save an image in the images directory."""
    images_dir = os.path.join(get_project_root(), "images")
    if not os.path.exists(images_dir):
        os.makedirs(images_dir)
    return os.path.join(images_dir, filename)

def get_report_path(filename="report.pdf"):
    """Returns the absolute path to save a file in the reports directory."""
    reports_dir = os.path.join(get_project_root(), "reports")
    if not os.path.exists(reports_dir):
        os.makedirs(reports_dir)
    return os.path.join(reports_dir, filename)

def log_info(message):
    """Prints a standard logged message to stdout."""
    print(f"[INFO] {message}")

def log_error(message):
    """Prints a standard error logged message to stderr."""
    print(f"[ERROR] {message}", file=sys.stderr)

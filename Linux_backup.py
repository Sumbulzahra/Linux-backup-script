import os
import shutil
import datetime

def create_backup(source_dir, dest_dir):
    """
    Creates a compressed backup of a directory.

    Args:
        source_dir (str): The directory to be backed up.
        dest_dir (str): The destination directory for the backup.
    """
    # Create a unique filename with a timestamp
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    archive_name = os.path.basename(source_dir) + "_" + timestamp
    archive_path = os.path.join(dest_dir, archive_name)

    # Use shutil.make_archive to create a .tar.gz compressed file
    try:
        shutil.make_archive(archive_path, 'gztar', source_dir)
        print(f"Backup created successfully: {archive_path}.tar.gz")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    # Define source and destination directories
    source_directory = "/path/to/your/important/data"
    destination_directory = "/path/to/your/backup/location"

    # Call the function to create the backup
    create_backup(source_directory, destination_directory)

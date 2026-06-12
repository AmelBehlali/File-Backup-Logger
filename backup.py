from pathlib import Path
from datetime import datetime
import shutil
import zipfile
import time

from logger_config import setup_logger


class BackupManager:
    def __init__(self, source_path, destination_path, backup_type="copy"):
        self.source_path = Path(source_path)
        self.destination_path = Path(destination_path)
        self.backup_type = backup_type
        self.logger = setup_logger()

    def create_backup_name(self):
        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        return f"backup_{timestamp}"

    def validate_paths(self):
        if not self.source_path.exists():
            raise FileNotFoundError("Source folder does not exist.")

        if not self.destination_path.exists():
            self.destination_path.mkdir(parents=True)

    def copy_backup(self, backup_folder):
        shutil.copytree(self.source_path, backup_folder)

    def zip_backup(self, backup_folder):
        zip_path = str(backup_folder) + ".zip"

        with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zip_file:
            for file_path in self.source_path.rglob("*"):
                if file_path.is_file():
                    zip_file.write(
                        file_path,
                        file_path.relative_to(self.source_path)
                    )

    def run_backup(self):
        start_time = time.time()

        try:
            self.validate_paths()

            backup_name = self.create_backup_name()
            backup_folder = self.destination_path / backup_name

            if self.backup_type == "zip":
                self.zip_backup(backup_folder)
                final_path = str(backup_folder) + ".zip"
            else:
                self.copy_backup(backup_folder)
                final_path = backup_folder

            duration = round(time.time() - start_time, 2)
            file_count = self.count_files()

            self.logger.info(
                f"Backup successful | Source: {self.source_path} | "
                f"Destination: {final_path} | Files: {file_count} | "
                f"Duration: {duration}s"
            )

            return True, f"Backup completed successfully.\nFiles: {file_count}\nDuration: {duration}s"

        except Exception as error:
            self.logger.error(f"Backup failed | Error: {error}")
            return False, str(error)

    def count_files(self):
        if self.source_path.is_file():
            return 1

        return sum(1 for file in self.source_path.rglob("*") if file.is_file())
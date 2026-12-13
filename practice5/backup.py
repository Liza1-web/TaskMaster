
import os
import zipfile
from datetime import datetime

SOURCE_DIR = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..")
)

BACKUP_DIR = os.path.join(os.path.dirname(__file__), "backups")

EXCLUDED_DIRS = {
    ".git",
    ".venv",
    "__pycache__",
    "backups",
}

EXCLUDED_FILES = {
    ".env",
}

def create_backup(source_dir=SOURCE_DIR):
    if not os.path.isdir(source_dir):
        print("Ошибка: папка проекта не найдена.")
        return False

    os.makedirs(BACKUP_DIR, exist_ok=True)

    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    archive_path = os.path.join(
        BACKUP_DIR, f"TaskMaster_backup_{timestamp}.zip"
    )

    try:
        with zipfile.ZipFile(
            archive_path, "w", zipfile.ZIP_DEFLATED
        ) as archive:
            for root, dirs, files in os.walk(SOURCE_DIR):
                dirs[:] = [
                    d for d in dirs if d not in EXCLUDED_DIRS
                ]

                for filename in files:
                    if filename in EXCLUDED_FILES:
                        continue

                    file_path = os.path.join(root, filename)
                    archive_name = os.path.relpath(
                        file_path, SOURCE_DIR
                    )
                    archive.write(file_path, archive_name)

        print(f"Резервная копия создана: {archive_path}")
        return True

    except OSError as error:
        print(f"Ошибка резервного копирования: {error}")
        return False


if __name__ == "__main__":
    create_backup()

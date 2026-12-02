from pathlib import Path


def scan_folder(folder_path: str):
    folder = Path(folder_path)

    if not folder.exists():
        raise FileNotFoundError(f"Folder does not exist: {folder}")

    if not folder.is_dir():
        raise NotADirectoryError(f"Not a folder: {folder}")

    files = []

    for file in folder.iterdir():

        # Ignore folders
        if not file.is_file():
            continue

        extension = file.suffix.lower()

        if extension:
            extension = extension
        else:
            extension = "no extension"

        file_info = {
            "name": file.name,
            "extension": extension,
            "path": str(file),
            "size": file.stat().st_size
        }

        files.append(file_info)

    return files
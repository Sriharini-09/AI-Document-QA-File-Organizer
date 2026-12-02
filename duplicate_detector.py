import hashlib
from pathlib import Path


def calculate_file_hash(file_path: str):
    file = Path(file_path)

    if not file.exists():
        raise FileNotFoundError(f"File does not exist: {file}")

    if not file.is_file():
        raise ValueError(f"Path is not a file: {file}")

    sha256 = hashlib.sha256()

    try:
        with file.open("rb") as opened_file:

            while chunk := opened_file.read(1024 * 1024):
                sha256.update(chunk)

        return sha256.hexdigest()

    except PermissionError as error:
        raise PermissionError(
            f"Permission denied while reading: {file}"
        ) from error

    except OSError as error:
        raise RuntimeError(
            f"Failed to calculate hash for {file.name}: {error}"
        ) from error


def find_duplicates(files):
    hash_map = {}

    for file in files:
        file_hash = calculate_file_hash(file["path"])

        if file_hash not in hash_map:
            hash_map[file_hash] = []

        hash_map[file_hash].append(file)

    duplicates = []

    for file_hash, matching_files in hash_map.items():

        if len(matching_files) > 1:
            duplicates.append({
                "hash": file_hash,
                "files": matching_files
            })

    return duplicates
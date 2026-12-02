from extractor import extract_text
from chunker import chunk_text


def search_documents(files, keyword):
    keyword = keyword.strip().lower()

    if not keyword:
        raise ValueError("Search keyword cannot be empty.")

    matching_files = []

    for file in files:
        try:
            text = extract_text(file["path"])

            if keyword in text.lower():
                chunks = chunk_text(text)

                chunk_data = []

                for number, chunk in enumerate(chunks, start=1):
                    chunk_data.append({
                        "chunk_id": number,
                        "file_name": file["name"],
                        "file_path": file["path"],
                        "text": chunk
                    })

                matching_files.append({
                    "file": file,
                    "chunks": chunk_data
                })

        except (
            ValueError,
            RuntimeError,
            FileNotFoundError,
            PermissionError
        ):
            continue

    return matching_files
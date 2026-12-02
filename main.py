import os

os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"

from pathlib import Path

from scanner import scan_folder
from duplicate_detector import find_duplicates
from extractor import extract_text
from chunker import chunk_text
from vector_store import create_vector_store, search_vector_store
from rag import generate_answer


PROJECT_ROOT = Path(__file__).resolve().parent.parent
INPUT_FOLDER = PROJECT_ROOT / "data" / "input"


try:
    # ---------------------------------------------------------
    # 1. SCAN FILES
    # ---------------------------------------------------------
    files = scan_folder(str(INPUT_FOLDER))

    print("\n" + "=" * 60)
    print("FILES DETECTED")
    print("=" * 60)

    for file in files:
        print(f"Name      : {file['name']}")
        print(f"Extension : {file['extension']}")
        print(f"Size      : {file['size']} bytes")
        print("-" * 60)

    # ---------------------------------------------------------
    # 2. DUPLICATE DETECTION
    # ---------------------------------------------------------
    duplicates = find_duplicates(files)

    print("\n" + "=" * 60)
    print("DUPLICATE DETECTION")
    print("=" * 60)

    if not duplicates:
        print("No duplicate files found.")
    else:
        for duplicate in duplicates:
            print(f"\nSHA-256: {duplicate['hash']}")
            print("Duplicate files:")

            for file in duplicate["files"]:
                print(f"  - {file['name']}")

    # ---------------------------------------------------------
    # 3. EXTRACT + CHUNK ALL SUPPORTED DOCUMENTS
    # ---------------------------------------------------------
    all_chunks = []

    print("\n" + "=" * 60)
    print("PROCESSING DOCUMENTS")
    print("=" * 60)

    for file in files:

        try:
            text = extract_text(file["path"])

            chunks = chunk_text(text)

            print(f"\nFile   : {file['name']}")
            print(f"Chunks : {len(chunks)}")

            for number, chunk in enumerate(chunks, start=1):
                all_chunks.append({
                    "chunk_id": number,
                    "file_name": file["name"],
                    "file_path": file["path"],
                    "text": chunk
                })

        except (
            ValueError,
            RuntimeError,
            FileNotFoundError,
            PermissionError
        ):
            print(f"Skipped: {file['name']}")

    if not all_chunks:
        raise ValueError("No readable document content found.")

    # ---------------------------------------------------------
    # 4. CREATE VECTOR STORE
    # ---------------------------------------------------------
    print("\n" + "=" * 60)
    print("CREATING VECTOR STORE")
    print("=" * 60)

    index, stored_chunks = create_vector_store(all_chunks)

    print(f"Total vectors created: {len(stored_chunks)}")

    # ---------------------------------------------------------
    # 5. ASK USER QUESTION
    # ---------------------------------------------------------
    query = input(
        "\nAsk anything about your documents: "
    ).strip()

    if not query:
        raise ValueError("Question cannot be empty.")

    # ---------------------------------------------------------
    # 6. SEMANTIC SEARCH
    # ---------------------------------------------------------
    results = search_vector_store(
        index,
        stored_chunks,
        query,
        top_k=5
    )

    print("\n" + "=" * 60)
    print("RELEVANT DOCUMENT CHUNKS")
    print("=" * 60)

    for number, result in enumerate(results, start=1):

        chunk = result["chunk"]

        print(f"\nResult {number}")
        print(f"File      : {chunk['file_name']}")
        print(f"Chunk ID  : {chunk['chunk_id']}")
        print(f"Distance  : {result['distance']:.4f}")
        print("-" * 60)
        print(chunk["text"])

    # ---------------------------------------------------------
    # 7. GEMINI ANSWER
    # ---------------------------------------------------------
    print("\n" + "=" * 60)
    print("GEMINI ANSWER")
    print("=" * 60)

    answer = generate_answer(
        results,
        query
    )

    print(answer)


except FileNotFoundError as error:
    print(f"ERROR: {error}")

except NotADirectoryError as error:
    print(f"ERROR: {error}")

except PermissionError as error:
    print(f"ERROR: Permission denied - {error}")

except ValueError as error:
    print(f"ERROR: {error}")

except Exception as error:
    print(f"ERROR: {error}")
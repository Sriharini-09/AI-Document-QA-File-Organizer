def chunk_text(text, chunk_size=1000, overlap=200):
    if chunk_size <= 0:
        raise ValueError("chunk_size must be greater than 0")

    if overlap < 0:
        raise ValueError("overlap cannot be negative")

    if overlap >= chunk_size:
        raise ValueError(
            "overlap must be smaller than chunk_size"
        )

    if not text.strip():
        return []

    words = text.split()

    chunks = []
    current_chunk = []
    current_length = 0

    for word in words:

        word_length = len(word) + 1

        if (
            current_chunk
            and current_length + word_length > chunk_size
        ):
            chunks.append(" ".join(current_chunk))

            # Keep the last part of the previous chunk
            overlap_words = []
            overlap_length = 0

            for previous_word in reversed(current_chunk):

                previous_length = len(previous_word) + 1

                if overlap_length + previous_length > overlap:
                    break

                overlap_words.insert(0, previous_word)
                overlap_length += previous_length

            current_chunk = overlap_words
            current_length = sum(
                len(item) + 1
                for item in current_chunk
            )

        current_chunk.append(word)
        current_length += word_length

    if current_chunk:
        chunks.append(" ".join(current_chunk))

    return chunks
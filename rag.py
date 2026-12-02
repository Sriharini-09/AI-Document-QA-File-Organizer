from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI


load_dotenv()


model = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite"
)


def generate_answer(results, query):

    if not results:
        return (
            "I could not find relevant information "
            "in the documents."
        )

    context_parts = []

    for result in results:

        chunk = result["chunk"]

        context_parts.append(
            f"Source: {chunk['file_name']}\n"
            f"{chunk['text']}"
        )

    context = "\n\n".join(context_parts)

    prompt = f"""
You are an AI document question-answering assistant.

Answer the user's question using ONLY the
information provided in the document context.

Do not use outside knowledge.

If the answer cannot be found in the context,
say exactly:

I could not find the answer in the documents.

Keep the answer concise and clear.

DOCUMENT CONTEXT:
{context}

USER QUESTION:
{query}

ANSWER:
"""

    response = model.invoke(prompt)

    content = response.content

    # Gemini may return plain text
    if isinstance(content, str):
        return content.strip()

    # Gemini may return a list of content blocks
    if isinstance(content, list):

        text_parts = []

        for item in content:

            if isinstance(item, dict):

                if item.get("type") == "text":
                    text = item.get("text", "")

                    if text:
                        text_parts.append(text)

            elif isinstance(item, str):

                text_parts.append(item)

        answer = "\n".join(text_parts).strip()

        if answer:
            return answer

    return str(content)
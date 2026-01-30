import ollama

def generate_answer(context, question):
    # Prepare the prompt
    prompt = f"""
You are a helpful assistant that answers questions using the given context.

Context:
{context}

Question:
{question}

Answer:
"""

    # Call local model
    response = ollama.chat(
        model="llama3",
        messages=[{"role": "user", "content": prompt}]
    )

    return response["message"]["content"]

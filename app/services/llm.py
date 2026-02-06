import ollama

def generate_answer(context, question):
    prompt = f"""
Answer the question using the context below.

RULES:
- Answer ONLY using the provided context.
- If the answer is NOT in the context, say:
  "The document does not contain this information."
- Do NOT guess.
- Be concise and factual.
Context:
{context}

Question:
{question}

Answer:
"""

    response = ollama.chat(
        model="llama3",
        messages=[{"role": "user", "content": prompt}]
    )

    return response["message"]["content"]

from groq import Groq

client = Groq(api_key="GROQ_API_KEY")

def ask_with_context(context, question):

    prompt = f"""
You are a dataset analysis assistant.

Relevant dataset rows:

{context}

Answer the user's question based only on this data.

Question:
{question}
"""

    chat = client.chat.completions.create(
        messages=[{"role":"user","content":prompt}],
        model="llama-3.3-70b-versatile",
        temperature=0.2
    )

    return chat.choices[0].message.content
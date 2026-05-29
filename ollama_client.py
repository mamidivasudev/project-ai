from ollama import chat
import traceback


def ask_ollama(question, files):

    try:
        code_context = ""

        for file in files:
            code_context += f"\n\nFILE: {file['filename']}\n"
            code_context += file["content"][:5000]

        prompt = f"""
You are a senior Java developer.

Project Files:

{code_context}

Question:

{question}

Explain clearly.
"""

        response = chat(
            model="qwen2.5-coder:7b",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        # Support both dict and object responses
        try:
            return response["message"]["content"]
        except:
            return response.message.content

    except Exception as e:
        print(traceback.format_exc())
        return f"OLLAMA ERROR:\n{str(e)}"
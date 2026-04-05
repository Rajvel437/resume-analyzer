from openai import OpenAI
from app.config import settings

api_key = settings.API_KEY
client = OpenAI(api_key=api_key)

def generate_answer(question, context):

    prompt = f"""
    Answer the question based on the resume.

    Resume:
    {context}

    Question:
    {question}
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",  # faster + cheaper for RAG apps
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content

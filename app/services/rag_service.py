from app.db.vector_store import collection
from app.services.embedding_service import model
from app.llm.llm_client import generate_answer

def ask_question(question):

    query_embedding = model.encode([question])

    results = collection.query(
        query_embeddings=query_embedding,
        n_results=3
    )

    context = " ".join(results["documents"][0])

    answer = generate_answer(question, context)

    return answer

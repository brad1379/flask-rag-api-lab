def format_context_chunk(chunk):
    """Format one retrieved chunk for the prompt context block."""
    
    formatted_chunk = f"source_id: {chunk['source_id']}\ntitle: {chunk['title']}\ncategory: {chunk['category']}\nsection: {chunk['section']}\ntext: {chunk['text']}"

    return formatted_chunk



def build_rag_prompt(question, context_chunks):
    """Build a structured RAG prompt from a question and retrieved context."""
    if question.strip() == "":
        raise ValueError("Question cannot be empty")

    if len(context_chunks) == 0:
        raise ValueError("Context cannot be empty")

    parts = []
    for chunk in context_chunks:
        formatted_chunk = format_context_chunk(chunk)
        parts.append(formatted_chunk)
    
    context = "\n\n".join(parts)

    return f"""
            Instructions:
            You are a customer service assistant for employees.

            Use only the approved context below to answer the user's question.

            If the context does not contain enough information, say:

            "I do not have enough approved context to answer that question."

            Context:
            {context}
            Question:
            {question}
            Response Requirements:
            - Answer in 2 to 4 sentences.

            - Use a helpful and professional tone.

            - Do not invent policies, form names, phone numbers, timelines, or approval steps.

            - Base the answer only on the approved context.
    """
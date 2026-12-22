from lib.model_client import ModelClientError, generate_answer
from lib.prompt_builder import build_rag_prompt
from lib.response_formatter import (
    format_fallback_response,
    format_sources,
    format_success_response,
)
from lib.retrieval import DEFAULT_TOP_K, retrieve_context


def answer_question(
    question,
    retriever=None,
    prompt_builder=None,
    model_client=None,
    top_k=DEFAULT_TOP_K,
):
    """Run the full RAG workflow for a validated question."""
    # Use the real helpers unless the tests pass in fake ones
    if retriever is None:
        retriever = retrieve_context
    if prompt_builder is None:
        prompt_builder = build_rag_prompt
    if model_client is None:
        model_client = generate_answer

    # Step 1: find context for the question
    context_chunks = retriever(question, top_k=top_k)

    # If nothing was found, don't call the model
    if not context_chunks:
        return format_fallback_response(question)

    # Step 2: build the prompt
    prompt = prompt_builder(question, context_chunks)

    # Step 3: ask the model
    answer = model_client(prompt)

    # Make sure the model gave back a real answer
    if not isinstance(answer, str) or answer.strip() == "":
        raise ModelClientError("The model returned a blank answer.")

    # Step 4: return the answer with its sources
    sources = format_sources(context_chunks)
    return format_success_response(answer, sources)

from haystack.nodes import FARMReader, TransformersQueryClassifier, PromptNode, PromptTemplate
from haystack.pipelines import Pipeline

def run_rag_pipeline(query: str):
    """Run RAG pipeline for financial question answering (template)."""
    # This is a template. You must set up a document store and retriever for real use.
    # Example: Use Haystack's PromptNode for RAG
    prompt_template = PromptTemplate(
        name="financial_qa",
        prompt_text="Given the following context, answer the financial question: {query}"
    )
    prompt_node = PromptNode(model_name_or_path="gpt-3.5-turbo", default_prompt_template=prompt_template)
    # In production, connect to a retriever and document store
    result = prompt_node.run(query=query, context="[Financial context here]")
    return result

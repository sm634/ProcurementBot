from utils.webcrawl import get_webpage_content
from utils.create_embeddings import chunk_texts_list, MiniLML6V2EmbeddingFunction
from connectors.vector_db_connector import MilvusConnector
from sentence_transformers import SentenceTransformer


# instantiate vector db
milvus_conn = MilvusConnector()

COLLECTION_NAME = 'test_collection'

test_questions = ["What is Watsonx.governance?"]

print("Searching Knowledge Base")
retrieved_results = []
for question in test_questions:
    result = milvus_conn.search(
        collection_name=COLLECTION_NAME,
        query=question,
        anns_field='embeddings',
        fields=["text", "url", "subject"]
    )
    retrieved_results.append(result)

breakpoint()

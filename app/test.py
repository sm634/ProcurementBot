from utils.webcrawl import get_webpage_texts
from utils.create_embeddings import chunk_texts_list, MiniLML6V2EmbeddingFunction
from connectors.vector_db_connector import MilvusConnector


# instantiate vector db
milvus_conn = MilvusConnector()

COLLECTION_NAME = 'test_collection'

has_collection = milvus_conn.check_collection(COLLECTION_NAME)

print(has_collection)

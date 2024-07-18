import os
from dotenv import load_dotenv
import sys

from utils.files_handler import FileHandler
from pymilvus import MilvusClient, MilvusException


class MilvusConnector:

    def __init__(self, local=True):
        """
        Instantiate the MilvusConnector class. 
        Choose between connecting to local or remote hosted instance of Milvus.
        Methods use standard MilvusClient methods and attributes, with some modication and abstraction.
        """

        if local:
            try:
                self.client = MilvusClient("http://localhost:19530")
                self_hosted_conn = self.client.is_self_hosted
                if self_hosted_conn:
                    print("Connection established to Milvus client!")
            except MilvusException:
                raise

        file_handler = FileHandler()
        file_handler.get_config('vector_db_config.yaml')
        self.params_config = file_handler.config['MILVUS']
        self.index_building_params = self.params_config['INDEX_BUILDING_PARAMS']
        self.search_params = self.params_config['SEARCH_PARAMS']

    def check_collection(self, collection_name):
        """Check of collection exists"""
        return self.client.has_collection(collection_name=collection_name)

    def create_collection(self, collection_name, dimension=384):
        """Create collection based on simple logic."""
        # Drop collection if it already exists.
        if self.client.has_collection(collection_name=collection_name):
            self.client.drop_collection(collection_name=collection_name)

        # Create collection.
        self.client.create_collection(
            collection_name=collection_name,
            dimension=dimension
        )
        if self.client.has_collection(collection_name=collection_name):
            return f"Collection {collection_name} created!"
        else:
            return f"Unable to create collection {collection_name}"
        
    def insert(self, collection_name, data):
        """Insert data to collection based on simple logic."""
        
        result = self.client.insert(
            collection_name=collection_name,
            data=data
        )

        print(result)
        
        return result
    
    def search(self, collection_name, query_vector):
        """Conduct search on the knowledge base using vector similarity search."""

        result = self.client.search(
            collection_name=collection_name,
            data=query_vector,
            filter= "",
            limit=10,
            output_fields=None,
            search_params=self.search_params,
            timeout=None,
            partition_names=None
        )
        return result

    
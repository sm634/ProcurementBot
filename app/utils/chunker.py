"""
Docstring
---------
Functions to create embeddings. Needs to be updated to have more models incorporated and also part of the BaseModel
and Model Connector classes (with config for models). Currently only uses the SentenceTransformer class.
"""
from utils.files_handler import FileHandler
from typing import List, Union, Dict
import os

from langchain.text_splitter import CharacterTextSplitter, RecursiveCharacterTextSplitter, SpacyTextSplitter
from langchain_community.document_loaders import TextLoader, PyPDFLoader
import re


class Chunker:

    def __init__(self):
        self.FILE_TYPE_TXT = "txt"
        self.FILE_TYPE_PDF = "pdf"

        file_handler = FileHandler()

        file_handler.get_config('chunker_config.yaml')
        self.chunker_config = file_handler.config

    def get_splitter(self):
        # set up text splitter
        if self.chunker_config['CHUNKER'] == 'LANGCHAIN_SPLITTER':
            CHUNKER = self.chunker_config['LANGCHAIN_SPLITTER']
            text_splitter = CHUNKER['splitter']
            chunking_params = CHUNKER['chunking_params']

            if text_splitter == 'RecursiveCharacterTextSplitter':
                splitter = RecursiveCharacterTextSplitter(
                    chunk_size=chunking_params['chunk_size'],
                    chunk_overlap=chunking_params['chunk_overlap'],
                    length_function=len
                )
            elif text_splitter == 'SpacyTextSplitter':
                splitter = SpacyTextSplitter(
                    chunk_size=chunking_params['chunk_size'],
                    chunk_overlap=chunking_params['chunk_overlap'],
                    length_function=len
                )
            elif text_splitter == 'CharacterTextSplitter':
                splitter = CharacterTextSplitter(
                    chunk_size=chunking_params['chunk_size'],
                    chunk_overlap=chunking_params['chunk_overlap'],
                    length_function=len
                )
        
            return splitter

    def chunk_text(self, text):
        """
        A function that takes in text data and chunks it using the chunker to create documents.
        """
        text_splitter = self.get_splitter()
        documents = text_splitter.create_documents([text])
        return documents


    def chunk_texts_list(
            self,
            input_data: Union[Dict, List],
            ):
        """
        Chunks up a list of text. With the linked_data option, it can also return the associated data, if provided from a dictionary.
        """

        document_content = []    
        if isinstance(input_data, list):

            for text in input_data:
                chunks = self.chunk_text(text)
                for chunk in chunks:
                    document_content.append(chunk.page_content) 
                
        elif isinstance(input_data, dict):

            for k,v in list(input_data.items()):
                chunks = self.chunk_text(v)
                for chunk in chunks:
                    document_content.append((k, chunk.page_content))
        
        return document_content
    
    def get_collection_from_file(
            self, 
            file_path, 
            file_type='pdf'):
        """
        A function that takes in a file from local and creates a collection from it.
        """
        collection = None
        # load the relevant file based on file type (currently supports pdfs and txt).
        if file_type == self.FILE_TYPE_TXT:
            loader = TextLoader(file_path, encoding="1252")
            collection = loader.load()
        elif file_type == self.FILE_TYPE_PDF:
            loader = PyPDFLoader(file_path)
            collection = loader.load()

        return collection
    
    def get_collection_from_multiple_files(
            self,
            files_path,
            file_type='pdf'
    ):
        """
        A function that takes in multiple files from local and creates a collection from it.
        """
        files = os.listdir(files_path)
        # create a collection from the first file.
        first_file_path = files_path + files[0]
        collection = self.get_collection_from_file(
            file_path=first_file_path,
            file_type=file_type
        )
        # loop over the remaining documents to add them to the collection.
        for file in files[1:]:
            file_path = files_path + file
            collection += self.get_collection_from_file(
                file_path=file_path,
                file_type=file_type
            )

        return collection

    def create_documents_from_files_collection(
            self,
            collection: list, 
            custom_splitter=False
            ):
        """
        A function that takes in a whole file collection and chunks the text into separate documents.
        """
        if custom_splitter:
            if str(type(collection[0])) == "<class 'langchain_core.documents.base.Document'>":
                collection_content = ""
                for doc in collection:
                    collection_content += doc.page_content
                documents_content = re.split(r'\n \n\d.|\n\d.', collection_content)

            else:
                documents_content = [re.split(r'\n \n\d.|\n\d.', doc) for doc in collection]
            doc_metadata = [doc.metadata for doc in collection]

        else:
            text_splitter = self.get_splitter()
            print("""Creating documents from text collection.""")
            documents = text_splitter.split_documents(collection)
            documents_content = [doc.page_content for doc in documents]
            doc_metadata = [doc.metadata for doc in documents]

        print("Completed chunking and creating documents and metadata.")
        return documents_content, doc_metadata


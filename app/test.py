from utils.chunker import Chunker

chunker = Chunker()

# collection = chunker.get_collection_from_file(
#     file_path='data/input/pdfs/IBM Services Order - Appendix 1 - AMS Services - FINAL 22.05.18 (868904 Thames).pdf',
#     file_type='pdf'
# )

files_collection = chunker.get_collection_from_multiple_files(
    files_path='data/input/pdfs/')

documents, metadata = chunker.create_documents_from_files_collection(
    collection=files_collection
)

breakpoint()

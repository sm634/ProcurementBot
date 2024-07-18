from src.create_knowledge_base import create_knowledge_base

from utils.files_handler import FileHandler

file_handler = FileHandler()


def main():
    # get models config
    file_handler.get_config()
    config = file_handler.config
    # get arguments config
    file_handler.get_config('arguments_passer.yaml')
    arguments_config = file_handler.config

    task = config['TASK'].lower()
    print("Running task: ", task)
    if task == 'create_knowledge_base':
        create_knowledge_base(
            collection_name='test_collection',
            subject='test documents')

    print("Task Complete")


if __name__ == '__main__':
    main()

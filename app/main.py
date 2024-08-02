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
        task_config = arguments_config['CREATE_KNOWLEDGE_BASE']
        db = task_config['DB']
        collection_name = task_config['COLLECTION_NAME']
        subject = task_config['SUBJECT']
        website_file = task_config['WEBSITE_FILE']
        use_custom_schema = task_config['CUSTOM_SCHEMA']

        create_knowledge_base(
            db=db,
            collection_name=collection_name,
            subject=subject,
            websites_file=website_file,
            custom_schema=use_custom_schema
        )

    print("Task Complete")


if __name__ == '__main__':
    main()

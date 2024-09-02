from src.create_knowledge_base import create_knowledge_base_webcrawl, create_knowledge_base_from_files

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
    if task == 'create_knowledge_base_webcrawl':
        task_config = arguments_config['CREATE_KNOWLEDGE_BASE_WEBCRAWL']
        db = task_config['DB']
        collection_name = task_config['COLLECTION_NAME']
        subject = task_config['SUBJECT']
        website_file = task_config['WEBSITE_FILE']
        use_custom_schema = task_config['CUSTOM_SCHEMA']

        create_knowledge_base_webcrawl(
            db=db,
            collection_name=collection_name,
            subject=subject,
            websites_file=website_file,
            custom_schema=use_custom_schema
        )

    elif task == 'create_knowledge_base_from_files':
        task_config = arguments_config['CREATE_KNOWLEDGE_BASE_FROM_FILES']
        db = task_config['DB']
        collection_name = task_config['COLLECTION_NAME']
        subject = task_config['SUBJECT']
        files_path = task_config['FILES_PATH']
        use_custom_schema = task_config['CUSTOM_SCHEMA']

        create_knowledge_base_from_files(
            db=db,
            collection_name=collection_name,
            subject=subject,
            files_path=files_path,
            custom_schema=use_custom_schema
        )

    print("Task Complete")


if __name__ == '__main__':
    main()

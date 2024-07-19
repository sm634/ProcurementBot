

def parse_uploaded_file():
    if uploaded_file is not None:
        # To read file as string
        file_content = uploaded_file.read().decode("utf-8")
        # Get the list of FAQs in a list.
        questions_list = file_content.split(',')
        return questions_list
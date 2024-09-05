import streamlit as st
import time
import json

import pandas as pd
import time

from utils.files_handler import FileHandler
from connectors.vector_db_connector import MilvusConnector

from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain
from utils.models_funcs import get_model

## SET UP
file_handler = FileHandler()
file_handler.get_config()
config = file_handler.config
client = MilvusConnector()

def parse_uploaded_file():
    if uploaded_file is not None:
        # To read file as string
        file_content = uploaded_file.read().decode("utf-8")
        # Get the list of anss in a list.
        questions_list = file_content.split('\n')
        return questions_list

def prompt_inputs(topic1, passages, topic2, question):
    """
    Temporary function for the policy comparator which takes two arguments, which is mapped to the input data.
    :param topic1: The topic/name of the argument to be passed into the prompt template.
    :param passage1: The passage that is passed as the first comparator.
    :param topic2: The topic/name of the second argument to be passed into the prompt template.
    :param passage2: The 2nd passage that is passed as the 2nd comparator.
    :return: A dictionary that can be passed to a Langchain run command.
    """
    return {topic1: passages, topic2: question}


def ans_generator_setup(prompt_file):
    # get the model
    model_dict = get_model()
    model = model_dict['model']
    model_name = model_dict['name']

    # prepare the prompt template.
    prompt_file = file_handler.get_prompt_template(file_name=prompt_file)
    prompt_template = PromptTemplate.from_template(prompt_file)

    return{
        'model': model,
        'model_name': model_name,
        'prompt_template': prompt_template
    }

def get_ans(model, prompt_template, topic1, passages, topic2, question):

    # instantiate model with prompt.
    llm_chain = LLMChain(prompt=prompt_template, llm=model)
    llm_response = llm_chain.invoke(
        prompt_inputs(topic1, passages, topic2, question)
    )

    return {
        'llm_response': llm_response['text']
    }

def get_files_metadata():
    with open('data/metadata/files_metadata_2024-09-05.json', 'r') as f:
        return json.load(f)

# store the metadata variables, which can be used to display certain answers.
collections_names = client.list_collections()

# Define configuration options
config_options = {
    "Collections": collections_names
}

# Streamlit UI components
st.title("Procurement Bot")
st.sidebar.image('images/thameswater logo.jpg', use_column_width=True)
st.subheader("Accelerate the finding of sources and answers to your questions on Procurement Contracts.")
st.write("A demo tool by **IBM Thames Water Team**")
# create a subheading
st.subheader("Collection to Search")

collection = st.selectbox("Collection", config_options['Collections'])
# format the metadata to show.
metadata_json = get_files_metadata()
files_metadata_df = pd.DataFrame.from_dict(metadata_json, orient='index')

expander_msg = f"Show Files currently in the collection {collection}"
with st.expander(expander_msg):
    st.dataframe(files_metadata_df)

st.subheader("Search with a question")
col1, col2 = st.columns([1, 1])

# with col1:
query = st.text_input("Question or Query")
if st.button("Retrieve Sources and Answer") and query is not None:
    
    # retrieve data.
    results_dict = client.search(
        collection_name=collection,
        query=query,
        fields=["text", "document_title", "page_number"],
        anns_field='embeddings'
    )
    results = results_dict['text']
    doc_titles = results_dict['document_title']
    page_numbers = results_dict['page_number']
    similarity_scores = results_dict['scores']

    # subheader to highlight document search.
    st.subheader("Documents matching search query")

    input_passage = ""
    for i in range(0, len(results)):
        if similarity_scores[i] > 0.5: # apply threshold to only keep passages that exceed this desired score.
            input_passage += f"Passage {i + 1}\n"
            input_passage += results[i] + "\n"
            with st.expander(f"Source {i + 1}"):
                st.write(f"**Document Title: {doc_titles[i]}**")
                st.write(results[i])
                st.write(f"**Page Number: {int(page_numbers[i]) + 1}**")
    
    # set up model and prompt
    MODEL_PROVIDER = config['MODEL_PROVIDER']
    TASK = config['TASK']
    prompt_file_name = config[MODEL_PROVIDER][TASK]['prompt_file_name']

    if len(input_passage) > 10:
        ans_setup = ans_generator_setup(prompt_file=prompt_file_name)
        model = ans_setup['model']
        model_name = ans_setup['model_name']
        prompt_template = ans_setup['prompt_template']

        # Ger the answer from the model and display it.
        st.subheader(f"Model {model_name} Answer:")
        model_response = get_ans(
            model=model,
            prompt_template=prompt_template,
            topic1='passages',
            passages=input_passage,
            topic2='question',
            question=query
        )
        
        st.write(model_response["llm_response"])
    else:
        msg = """**It looks like there are no relevant documents currently loaded in which could answer the question. 
        Please ensure relevant documents are loaded in or try another question.**"""
        st.write(msg)

# process logic for uploaded files.

with st.sidebar:
    st.subheader("**Generate Summary for a Document**")
    uploaded_file = st.file_uploader("Upload a file to summarise", type=["pdf", "docx", "txt"])

    if st.button("Generate Summary"):

        t1 = time.time()

        # for progress bar
        progress_bar = st.progress(0)
        n_iterations = 4

        for i in range(0, n_iterations):

            # update progress bar
            progress_percentage = (i + 1) / n_iterations
            progress_bar.progress(progress_percentage, f'Generating Summary')

            # retrieve data.
            time.sleep(1) 

        # This is a dummy example.
        summary_text = """The document is an appendix to a service order detailing the scope and management of Application Management Services (AMS) provided by IBM for Thames Water. It specifies the applications and activities IBM will support, including incident management, problem resolution, change management, application monitoring, and patch management. The document outlines the high-level operating models and the Service Integration and Management (SIAM) framework under which IBM will operate. It includes detailed descriptions of service components, Thames Water’s obligations, and the mechanisms for managing service scope, quality, and charges. Additionally, it describes the support levels and the roles of IBM and Thames Water in maintaining and improving the IT and OT systems."""
        # prepare output textbox
        st.text_area("**Summary:**", 
                     value=summary_text, 
                     height=400, 
                     disabled=True)


    # if st.button("Generate Summary"):

    #     t1 = time.time()

    #     # set up for task with config
    #     config["TASK"] = "GENERATE_ansS"
    #     file_handler.write_config(config)

    #     # set up model and prompt
    #     ans_setup = ans_generator_setup(prompt_file='generate_answer.txt')
    #     model = ans_setup['model']
    #     model_name = ans_setup['model_name']
    #     prompt_template = ans_setup['prompt_template']

    #     st.subheader("Generating ans answers into list")
    #     ans_document = parse_uploaded_file()
    #     st.write("Generating responses for the questions provided below:")
    #     st.write(ans_document)

    #     # prepare output fields.
    #     questions = []
    #     passages = []
    #     llm_answers = []

    #     # for progress bar
    #     progress_bar = st.progress(0)
    #     n_iterations = len(ans_document)

    #     for i, query in enumerate(ans_document):

    #         # update progress bar
    #         progress_percentage = (i + 1) / n_iterations
    #         progress_bar.progress(progress_percentage, f'Answering question {i + 1}')

    #         # retrieve data.
    #         results_dict = client.search(
    #             collection_name=collection,
    #             query=query,
    #             fields=["text"]
    #         )
    #         results = results_dict["text"]
            
    #         input_passage = ""
    #         for i, text in enumerate(results):
    #             input_passage += f"Passage {i + 1}\n"
    #             input_passage += text + "\n"

    #         model_response = get_ans(
    #             model=model,
    #             prompt_template=prompt_template,
    #             topic1='passages',
    #             passages=input_passage,
    #             topic2='question',
    #             question=query
    #         )

    #         questions.append(query.replace("\n", "").replace(",", "").replace('\r', ''))
    #         passages.append(input_passage.replace("\n", "").replace(",", "").replace('\r', ''))
    #         llm_answers.append(model_response["llm_response"].replace("\n", "").replace(",", "").replace('\r', ''))

    #         time.sleep(0.1) 

    #     # prepare output dataframe
    #     generation_col_name = model_name + "_answer"
    #     df = pd.DataFrame(
    #         {
    #             "question": questions,
    #             "retrieved_document_passages": passages,
    #             generation_col_name: llm_answers
    #         }
    #     )

        # output_file_name = f'anss_{model_name}'
        # file_handler.save_df_to_csv(df=df, file_name=output_file_name)

        # st.subheader("Task Complete. Output produced.")

        # t2 = time.time() - t1

        # st.write(f"The task took {t2: .3f} seconds")
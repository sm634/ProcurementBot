# Procurement-Bot-Repo

A demo procurement bot that showcases document summarization and RAG capabilities.

## Architecture

ProcurementBot is a Retrieval-Augmented Generation (RAG) application for procurement document analysis. It uses Streamlit for the UI, Milvus for vector storage, SentenceTransformer for embeddings, and IBM Watsonx Granite models for answer generation.

### Architecture Diagram

```mermaid
graph TD
    A[User] --> B[Streamlit UI]
    B --> C[Query Processing]
    C --> D[Embed Query]
    D --> E[Milvus Vector Search]
    E --> F[Retrieve Passages]
    F --> G[Langchain Prompt]
    G --> H[Watsonx Granite LLM]
    H --> I[Generate Answer]
    I --> B

    J[Data Sources] --> K[Chunker]
    K --> L[SentenceTransformer Embeddings]
    L --> M[Milvus Storage]

    N[Config Files] --> O[FileHandler]
    O --> P[All Components]
```

### Key Components

- **UI Layer**: `app/app.py` - Streamlit interface for querying and displaying results
- **Data Processing**: `app/src/create_knowledge_base.py` - Ingests PDFs/websites, chunks text, creates embeddings
- **Vector Storage**: `app/connectors/vector_db_connector.py` - Milvus connector for similarity search
- **LLM Integration**: `app/connectors/models_connector.py` - Watsonx API client
- **Configuration**: YAML configs in `app/configs/` loaded via `app/utils/files_handler.py`

### Key Patterns

- **Config-Driven**: All settings in YAML files (models_config.yaml, vector_db_config.yaml, etc.)
- **Connector Pattern**: Abstracted connectors for DBs, models, COS in `app/connectors/`
- **FileHandler Singleton**: Centralized config loading via `FileHandler.get_config()`
- **Embedding Workflow**: Text → Chunker → SentenceTransformer → Milvus storage
- **Query Flow**: Query → Embed → Milvus search → Langchain prompt → Watsonx generation

## Developer Workflows

- **Setup**: `conda env create -f environment.yml` or `pip install -r requirements.txt`
- **Run App**: `streamlit run app/app.py`
- **Create KB**: Set TASK in models_config.yaml, run `python app/main.py`
- **Test**: `python -m pytest app/tests/`
- **Milvus DB**: `docker-compose -f milvus-3.5-docker-compose.yml up`
- **Elasticsearch**: `docker-compose -f elasticsearch-docker-8-14-0.yml up`

## Conventions

- Use absolute paths for file operations
- Config keys in UPPER_CASE
- Model parameters nested under provider (WATSONX, OPENAI, HUGGING_FACE)
- Embeddings stored as 'embeddings' field in Milvus
- Similarity threshold >0.5 for passage filtering
- Prompt templates in `app/prompts/prompt_templates/`

## Dependencies

- IBM Watsonx for LLMs (Granite 13B Chat v2)
- Langchain for prompt chains
- PyMilvus for vector DB
- SentenceTransformers for embeddings
- Streamlit for UI
- Pypdf/Fitz for document processing

## Common Tasks

- **Add new model**: Update models_config.yaml, modify ModelConnector
- **Change embedding model**: Update embeddings_config.yaml
- **Add data source**: Extend create_knowledge_base.py
- **Modify UI**: Edit app/app.py, use st.expander for sources
- **Debug search**: Check Milvus collection schema and search_params

## Repository Structure

```
ProcurementBot/
├── .env-example
├── .github/
│   └── copilot-instructions.md
├── .gitignore
├── README.md
├── app/
│   ├── __init__.py
│   ├── app.py
│   ├── main.py
│   ├── milvus_response_handler.py
│   ├── test_retrieval.py
│   ├── test.py
│   ├── configs/
│   │   ├── arguments_passer.yaml
│   │   ├── chunker_config.yaml
│   │   ├── elasticsearch_config.yaml
│   │   ├── embeddings_config.yaml
│   │   ├── models_config_template.yaml
│   │   ├── models_config.yaml
│   │   └── vector_db_config.yaml
│   ├── connectors/
│   │   ├── __init__.py
│   │   ├── base_model_connector.py
│   │   ├── cos_connector.py
│   │   ├── elasticsearch_connector.py
│   │   ├── models_connector.py
│   │   └── vector_db_connector.py
│   ├── data/
│   │   ├── eval/
│   │   │   ├── query_vector_example.txt
│   │   │   └── template-generation-eval-dataset.csv
│   │   ├── input/
│   │   │   └── __init__.py
│   │   │   └── pdfs/
│   │   ├── output/
│   │   │   └── __init__.py
│   │   ├── queries/
│   │   │   ├── input/
│   │   │   │   └── maternity_cover_queries.json
│   │   │   └── output/
│   │   │       └── [query_passage_formatted files]
│   │   ├── websites/
│   │   │   ├── classic_watsonx_assistant.txt
│   │   │   ├── remainder.txt
│   │   │   ├── test.txt
│   │   │   ├── watsonx_as_a_service_docs_pt1.txt
│   │   │   ├── watsonx.gov.full.txt
│   │   │   └── watsonx.gov.txt
│   │   └── images/
│   ├── models/
│   │   ├── __init__.py
│   │   └── embedding_models.py
│   ├── prompts/
│   │   ├── prompts_utils.py
│   │   ├── examples/
│   │   │   └── fields_extractor
│   │   └── prompt_templates/
│   │       ├── generate_answer_old.txt
│   │       ├── generate_classic_watsonx_assistant_answer.txt
│   │       ├── generate_watsonx_gov_answer.txt
│   │       └── procurement_q_a.txt
│   │       └── templates_metadata/
│   │           └── metadata_utils.py
│   ├── src/
│   │   ├── __init__.py
│   │   └── create_knowledge_base.py
│   ├── tests/
│   │   ├── __init__.py
│   │   └── test_db_connectors.py
│   └── utils/
│       ├── __init__.py
│       ├── chunker.py
│       ├── discovery_response_handler.py
│       ├── files_handler.py
│       ├── models_funcs.py
│       ├── preprocess_text.py
│       ├── timestamps.py
│       └── webcrawl.py
├── condaenv.8p6e67jw.requirements.txt
├── elasticsearch-docker-8-14-0.yml
├── environment.yml
├── milvus-3.5-docker-compose.yml
└── requirements.txt
```

## File Structure Reference

- `app/configs/` - All YAML configurations
- `app/connectors/` - External service connectors
- `app/utils/` - Shared utilities (chunker, files_handler)
- `app/prompts/` - Langchain prompt templates
- `data/input/` - Source documents
- `data/output/` - Processed results

## Environment Set-up

### Using Python Venv

1. Create an environment using python venv called 'elementary_watsonx_env'. Open your terminal or command prompt to run:

```
# For Unix/macOS
python3.10 -m venv elementary_watsonx_env

# For Windows
python3.10 -m venv elementary_watsonx_env
```

2. Activate the Virtual Environment

Before installing any packages, activate the virtual environment:

```
# For Unix/macOS
source elementary_watsonx_env/bin/activate

# For Windows
elementary_watsonx_env\Scripts\activate
```

3. Install the packages on the new environment. Navigate to the 'backend' folder if you are not there already. Then run:

```
pip install -r requirements.txt
```

### Using Conda

1. Navigate to the parent directory of the repo.

```
cd ...\Elementary_WatsonX
```

2. Run the following conda command:

```
conda env create -f environment.yaml
```

3. Activate the environment:

```
conda activate elementary_watsonx_env
```

## Running the Application

1. **Configure Environment Variables**: Copy the `.env-example` file to `.env` and update it with your credentials, such as the Watsonx API key, project ID, and other required API keys.

   ```bash
   cp .env-example .env
   # Edit .env with your actual credentials
   ```

2. **Run the Streamlit Application**: Execute the following command to start the ProcurementBot UI:

   ```bash
   streamlit run app/app.py
   ```

   This will launch the Streamlit interface where you can query the procurement documents and receive AI-generated answers.

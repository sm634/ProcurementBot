# Elementary-WatsonX-Repo
Track 4 Watsonx.ai team for the WatsonX Challenge, July 2024. FAQ generator for Watsonx.gov product to help boost productivity internally for users.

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
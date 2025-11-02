# ScamFerret: Detecting Scam Websites Autonomously with Large Language Models
# Artifact Description

This is the implementation code, dataset, and evaluation results for the paper "ScamFerret: Detecting Scam Websites Autonomously with Large Language Models" accepted to appear at DIMVA 2025.

## Directory Tree

<pre>
.
artifact/
├─ README.md
├─ LICENSE
├─ dataset/
├─ dataset_training/
├─ evaluation/
│  ├─ classification_accuracy.ipynb
│  ├─ information_used.ipynb
│  └─ geminipro_results/
│     ├─ legitimate_websites/...
│     └─ scam_websites/...
├─ evaluation_dissertation/
│  ├─ gpt-3.5_results/
│  │  ├─ legitimate_websites/
│  │  │  ├─ old_dataset/
│  │  │  ├─ old_dataset_prompt1/
│  │  │  ├─ old_dataset_prompt2/
│  │  │  ├─ new_dataset/
│  │  │  ├─ new_dataset_prompt1/
│  │  │  └─ new_dataset_prompt2/
│  │  └─ scam_websites/
│  │     ├─ old_dataset/
│  │     ├─ old_dataset_prompt1/
│  │     ├─ old_dataset_prompt2/
│  │     ├─ new_dataset/
│  │     ├─ new_dataset_prompt1/
│  │     └─ new_dataset_prompt2/
│  ├─ gpt-4o_results/
│  │  ├─ legitimate_websites/
│  │  │  ├─ old_dataset/
│  │  │  ├─ old_dataset_prompt2/
│  │  │  ├─ new_dataset/
│  │  │  └─ new_dataset_prompt2/
│  │  └─ scam_websites/
│  │     ├─ old_dataset/
│  │     ├─ old_dataset_prompt2/
│  │     ├─ new_dataset/
│  │     └─ new_dataset_prompt2/
│  ├─ gpt-5-mini_results/
│  │  ├─ legitimate_websites/
│  │  │  ├─ old_dataset/
│  │  │  ├─ old_dataset_prompt2/
│  │  │  ├─ new_dataset/
│  │  │  └─ new_dataset_prompt2/
│  │  └─ scam_websites/
│  │     ├─ old_dataset/
│  │     ├─ old_dataset_prompt2/
│  │     ├─ new_dataset/
│  │     └─ new_dataset_prompt2/
│  └─ eval_metrics.py
├─ prompt/
├─ system/
│  ├─ content/
│  ├─ logs/
│  ├─ results/
│  └─ screenshots/
├─ .env
├─ app.py
├─ docker-compose.yml
├─ Dockerfile
├─ requirements.txt
├─ new_dataset.txt
├─ old_dataset.txt
├─ legit_new_dataset.txt
├─ legit_old_dataset.txt
├─ scam_new_dataset.txt
└─ scam_old_dataset.txt


</pre>


## Directory Descriptions

- **dataset/**: Ground-truth dataset for evaluating the proposed system. The dataset contains 1,200 scam websites and 1,200 legitimate websites, with 200 websites in each of six categories: online shopping (English, German, and Japanese), technical support, cryptocurrency, and investment.
  - **legitimate_websites/**: Contains directories related to different types of legitimate websites.
    - **cryptocurrency/**:
      - `sample_screenshot/`: 20 screenshots for each type of scam and language (limited due to file size).
      - `toppage_html/`: Directory for top page HTML files.
      - `groundtruth_url.txt`: Contains ground-truth URLs.
    - **investment/**, **online_shopping_english/**, **online_shopping_german/**, **online_shopping_japanese/**, **technical_support/**: Follow the same structure as `cryptocurrency/`, containing respective data and resources.
  - **scam_websites/**: Contains directories related to different types of scam websites.
    - **cryptocurrency/**,**investment/**, **online_shopping_english/**, **online_shopping_german/**, **online_shopping_japanese/**, **technical_support/**: Follow the same structure as `legitimate_websites/cryptocurrency/`, containing respective data and resources.

- **dataset_training/**: Training dataset for two conventional systems. The dataset comprises 800 English scam websites and 800 English legitimate websites, with 200 sites in each category: online shopping, technical support, cryptocurrency, and investment.
  - **legitimate_websites/**: Contains directories related to different types of legitimate websites.
    - **cryptocurrency/**:
      - `toppage_html/`: Directory for top page HTML files.
      - `groundtruth_url.txt`: Contains ground-truth URLs.
    - **investment/**, **online_shopping_english/**, **technical_support/**: Follow the same structure as `cryptocurrency/`, containing respective data and resources.
  - **scam_websites/**: Contains directories related to different types of scam websites.
    - **cryptocurrency/**,**investment/**, **online_shopping_english/**, **technical_support/**: Follow the same structure as `legitimate_websites/cryptocurrency/`, containing respective data and resources.

- **evaluation/**: Evaluation results of the proposed system using the ground-truth dataset.
  - **geminipro_results/**: Experimental results with Gemini Pro for LLM.
    - **legitimate_websites/**: Contains directories related to different types of legitimate websites.
      - **cryptocurrency/**:
        - `[DomainName].json`: Each JSON file contains the analysis results for the specified domain name.
      - **investment/**, **online_shopping_english/**, **online_shopping_german/**, **online_shopping_japanese/**, **technical_support/**: Follow the same structure as `cryptocurrency/`, containing respective data.
    - **scam_websites/**: Contains directories related to different types of scam websites.
      - **cryptocurrency/**,**investment/**, **online_shopping_english/**, **online_shopping_german/**, **online_shopping_japanese/**, **technical_support/**: Follow the same structure as `legitimate_websites/cryptocurrency/`, containing respective data.
  - **gpt-3.5_results/**: Experimental results with GPT-3.5 for LLM.
    - **legitimate_websites/**: Contains directories related to different types of legitimate websites.
      - **cryptocurrency/**,**investment/**, **online_shopping_english/**, **online_shopping_german/**, **online_shopping_japanese/**, **technical_support/**: Follow the same structure as `geminipro_results/legitimate_websites/cryptocurrency/`, containing respective data.
    - **scam_websites/**: Contains directories related to different types of scam websites.
      - **cryptocurrency/**,**investment/**, **online_shopping_english/**, **online_shopping_german/**, **online_shopping_japanese/**, **technical_support/**: Follow the same structure as `geminipro_results/legitimate_websites/cryptocurrency/`, containing respective data.
  - **gpt-4_results/**: Experimental results with GPT-4 for LLM.
    - **legitimate_websites/**: Contains directories related to different types of legitimate websites.
      - **cryptocurrency/**,**investment/**, **online_shopping_english/**, **online_shopping_german/**, **online_shopping_japanese/**, **technical_support/**: Follow the same structure as `geminipro_results/legitimate_websites/cryptocurrency/`, containing respective data.
    - **scam_websites/**: Contains directories related to different types of scam websites.
      - **cryptocurrency/**,**investment/**, **online_shopping_english/**, **online_shopping_german/**, **online_shopping_japanese/**, **technical_support/**: Follow the same structure as `geminipro_results/legitimate_websites/cryptocurrency/`, containing respective data.
- **evaluation_dissertation/**: Evaluation results used for the dissertation analysis, focusing on comparing model performance (GPT-3.5, GPT-4o, and GPT-5-mini) across cryptocurrency datasets and prompt iterations. The structure mirrors the main `evaluation/` directory but includes organised results for both scam and legitimate cryptocurrency website subsets, divided by model version and prompt configuration.
  - **gpt-3.5_results/**: Experimental results with GPT-3.5 for LLM.
    - **legitimate_websites/**: Contains directories related to different types of legitimate websites.
      - **old_dataset/**, **new_dataset/**: Contain baseline results using the original and updated datasets.
      - **old_dataset_prompt1/**, **old_dataset_prompt2/**, **new_dataset_prompt1/**, **new_dataset_prompt2/**: Contain evaluation outputs for iterative prompt updates during testing.
    - **scam_websites/**: Contains directories related to different types of scam websites.
      - **old_dataset/**, **new_dataset/**, **old_dataset_prompt1/**, **old_dataset_prompt2/**, **new_dataset_prompt1/**, **new_dataset_prompt2/**: Follow the same structure as `legitimate_websites/`, containing respective data.
  - **gpt-4o_results/**: Experimental results with GPT-4o for LLM.
    - **legitimate_websites/**: Contains directories related to different types of legitimate websites.
      - **old_dataset/**, **old_dataset_prompt2/**, **new_dataset/**, **new_dataset_prompt2/**: Contain evaluation results for the refined prompt version.
    - **scam_websites/**: Contains directories related to different types of scam websites.
      - **old_dataset/**, **old_dataset_prompt2/**, **new_dataset/**, **new_dataset_prompt2/**: Follow the same structure as `legitimate_websites/`, containing respective data.
  - **gpt-5-mini_results/**: Experimental results with GPT-5-mini for LLM.
    - **legitimate_websites/**: Contains directories related to different types of legitimate websites.
      - **old_dataset/**, **old_dataset_prompt2/**, **new_dataset/**, **new_dataset_prompt2/**: Contain evaluation results for the refined prompt version.
    - **scam_websites/**: Contains directories related to different types of scam websites.
      - **old_dataset/**, **old_dataset_prompt2/**, **new_dataset/**, **new_dataset_prompt2/**: Follow the same structure as `legitimate_websites/`, containing respective data.
  - `eval_metrics.py`: Python script for computing and comparing evaluation metrics (e.g., accuracy, precision, recall, F1-score) across_

- **prompt/**: List of full prompts used in the paper.
  - `prompt_template.txt`: Prompt template used for analysis of scam websites in the proposed system.
  - `single-turn_prompt.txt`:Prompt used in the system for comparative evaluation.

- **system/**: Source code for the proposed system in the paper.  
  - **content/**: The HTML content that the system saves when analyzing scam websites.  
  - **logs/**: The logs from the execution of the proposed system.  
  - **results/**: The results output by the proposed system.  
  - **screenshots/**: The screenshots that the proposed system saves when analyzing scam websites.  
  - `.env`: Environment configuration file containing API keys and system variables.  
  - `app.py`: Main application script that runs the ScamFerret pipeline and processes website evaluations.  
  - `docker-compose.yml`: Docker Compose configuration file for running the system in a containerized environment.  
  - `Dockerfile`: Docker build configuration file.  
  - `requirements.txt`: List of Python dependencies required to run the system.  
  - `new_dataset.txt`: List of scam and legitimate websites used for evaluation in the new dataset.  
  - `old_dataset.txt`: List of scam and legitimate websites used for evaluation in the old dataset.  
  - `legit_new_dataset.txt`: Subset of legitimate websites from the new dataset.  
  - `legit_old_dataset.txt`: Subset of legitimate websites from the old dataset.  
  - `scam_new_dataset.txt`: Subset of scam websites from the new dataset.  
  - `scam_old_dataset.txt`: Subset of scam websites from the old dataset.  


- **README.md**: This readme file.


## Project Setup and Execution

This project implements the proposed system using Azure OpenAI Service and LangChain

### 1. Navigate to the system directory
Before starting the setup process, navigate to the system directory in your terminal:

```
cd /path/to/system
```

Replace `/path/to/system` with the actual path to your project's system directory.

### 2. Create a .env file

Create a .env file in the project's root directory with the following content:

```
LOG_DIR="/app/logs/"
SAVE_CONTENT_DIR="/app/content"
SAVE_SCREENSHOT_DIR="/app/screenshots"
SAVE_LLM_RESPONSE_DIR="/app/results"
GOOGLE_API_KEY="xxxxxxxxxxxxxxx"
OPENAI_API_KEY="xxxxxxxxxxxxxxx"
OPENAI_API_TYPE="azure"
OPENAI_API_VERSION="2023-12-01-preview"
OPENAI_API_BASE="https://xxxxxxxxxxxxxxx.openai.azure.com/"
TAVILY_API_KEY="xxxxxxxxxxxxxxx"
LANGCHAIN_TRACING_V2="true"
LANGCHAIN_ENDPOINT="https://api.smith.langchain.com"
LANGCHAIN_API_KEY="xxxxxxxxxxxxxxx"
TWITTER_BEARER_TOKEN="xxxxxxxxxxxxxxx"
REDDIT_CLIENT_ID="xxxxxxxxxxxxxxx"
REDDIT_CLIENT_SECRET="xxxxxxxxxxxxxxx"
TARGET_URL_FILE="./sample_urls.txt"
ANALYSIS_LLM_TYPE="gpt-35-turbo"
```

Note: These API keys are sensitive information. Replace them with your own API keys.

### 3. Build the Docker image

Navigate to the project's root directory in your terminal and run the following command to build the Docker image:

```
docker compose build
```

### 4. Start the application

After the build is complete, start the application with the following command:

```
docker compose up -d
```

The `-d` option runs the container in detached mode, starting it in the background.

### 5. Stop the application

To stop the application, run:

```
docker compose down
```

This command stops and removes the containers created by docker compose up.
By following these steps, you can easily start and stop the application using Docker.


## Reference
Please consider citing our paper:
```
@inproceedings{nakano25dimva,
  author       = {Hiroki Nakano and
                  Takashi Koide and
                  Daiki Chiba},
  title        = {ScamFerret: Detecting Scam Websites Autonomously with Large Language Models},
  booktitle    = {Detection of Intrusions and Malware, and Vulnerability Assessment
                  - 22nd International Conference, {DIMVA} 2025, Graz, Austria, July
                  9-11, 2025, Proceedings},
  publisher    = {Springer},
  year         = {2025},
}
```
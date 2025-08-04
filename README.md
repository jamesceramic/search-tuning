# Search Result Evaluation System

This system evaluates search results using an LLM (Qwen models) for multiple metrics.

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Create `models.json` file:
```bash
python create_models_json.py
```

3. Prepare input files:
   - `queries.txt`: One query per line
   - `prompt.txt`: Evaluation prompt for the LLM

4. Edit `config.py` to set:
   - `MODEL`: Which model to use (default: "qwen32")
   - `VLLM_PORT`: Port for vLLM server (default: 8000)
   - `SCORING_PARAMS_PATH`: Path to your scoring parameters file
   - Other paths and parameters as needed

## Usage

1. Start the vLLM server using your existing script (in a separate terminal):
```bash
python your_vllm_server_script.py
```

2. Run the main evaluation script (in another terminal):
```bash
python main.py
```

## Features

- Works with your existing vLLM server script
- Processes queries from `queries.txt`
- Runs each query twice through the search engine
- Evaluates each search result using an LLM
- Scores results on relevance, quality, and trustworthiness
- Saves progress every 10 queries
- Resumes from where it left off if interrupted
- Stores results in `evaluation_results.pkl`
- Health checks to ensure vLLM server is running

## Output Format

The pickle file contains a dictionary where:
- Keys: Query strings
- Values: List of 2 runs, each containing:
  - `num_hits`: Number of search results
  - `hits`: List of evaluated results with:
    - `url`: Result URL
    - `scoring`: Original scoring data from search engine
    - `evaluation`: LLM scores (relevance, quality, trustworthiness)

## Logs

vLLM server logs are saved by your server script to:
- `{model}_stdout.log`
- `{model}_stderr.log`

## Configuration

Edit `config.py` to modify:
- Model selection (MODEL variable)
- Search engine paths
- Scoring parameters
- Temperature and top_p for LLM
- Save intervals
- Number of evaluation runs
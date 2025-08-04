"""config for the search evaluation system."""

import sys

# Model configuration
CONFIG_PATH = "models.json"
MODEL = "qwen32"
MODEL_PATH = ""  # Base path for models (empty if paths in models.json are absolute)
WORKING_PYTHON_PATH = sys.executable
VLLM_PORT = 8000

# Search engine configuration
SEARCH_ENGINE_PATH = "/home/james/ceramic-text-1/build/test_index3"
INDEX_PATH = "/ephemeral/index/4ii.bin"
INDEX_NAME = "/ephemeral/index/M"
BAKED_PATH = "/ephemeral/baked/3re-baked"
SCORING_PARAMS_PATH = "/home/james/search-tuning/params.params"

# File paths
QUERIES_FILE = "queries.txt"
PROMPT_FILE = "prompt.txt"
RESULTS_FILE = "evaluation_results.pkl"

# Processing configuration
SAVE_INTERVAL = 10  # Save results every N queries
NUM_RUNS = 2  # Number of evaluation runs per result

# Model parameters
TEMPERATURE = 0.1
TOP_P = 0.9
MAX_TOKENS = 200

# Output schema for structured generation
OUTPUT_SCHEMA = {
    "type": "object",
    "properties": {
        "relevance": {"type": "integer", "minimum": 0, "maximum": 10},
        "quality": {"type": "integer", "minimum": 0, "maximum": 10},
        "trustworthiness": {"type": "integer", "minimum": 0, "maximum": 10}
    },
    "required": ["relevance", "quality", "trustworthiness"]
}
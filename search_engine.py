"""Interface for the search engine."""

import json
import subprocess
from typing import Dict, Any
from config import (
    SEARCH_ENGINE_PATH, INDEX_PATH, INDEX_NAME, 
    BAKED_PATH, SCORING_PARAMS_PATH
)


def execute_search(query: str) -> Dict[str, Any]:
    """Execute a search query and return results."""
    search_cmd = (
        f"{SEARCH_ENGINE_PATH} -ii {INDEX_PATH} -in {INDEX_NAME} "
        f"-b {BAKED_PATH} -p {SCORING_PARAMS_PATH} "
        f"-s 1 -j 1 -n 1 -q \"{query}\""
    )
    
    try:
        result = subprocess.run(
            search_cmd, 
            shell=True, 
            capture_output=True, 
            timeout=30
        )
        
        stdout_data = result.stdout.decode()
        
        # Extract JSON from output
        first_brace = stdout_data.find("{")
        if first_brace != -1:
            stdout_data = stdout_data[first_brace:stdout_data.rfind("}") + 1]
        
        return json.loads(stdout_data)
    
    except subprocess.TimeoutExpired:
        print(f"Search timeout for query: {query}")
        return {"num_hits": 0, "hits": []}
    except json.JSONDecodeError as e:
        print(f"JSON decode error for query '{query}': {e}")
        return {"num_hits": 0, "hits": []}
    except Exception as e:
        print(f"Search error for query '{query}': {e}")
        return {"num_hits": 0, "hits": []}
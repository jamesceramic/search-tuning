"""Handle data persistence with pickle files."""

import pickle
import os
from typing import Dict, Any, List
from config import QUERIES_FILE, PROMPT_FILE, RESULTS_FILE


def load_results(filepath: str = RESULTS_FILE) -> Dict[str, Any]:
    """Load existing results from pickle file."""
    if os.path.exists(filepath):
        try:
            with open(filepath, 'rb') as f:
                return pickle.load(f)
        except Exception as e:
            print(f"Error loading pickle file: {e}")
            return {}
    return {}


def save_results(results: Dict[str, Any], filepath: str = RESULTS_FILE) -> None:
    """Save results to pickle file."""
    try:
        with open(filepath, 'wb') as f:
            pickle.dump(results, f)
    except Exception as e:
        print(f"Error saving pickle file: {e}")


def load_queries(filepath: str = QUERIES_FILE) -> List[str]:
    """Load queries from text file."""
    try:
        with open(filepath, 'r') as f:
            return [line.strip() for line in f if line.strip()]
    except Exception as e:
        print(f"Error loading queries: {e}")
        return []


def load_prompt(filepath: str = PROMPT_FILE) -> str:
    """Load evaluation prompt from text file."""
    try:
        with open(filepath, 'r') as f:
            return f.read().strip()
    except Exception as e:
        print(f"Error loading prompt: {e}")
        return "Evaluate the search result for relevance, quality, and trustworthiness."
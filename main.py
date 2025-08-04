"""Main evaluation loop for search results."""

import time
import sys
import requests
from typing import Dict, Any, List
from config import SAVE_INTERVAL, NUM_RUNS, VLLM_PORT
from data_handler import load_results, save_results, load_queries, load_prompt
from search_engine import execute_search
from llm_evaluator import load_evaluator, evaluate_result


def check_vllm_health(port: int = VLLM_PORT, timeout: int = 5) -> bool:
    """Check if vLLM server is healthy."""
    try:
        response = requests.get(
            f"http://localhost:{port}/health", 
            timeout=timeout
        )
        return response.status_code == 200
    except:
        return False


def process_query(query: str, evaluator: Dict[str, Any]) -> List[Dict[str, Any]]:
    """Process a single query with multiple runs."""
    runs_results = []
    
    for run in range(NUM_RUNS):
        print(f"  Run {run + 1}/{NUM_RUNS}")
        
        # Execute search
        search_results = execute_search(query)
        
        # Process each hit
        evaluated_hits = []
        for i, hit in enumerate(search_results.get("hits", [])):
            print(f"    Evaluating result {i + 1}/{len(search_results['hits'])}")
            
            # Evaluate the hit
            scores = evaluate_result(evaluator, query, hit)
            
            # Store result
            evaluated_hit = {
                "url": hit.get("URL", ""),
                "scoring": hit.get("scoring", {}),
                "evaluation": scores
            }
            evaluated_hits.append(evaluated_hit)
        
        runs_results.append({
            "num_hits": search_results.get("num_hits", 0),
            "hits": evaluated_hits
        })
    
    return runs_results


def main():
    """Main evaluation loop."""
    print("Loading configuration...")
    
    # Check if vLLM server is running
    if not check_vllm_health():
        print(f"ERROR: vLLM server is not running on port {VLLM_PORT}")
        print(f"Please start it first with your vLLM server script")
        sys.exit(1)
    
    print("vLLM server is running and healthy")
    
    # Load existing results
    results = load_results()
    print(f"Loaded {len(results)} existing results")
    
    # Load queries and prompt
    queries = load_queries()
    prompt = load_prompt()
    print(f"Loaded {len(queries)} queries")
    
    # Initialize evaluator
    print("Initializing LLM evaluator...")
    evaluator = load_evaluator(prompt)
    
    # Process queries
    processed_count = 0
    for i, query in enumerate(queries):
        # Skip if already processed
        if query in results:
            print(f"Skipping already processed query: {query}")
            continue
        
        print(f"\nProcessing query {i + 1}/{len(queries)}: {query}")
        
        try:
            # Process the query
            query_results = process_query(query, evaluator)
            results[query] = query_results
            processed_count += 1
            
            # Save periodically
            if processed_count % SAVE_INTERVAL == 0:
                print(f"Saving results after {processed_count} queries...")
                save_results(results)
        
        except Exception as e:
            print(f"Error processing query '{query}': {e}")
            continue
    
    # Final save
    print("\nSaving final results...")
    save_results(results)
    print(f"Evaluation complete. Processed {processed_count} new queries.")


if __name__ == "__main__":
    main()
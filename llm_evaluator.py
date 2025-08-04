"""LLM evaluator for search results."""

import os
import json
from typing import Dict, Any
from openai import OpenAI
from config import CONFIG_PATH, MODEL, MODEL_PATH, VLLM_PORT, TEMPERATURE, TOP_P, MAX_TOKENS, OUTPUT_SCHEMA


def load_evaluator(prompt: str) -> Dict[str, Any]:
    """Load the LLM evaluator configuration and client."""
    # Load model config
    with open(CONFIG_PATH, 'r') as f:
        config = json.load(f)
    
    if MODEL not in config:
        raise ValueError(f"Model '{MODEL}' not found in {CONFIG_PATH}")
    
    model_config = config[MODEL]
    model_path = os.path.join(MODEL_PATH, model_config["model"]) if MODEL_PATH else model_config["model"]
    
    # Create OpenAI client for vLLM
    client = OpenAI(
        base_url=f"http://localhost:{VLLM_PORT}/v1",
        api_key="dummy"  # vLLM doesn't need a real API key
    )
    
    return {
        "client": client,
        "model": model_path,
        "prompt": prompt
    }


def evaluate_result(evaluator: Dict[str, Any], query: str, result: Dict[str, Any]) -> Dict[str, int]:
    """Evaluate a single search result for a query."""
    eval_prompt = f"""Query: {query}

Search Result:
Title: {result.get('TITLE', '')}
URL: {result.get('URL', '')}
Body: {result.get('BODY', '')}

Please evaluate this search result according to the criteria in your instructions."""
    
    try:
        # Note: vLLM with Qwen models supports thinking mode through extra_body
        response = evaluator["client"].chat.completions.create(
            model=evaluator["model"],
            messages=[
                {"role": "system", "content": evaluator["prompt"]},
                {"role": "user", "content": eval_prompt}
            ],
            temperature=TEMPERATURE,
            top_p=TOP_P,
            max_tokens=MAX_TOKENS,
            response_format={
                "type": "json_schema",
                "json_schema": {
                    "name": "evaluation",
                    "schema": OUTPUT_SCHEMA
                }
            },
            extra_body={
                "guided_decoding_backend": "outlines"  # Enable structured output
            }
        )
        
        # Parse the JSON response
        response_text = response.choices[0].message.content
        scores = json.loads(response_text)
        
        return {
            "relevance": scores["relevance"],
            "quality": scores["quality"],
            "trustworthiness": scores["trustworthiness"]
        }
    
    except Exception as e:
        print(f"Evaluation error: {e}")
        return {"relevance": 0, "quality": 0, "trustworthiness": 0}
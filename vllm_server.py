import subprocess
import os
import sys
import time
from config import CONFIG_PATH, MODEL, WORKING_PYTHON_PATH, MODEL_PATH, VLLM_PORT
import json

def start_vllm_server():
    # Load config
    with open(CONFIG_PATH) as f:
        config = json.load(f)
    model_config = config[MODEL]
    model_path = os.path.join(MODEL_PATH, model_config.get("model"))
    tensor_parallel_size = len(model_config.get("gpus"))
    memory_util = model_config.get("memory_util")
    max_seq_len = model_config.get("max_seq_len")

    gpu_str = ",".join(map(str, model_config.get("gpus")))
    command = [
        WORKING_PYTHON_PATH,
        "-m",
        "vllm.entrypoints.openai.api_server",
        "--model",
        model_path,
        "--host",
        "0.0.0.0",
        "--port",
        str(VLLM_PORT),
        "--device",
        "cuda",
        "--tensor-parallel-size",
        str(tensor_parallel_size),
        "--gpu_memory_utilization",
        str(memory_util)
    ]
    if max_seq_len:
        command.append("--max_model_len")
        command.append(str(max_seq_len))

    env = os.environ.copy()
    env["CUDA_VISIBLE_DEVICES"] = gpu_str

    print(f"[start_vllm_server] Starting vLLM server for '{MODEL}' with command: {' '.join(command)}")
    stdout_file = open(f"{MODEL}_stdout.log", "w")
    stderr_file = open(f"{MODEL}_stderr.log", "w")
    process = subprocess.Popen(
        command,
        env=env,
        stdout=stdout_file,
        stderr=stderr_file,
        preexec_fn=None
    )
    return process

if __name__ == "__main__":
    process = start_vllm_server()
    print(f"[main] vLLM server started for '{MODEL}' on port {VLLM_PORT} with PID {process.pid}.")
    try:
        # Wait for the subprocess to exit (or until killed)
        while True:
            ret = process.poll()
            if ret is not None:
                print(f"[main] vLLM server process exited with code {ret}.")
                break
    except KeyboardInterrupt:
        print("[main] KeyboardInterrupt received, terminating vLLM server...")
        process.terminate()
        process.wait()
        print("[main] vLLM server terminated.") 
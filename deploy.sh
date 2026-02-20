# Activate virtual environment
source .venv/bin/activate

# Run vLLM server
vllm serve TinyLlama/TinyLlama-1.1B-Chat-v1.0 \
  --gpu_memory_utilization 0.7 \
  --api_key monkeykey

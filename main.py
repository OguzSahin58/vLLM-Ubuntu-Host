from vllm import LLM, SamplingParams

def main():
    llm = LLM(
        model="TinyLlama/TinyLlama-1.1B-Chat-v1.0",
        gpu_memory_utilization=0.7
    )

    params = SamplingParams(
        max_tokens=128,
        temperature=0.7
    )

    outputs = llm.generate(
        ["How can I learn the C++ Programming langugage?"],
        params
    )

    print(outputs[0].outputs[0].text.strip())

if __name__ == "__main__":
    main()

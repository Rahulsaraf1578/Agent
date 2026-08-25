from smolagents import LiteLLMModel

model = LiteLLMModel(
    model_id="ollama_chat/qwen2:7b",
    api_base="http://127.0.0.1:11434",
    num_ctx=8192,
)

response = model.generate(messages=[{"role": "user", "content": "Explain what an AI agent is in simple terms."}])

print(response)
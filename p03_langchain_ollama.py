from langchain_ollama import OllamaLLM

model = OllamaLLM(model="deepseek-r1:7b")

res = model.stream(input="你是谁，能做什么？")

for chunk in res:
    print(chunk, end="", flush=True)

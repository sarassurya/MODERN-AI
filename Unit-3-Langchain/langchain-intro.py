from langchain_ollama import ChatOllama

model_name = "llama3.2:latest"

llm = ChatOllama(model=model_name)

prompt="what is AI?"

response = llm.invoke(prompt)

print(response.content)
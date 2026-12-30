import os

from azure.identity import DefaultAzureCredential, get_bearer_token_provider
from langchain_openai import ChatOpenAI, OpenAIEmbeddings

token_provider = get_bearer_token_provider(DefaultAzureCredential(), "https://ai.azure.com/.default")

llm = ChatOpenAI(
    model='gpt-5.6-luna',
    base_url=os.environ['AZURE_OPENAI_ENDPOINT'],
    api_key=token_provider,)

embeddings = OpenAIEmbeddings(
    model='text-embedding-3-small',
    base_url=os.environ['AZURE_OPENAI_ENDPOINT'],
    api_key=token_provider,)

if __name__ == "__main__":
    llm_response = llm.invoke("Hey! Introduce yourself and tell what you can do.")
    print(f"LLM Response: {llm_response.content}")

    embedding_response = embeddings.embed_query("Hello, my dog is cute")
    print(f"Embedding Length: {len(embedding_response)}")
    print(f"Embedding Response: {embedding_response[:3]}")

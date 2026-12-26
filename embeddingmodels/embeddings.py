from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv

load_dotenv()

embeddings = OpenAIEmbeddings(
    model = 'text-embedding-3-large',
    dimensions=64
)


texts = [
    "Hello this is Zeeshan",
    "What is your name?",
    "Nice to meet you"
]

vector = embeddings.embed_documents(texts)

print(vector)
# An embedding model is an AI model whose job is to convert data into
# vectors (lists of numbers) that capture useful meaning or relationships.

# Think of it as a translator:

# Text/image/etc. → numbers representing its meaning

# Simple example

# An embedding model receives:

# "How do I learn C++?"

# and produces something like:

# [0.12, -0.43, 0.87, 0.21, ..., 0.56]

from langchain_openai import OpenAIEmbeddings

embeddings = OpenAIEmbeddings(
    model="text-embedding-3-small",  # or "text-embedding-3-large"
    openai_api_key="YOUR_OPENAI_API_KEY",  # replace with your actual OpenAI API key
    dimensions=1536  # The dimension tells you how many numbers are in the vector. For "text-embedding-3-small", it's 1536. For "text-embedding-3-large", it's 3072.
)

vector = embeddings.embed_query("How do I learn C++?")
print(vector)  # This will print the vector representation of the input text


 # text embeding
text = [
    "How do I learn C++?",
    "What is the capital of France?",
    "my name is John Doe"
 ]

vectors = embeddings.embed_documents(text)
print(vectors)  # This will print the vector representations of the input texts



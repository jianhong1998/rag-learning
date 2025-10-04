from example_documents.document_module import pdf_docs
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_ollama import OllamaEmbeddings

# STEP 1: Split the file into multiple chunk
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000, chunk_overlap=200, add_start_index=True
)
all_splits = text_splitter.split_documents(pdf_docs)

print(len(all_splits))


embeddings = OllamaEmbeddings(model="nomic-embed-text:latest")

embedded_vectors = []

for i, document in enumerate(all_splits):
  vector = embeddings.embed_query(document.page_content)
  embedded_vectors.append(vector)

print(len(embedded_vectors))
print(embedded_vectors[0])
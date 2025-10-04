from typing import List
from langchain_core.documents import Document
from langchain_community.document_loaders import PyPDFLoader

documents: List[Document] = [
    Document(
        page_content="Dogs are great companions, known for their loyalty and friendliness.",
        metadata={"source": "mammal-pets-doc"},
    ),
    Document(
        page_content="Cats are independent pets that often enjoy their own space.",
        metadata={"source": "mammal-pets-doc"},
    ),
]



file_path = "./temp/report.pdf"
loader = PyPDFLoader(file_path)

pdf_docs = loader.load()


### CSV
#from langchain_ollama import OllamaEmbeddings
#from langchain_chroma import Chroma
#from langchain_core.documents import Document
#import os
#import pandas as pd

#df = pd.read_csv("wms.csv")
#embeddings = OllamaEmbeddings(model="mxbai-embed-large")

#db_location = "./chrome_langchain_db"
#add_documents = not os.path.exists(db_location)

#if add_documents:
#    documents = []
#    ids = []

#    for i, row in df.iterrows():
#        document = Document(
#            page_content = row["Seção"] + " " + row["Conteúdo"],
#            metadata = {},  # Sem rating e date
#            id = str(i)
#        )
#        ids.append(str(i))
#        documents.append(document)

#vector_store = Chroma(
#    collection_name = "wms_review",
#    persist_directory = db_location,
#    embedding_function = embeddings
#)

#if add_documents:
#    vector_store.add_documents(documents=documents, ids=ids)

#retriver = vector_store.as_retriever(
#    search_kwargs={"k": 5}
#)

### PDF
import pdfplumber
from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma
from langchain_core.documents import Document
import os

pdf_path = "serenatto_cafes_especiais.pdf"
embeddings = OllamaEmbeddings(model="mxbai-embed-large")

db_location = "./chrome_langchain_db"
add_documents = not os.path.exists(db_location)

documents = []
ids = []

if add_documents:
    with pdfplumber.open(pdf_path) as pdf:
        for i, page in enumerate(pdf.pages):
            text = page.extract_text()
            if text and text.strip():
                doc = Document(
                    page_content=text,
                    metadata={"page": i + 1},
                    id=str(i)
                )
                documents.append(doc)
                ids.append(str(i))

vector_store = Chroma(
    collection_name="wms_pdf",
    persist_directory=db_location,
    embedding_function=embeddings
)

if add_documents:
    vector_store.add_documents(documents=documents, ids=ids)

retriver = vector_store.as_retriever(search_kwargs={"k": 5})

import os 
import warnings
from typing import List
# library for envioronment variables
from dotenv import load_dotenv
# library to load pdf file
from langchain_community.document_loaders import PyPDFLoader
# huggingface library for text embedding
from langchain_huggingface import HuggingFaceEmbeddings
# local vector store for similarity
from langchain_community.vectorstores import Chroma
# langchain library for document metadata
from langchain_core.documents import Document
# library for openai llm
from langchain_openai import ChatOpenAI
# library to split text into managable chunks
from langchain.text_splitter import RecursiveCharacterTextSplitter
# library to create pa llm
from langchain.chains.retrieval_qa.base import RetrievalQA

# read variables
load_dotenv()
# prevent tokenizer threads and prevent warnings
os.environ["TOKENIZERS_PARALLELISM"] = "false"
warnings.filterwarnings("ignore")

# function to load pdf 
def loadPDF(file_path:str) -> List[Document]:
    # load pdf from path and return docuemnts
    try:
        loader = PyPDFLoader(file_path)
        documents = loader.load()
        return documents
    # catch missing file related error
    except FileNotFoundError:
        print(f"Error: No such file in {file_path}")
        return []
    # catch other errors
    except Exception as e:
        print(f"PDF file error: {e}")
        return[]

# function split document into managable parts
def splitDocuments(documents: List[Document], chunk_size:int = 500, chunk_overlap: int = 100) -> List[Document]:
    # split to get prefeered target size 
    # split based on paragraph, line, spaces and single character
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size = chunk_size, chunk_overlap = chunk_overlap, separators = ["\n\n", "\n", " ", ""]
    )
    return text_splitter.split_documents(documents)

# function to create local vector store 
def createVectorStore(documents: List[Document], embedding_model: str = "sentence-transformers/all-MiniLM-L6-v2"):
    try:
        # huggingface transformer model for word embeddings
        embeddings = HuggingFaceEmbeddings(model_name = embedding_model)
        # emmbed document embeddings
        return Chroma.from_documents(documents, embeddings)
    # catch vector creation
    except Exception as e:
        print(f"Vector store creation error: {e}")
        return None

# function to create a qa chain model
def createQAChain(vector_store, model: str = "gpt-3.5-turbo"):
    try:
        # use openai chat in low temperature for ground truths
        llm_model = ChatOpenAI(model_name = model, temperature = 0.1)
        # get retriever index and get 3 most relevant similar vector response 
        retriever = vector_store.as_retriever(
            search_type = "similarity", search_kwargs = {"k": 3}
        )
        # return qa chain
        # put all retrieval into single output
        return RetrievalQA.from_chain_type(
            llm = llm_model, chain_type = "stuff", retriever = retriever, return_source_documents = True
        )
    # catch qa creation error
    except Exception as e:
        print(f"Error creating QA chain: {e}")
        return None

# main program loop
def main():
    # pdf file path
    pdf_path = "text.pdf"
    # load pdf pages
    documents = loadPDF(pdf_path)
    # pdf pages not loaded
    if not documents:
        return "Sorry, no docuemnt found..."
    # split documents
    split_docs = splitDocuments(documents)
    # build local vector stores
    vector_store = createVectorStore(split_docs)
    # vector store fail
    if not vector_store:
        return "Sorry, no vector store..."
    # create qa chain
    qa_chain = createQAChain(vector_store)
    # chain creation fail
    if not qa_chain:
        return

    # test question to ask
    test_query = "What is the document trying to say?"
    # create qa chain and ask the question
    try:
        response = qa_chain.invoke({"query": test_query})
        print("Response: ", response["result"])
        print("Source Documents: ")
        # iterate all retireved documents
        for doc in response["source_documents"]:
            # show page where answer found with small chunk
            print(f"Page {doc.metadata.get('page', 'N/A')}: {doc.page_content[:200]}")
    # catch query processing error
    except Exception as e:
        print(f"Error processing query: {e}")

if __name__ == "__main__":
    main()
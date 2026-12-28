from mlflow.utils.file_utils import read_yaml
import streamlit as st
from langchain_nvidia_ai_endpoints import NVIDIAEmbeddings, ChatNVIDIA
from langchain_community.document_loaders import PyPDFDirectoryLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.prompts import ChatPromptTemplate
from langchain_classic.chains.combine_documents import create_stuff_documents_chain
from langchain_core.output_parsers import StrOutputParser
from langchain_community.vectorstores import FAISS
from langchain_classic.chains import create_retrieval_chain
import time

from dotenv import load_dotenv
load_dotenv()
import os, sys

## Load the NVIDIA API KEY
nvidia_api_key = os.getenv('NVIDIA_API_KEY')
if nvidia_api_key is None:
    raise ValueError("NVIDIA_API_KEY environment variable is not set.")

os.environ['NVIDIA_API_KEY'] = nvidia_api_key

llm = ChatNVIDIA(
  model = "qwen/qwen4-35b-a3b",
  api_key = nvidia_api_key,
  temperature = 0.5,
  top_p = 1,
  max_completion_tokens = 1024,
)

def vector_embedding():
    '''
    Create vector embeddings
    '''
    if "vectors" not in st.session_state:
        
        st.session_state.embeddings = NVIDIAEmbeddings()
        st.session_state.loader = PyPDFDirectoryLoader('./data')
        st.session_state.docs = st.session_state.loader.load()

        st.session_state.text_splitter = RecursiveCharacterTextSplitter(chunk_size = 700, chunk_overlap = 50)
        st.session_state.final_documents = st.session_state.text_splitter.split_documents(st.session_state.docs[:30])
        st.session_state.vectors = FAISS.from_documents(st.session_state.final_documents, st.session_state.embeddings)

st.title('NVIDIA NIM Demo')

prompt = ChatPromptTemplate.from_template(
    """
    Answer the questions with accurate response and with context only.
    <context>
    {context}
    <context>
    Questions: {input}
    """
)

prompt1 = st.text_input('Enter your question:')

if st.button('Document Embedding'):
    vector_embedding()
    st.write("FAISS Store DB Ready!")

if prompt1:
    document_chain = create_stuff_documents_chain(llm, prompt)
    retriever = st.session_state.vectors.as_retriever()
    retrieval_chain = create_retrieval_chain()

    start = time.process_time()
    response = retrieval_chain.invoke({'input': prompt1})
    print('response time:', time.process_time() - start)
    st.write(response['answer'])

    with st.expander('Document Similarity Search'):
        for i, doc in enumerate(response['context']):
            st.write(doc.page_content)
            st.write('-' * 20)
import os
import json
from PyPDF2 import PdfReader
from langchain_community.document_loaders import PyPDFLoader, JSONLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
import tkinter as tk
from nanoid import generate
from tkinter import filedialog
from get_vector_db import get_vector_db

COLLECTION_NAME = os.getenv('COLLECTION_NAME', 'uab')

def embed_pdf_file():
    file_path = filedialog.askopenfilename(filetypes=[("PDF Files", "*.pdf")])
    if file_path:
        loader = PyPDFLoader(file_path)
        docs = loader.load()
        text_splitter = RecursiveCharacterTextSplitter(chunk_size=1500, chunk_overlap=100)
        chunks = text_splitter.split_documents(docs)
        db = get_vector_db()
        db.add_documents(chunks)
        print(f"PDF file ({file_path}) was added to the ChromaDB collection [{COLLECTION_NAME}]")

def embed_txt_file():
    files = filedialog.askopenfilenames(filetypes=[("Text Files", "*.txt")])
    if files:
        print(files)
        for file_path in files:
            loader = TextLoader(file_path=file_path, encoding='utf8')
            docs = loader.load()
            db = get_vector_db()
            db.add_documents(docs)
            print(f"{file_path} was embedded into the vector database")

def embeed_json_file():
    file_path = filedialog.askopenfilename(filetypes=[("JSON Files", "*.json")])
    if file_path:
        loader = JSONLoader(file_path=file_path, jq_schema='{"question": .[].question, "answer": .[].answer}', text_content=False)
        docs = loader.load()
        db = get_vector_db()
        db.add_documents(docs)
        print("JSON Docs embedded")

# Create the main window
root = tk.Tk()
root.title("Upload .pdf, .txt, or .json")
root.geometry("300x170")

# Create a button to open the file dialog for PDF
pdf_button = tk.Button(root, text="Upload PDF", command=embed_pdf_file)
pdf_button.pack(pady=10)

# Create a button to open the file dialog for text file
txt_button = tk.Button(root, text="Upload Text File", command=embed_txt_file)
txt_button.pack(pady=10)

# Create a button to open the file dialog for JSON file
json_button = tk.Button(root, text="Upload JSON File", command=embeed_json_file)
json_button.pack(pady=10)

# Run the main event loop
root.mainloop()






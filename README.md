# UAB Chatbot

A retrieval-augmented generation (RAG) chatbot that answers questions about the University of Alabama at Birmingham (UAB). It was built for a machine learning course and is a proof of concept, not an official UAB service.

## Team

This was a team project.

## How it works

1. `ML Project/main.py` collects text and PDF files from uab.edu pages. The collected text pages are in `ML Project/output/pages.zip` and the PDF files in `ML Project/output/pdfs`.
2. `UAB Chatbot/embed.py` splits the PDF files into chunks and stores PDF, text, and JSON content in a Chroma vector database, using `nomic-embed-text` embeddings from Ollama.
3. `UAB Chatbot/application.py` is a Streamlit chat app. It retrieves relevant content from Chroma and answers with a local Mistral model through LangChain and Ollama.

## Run it

You need Python and [Ollama](https://ollama.com).

```bash
ollama pull mistral
ollama pull nomic-embed-text

cd "UAB Chatbot"
pip install -r requirements.txt
cp env.example .env
python embed.py                  # choose files to add to the database
streamlit run application.py
```

## Large files

The prebuilt Chroma database (over 100 MB) and three large PDF files are not in this repository. Run `embed.py` on the collected files to build the database.

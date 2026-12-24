# UAB Chatbot

A retrieval-augmented generation (RAG) chatbot that answers questions about the University of Alabama at Birmingham (UAB). It was built as a machine learning course team project and is a proof of concept, not an official UAB service.

## Team

- Saida Alipanahova ([Saida02](https://github.com/Saida02))
- Omer ([OSquiddy](https://github.com/OSquiddy)), who hosted the original repository

## How it works

1. `scraper/main.py` collects text and PDF files from uab.edu pages.
2. `chatbot/embed.py` splits the PDF files into chunks and stores PDF, text, and JSON content in a Chroma vector database, using `nomic-embed-text` embeddings from Ollama.
3. `chatbot/application.py` is a Streamlit chat app. It retrieves relevant content from Chroma and answers with a local Mistral model through LangChain and Ollama.

## Run it

You need Python and [Ollama](https://ollama.com).

```bash
ollama pull mistral
ollama pull nomic-embed-text

cd chatbot
pip install -r requirements.txt
cp env.example .env
python embed.py                  # choose files to add to the database
streamlit run application.py
```

## What is not included

The scraped UAB pages, the prebuilt vector database, and the UAB logos are left out of this public copy. Run the scraper and `embed.py` to build your own database.

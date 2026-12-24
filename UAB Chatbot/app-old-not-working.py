import os
import dotenv
import streamlit as st
from streamlit_chat import message
import random
import time
import json
import requests
from langchain_community.document_loaders import WebBaseLoader, UnstructuredPDFLoader
from langchain_community.vectorstores import Chroma
from langchain_community import embeddings
from langchain_community.llms import Ollama
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain.text_splitter import CharacterTextSplitter
from PIL import Image

dotenv.load_dotenv()
url = os.getenv('URL', None)
model = "mistral"

def process_input(url, question):
    # model = Ollama(model="mistral")
    pass

def response_generator(response):
    for word in response.split():
        yield word + " "
        time.sleep(0.05)

def response_stream(response):
    word = ""
    for line in response.iter_lines():
        line = line.decode('utf8')
        line = json.loads(line)
        print(line)
        for char in line['response']:
            word += char
            if char in ".,!?;:()[]{}<>\" ":
                yield word
                word = ""
        time.sleep(0.02)

def show_messages():
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

def chat(messages):
    try:
        response = requests.post(
            "http://localhost:11434/api/chat",
            json={"model": model, "messages": messages, "stream": True}
        )
        response.raise_for_status()
        output = ""
        for line in response.iter_lines():
            body = json.loads(line)
            if "error" in body:
                raise Exception(body["error"])
            if body.get("done", False):
                return {"role": "assistant", "content": output}
            output += body.get("message", {}).get("content", "")
    except Exception as e:
        return {"role": "assistant", "content": str(e)}
    
def format_messages_for_summary(messages):
    # Create a single string from all the chat messages
    return '\n'.join(f"{msg['role']}: {msg['content']}" for msg in messages)

def summary(messages):
    sysmessage = "summarize this conversation in 3 words. No symbols or punctuation:\n\n\n"
    combined = sysmessage + messages
    api_message = [{"role": "user", "content": combined}]
    try:
        response = requests.post(
            "http://localhost:11434/api/chat",
            json={"model": model, "messages": api_message, "stream": True},
        )
        response.raise_for_status()
        output = ""
        for line in response.iter_lines():
            body = json.loads(line)
            if "error" in body:
                raise Exception(body["error"])
            if body.get("done", False):
                return output
            # This will append only the content from each message, if available.
            output += body.get("message", {}).get("content", "")
    except Exception as e:
        return str(e)

def main():
    st.markdown("""
    <style>
        img {
                width: 400px;
                margin-bottom: 20px;
            }
    </style>
                """, unsafe_allow_html=True)
    titleImage = Image.open('UAB-color-with-R-standard_FullColor.png')
    st.image(titleImage)
    # st.title("UAB Chatbot")

    backgroundImage = Image.open('uab-logo.png')
    # st.image(backgroundImage)
    
    


    if "messages" not in st.session_state:
        st.session_state.messages = []

    show_messages()    

    if prompt := st.chat_input("Ask a question"):
        with st.chat_message("user"):
            st.markdown(prompt)
        st.session_state.messages.append({ "role": "user", "content": prompt })

        with st.chat_message("assistant"):
            req_url = f"{url}/generate"
            print(json.dumps({"model": model, "prompt": prompt, "stream":True}) )
            response = requests.post(
                req_url,
                json={"model": model, "prompt": prompt, "stream":True}
            )
            print(response, response.status_code)
            if response.status_code == 200:
                chatbot_response = st.write_stream(response_stream(response))
        st.session_state.messages.append({ "role": "assistant", "content": chatbot_response })

if __name__ == "__main__":
    main()
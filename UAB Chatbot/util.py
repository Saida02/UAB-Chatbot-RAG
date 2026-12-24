import json
import dotenv
import streamlit as st
import streamlit_chat as stc
import requests
import time
import os

from application import *

dotenv.load_dotenv()
url = os.getenv('BASE_URL', None)
model = os.getenv('LLM_MODEL', 'mistral')

def rewrite_query(user_input_json, conversation_history, ollama_model):
    user_input = json.loads(user_input_json)["Query"]
    context = "\n".join([f"{msg['role']}: {msg['content']}" for msg in conversation_history[-2:]])
    prompt = f"""Rewrite the following query by incorporating relevant context from the conversation history.
    The rewritten query should:
    
    - Preserve the core intent and meaning of the original query
    - Expand and clarify the query to make it more specific and informative for retrieving relevant context
    - Avoid introducing new topics or queries that deviate from the original query
    - DONT EVER ANSWER the Original query, but instead focus on rephrasing and expanding it into a new query
    
    Return ONLY the rewritten query text, without any additional formatting or explanations.
    
    Conversation History:
    {context}
    
    Original query: [{user_input}]
    
    Rewritten query: 
    """
    data = {
        "model":model,
        "messages":[st.session_state.messages] + {"role": "user", "content": prompt},
        "options": {
            "max_tokens":200,
            "n":1,
            "temperature":0.1,
        },
        "stream": False
    }
    response = requests.post(
        url=f"{url}/chat",
        json=data
    )
    rewritten_query = response.choices[0].message.content.strip()
    return json.dumps({"Rewritten Query": rewritten_query})

def response_stream(response):
    word = ""
    for line in response.iter_lines():
        line = line.decode('utf8')
        line = json.loads(line)
        for char in line['response']:
            word += char
            if char in ".,!?;:()[]{}<>\" ":
                yield word
                word = ""
        time.sleep(0.02)

def simulate_response_stream(response):
    for word in response.split(' '):
        yield word + " "
        time.sleep(0.02)

def show_messages():
    for message in st.session_state.messages:
        if (message["role"] == "user" or message["role"] == "human"):
            prompt = message["content"]
            stc.message(prompt, is_user=True)
        else:
            with st.chat_message(message["role"]):
                st.markdown(message["content"])


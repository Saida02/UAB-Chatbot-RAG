import os
import dotenv
import streamlit as st
import streamlit_chat as stc
from PIL import Image
from langchain.schema.runnable import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_ollama import ChatOllama

from query import *
from util import *

dotenv.load_dotenv()
url = os.getenv('BASE_URL', None)
model = os.getenv('LLM_MODEL', 'mistral')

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

    if "messages" not in st.session_state:
        st.session_state.messages = []

    show_messages()    

    if prompt := st.chat_input("Ask a question"):
        stc.message(prompt, is_user = True)
        st.session_state.messages.append({ "role": "user", "content": prompt })

        with st.chat_message("assistant"):

            vector_store = get_vector_db()


            retriever = vector_store.as_retriever()

            post_rag_template = """Answer the query based only on the knowledge you have about the University of Alabama at Birmingham. 
            - Use the context provided to make your answers as accurate as possible. 
            - Do NOT mention that you have information provided to you, or that you have been given a context. Your answer should come as though you are an expert on the matter. 
            - ONLY answer the question, and do not go into tangents
            - If you feel that you have not done a good job explaining the answer, ONLY then you may recommend that the user search for more information on the university website.
            
            Context: {context}

            Question: {question}

            """

            intermediate_prompt = ChatPromptTemplate.from_template(post_rag_template)
            localModel = ChatOllama(model=model)

            rag_chain = (
                {"context": retriever, "question": RunnablePassthrough()}
                | intermediate_prompt 
                | localModel 
                | StrOutputParser()
            )
            response = rag_chain.invoke(prompt)
            st.write_stream(simulate_response_stream(response))
        st.session_state.messages.append({ "role": "assistant", "content": response })

if __name__ == "__main__":
    main()
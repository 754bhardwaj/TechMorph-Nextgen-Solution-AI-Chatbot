import streamlit as st
from langchain.chat_models import init_chat_model
from langchain_groq import ChatGroq
from langchain_core.output_parsers import StrOutputParser
from langchain_core.messages import HumanMessage,AIMessage
from langchain_core.prompts import ChatPromptTemplate
import os

st.set_page_config(page_title="TechMorph NextGen Solution", page_icon=" ")

st.title("TechMoph Next Gen Solution - AI")
st.markdown("Your Intelligent Virtual Assistant for Instant Support, Automation & Smart Decision-Making.")
st.markdown("Empower your business with 24/7 AI support that responds instantly, improves user experience, and reduces manual workload.")
st.markdown("Connect with TechMoph Next Gen Solution today and deploy your intelligent within hours!")


with st.sidebar:
    st.header("Settings")

    api_key=st.text_input("API Key", type="password",help="GET Free API Key at console.groq.com")

    model_name=st.selectbox(
        "Model",
        ["llama3-8b-8192", "openai/gpt-oss-20b"],
         index=0
    )

    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.rerun()

if "messages" not in st.session_state:
    st.session_state.messages = []

@st.cache_resource
def get_chain(api_key,model_name):
    if not api_key:
        return None
    
    llm=ChatGroq(groq_api_key=api_key,
             model_name=model_name,
             temperature=0.7,
             streaming=True)
    
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a helpful assistant powered by Groq. Answer questions clearly and concisely."),
        ("user", "{question}")
    ])

    chain=prompt| llm | StrOutputParser()

    return chain

chain=get_chain(api_key,model_name)

if not chain:
    st.warning("👆 Please enter your API key in the sidebar to start chatting!")
    st.markdown("[Get your free API key here](https://console.groq.com)")

else:

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.write(message["content"])

    
    if question:= st.chat_input("Ask me anything"):
        st.session_state.messages.append({"role":"user","content":question})
        with st.chat_message("user"):
            st.write(question)

        with st.chat_message("assistant"):
            message_placeholder = st.empty()
            full_response = ""
            
            try:
                for chunk in chain.stream({"question": question}):
                    full_response += chunk
                    message_placeholder.markdown(full_response + "▌")
                
                message_placeholder.markdown(full_response)
                
                # Add to history
                st.session_state.messages.append({"role": "assistant", "content": full_response})
                
            except Exception as e:
                st.error(f"Error: {str(e)}")



st.markdown("---")
st.markdown("### ✅ Key Features")
col1, col2 = st.columns(2)
with col1:
    st.markdown("🌟 1. 24/7 Automated Support")
    st.markdown("🔄 2. Multi-Platform Integration")
with col2:
    st.markdown("📈 3. Analytics & Reporting")
    st.markdown("📚 7. Self-Learning")
    

st.markdown("---")
st.markdown("Let's Grow Together and Guilt a NextGen | Experience TechMorph NextGen Solution")


        


    





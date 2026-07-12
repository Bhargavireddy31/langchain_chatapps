from urllib import response
from dotenv import load_dotenv
from langchain_groq import ChatGroq
import streamlit as st
load_dotenv()
st.title("Groq chat app")
llm = ChatGroq(
    model_name = "llama-3.3-70b-versatile",
    temperature = 0.4
)
question = st.text_area(
    label="Enter your question",
    height=120
)
if st.button("Ask AI"):
    if question.strip() == "":
        st.warning("please enter a question.")
    else:
        with st.spinner("thinking..."):
            response = llm.invoke(question)
        st.success("response")

        st.write(response.content)

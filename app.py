import streamlit as st
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser

import os
from dotenv import load_dotenv

#load env variables
load_dotenv()

#initialize the llm
llm = ChatOpenAI(api_key=os.getenv("OPENAI_API_KEY"), model="gpt-4o", temperature=0.5)

#Define the prompt
prompt = PromptTemplate(
    input_variables= ["code_task"],
    template="""
    You are a professional code assistant . Help the user with the following task:
    {code_task}
    provide clean, well-commented code and explanations if needed
    """
)

# Output parser (converts response to string)
parser = StrOutputParser()

#Create the chain
chain = prompt | llm | parser

#Streamli UI

st.title("Code Assistant")
code_task = st.text_area("Describe your coding task")

if st.button("Generate code"):
    if code_task.strip() == "":
        st.warning("Please enter a task decsription")
    else:
        response = chain.invoke({"code_task" : code_task})
        st.subheader("Assitance Response")
        st.code(response, language="python")


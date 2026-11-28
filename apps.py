# ##THE ARCHITECTURE REQUIREMENTS
# llm
# tools
# agent
# memory
# streaming
# web interface
import os   
import uuid
from dotenv import load_dotenv
load_dotenv()

from langchain_groq import ChatGroq
from langchain_community.utilities import GoogleSerperAPIWrapper
from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver
from langchain_core.tools import tool
import streamlit as st
 

llm=ChatGroq(model='openai/gpt-oss-20b',
             streaming=True,
             api_key=st.secrets["GROQ_API_KEY"])
search=GoogleSerperAPIWrapper(
    serper_api_key=st.secrets["SERPER_API_KEY"]
)
# tools=[search.run]

@tool
def google_search(query: str) -> str:
    """Search Google for current information about a given query."""
    return search.run(query)


tools = [google_search]



# thread_config = {"configurable": {"thread_id": "1"}}

# saving session memory

if 'memory' not in st.session_state:
    st.session_state.memory= InMemorySaver()
    # st.session_state.history=[]


if "thread_id" not in st.session_state:
    st.session_state.thread_id = str(uuid.uuid4())


if 'history' not in st.session_state:
    st.session_state.history = []



agent=create_agent(
    model=llm,
    tools=tools,
    checkpointer=st.session_state.memory,
    system_prompt=(
        "You are Pippa, a helpful AI assistant. "
        "You can search the web using Google when needed. "
        "Provide accurate, clear and useful answers."
    )
)

# BUILDING WEB INTERFACE

print(st.session_state.memory)

st.subheader("Pippa - Answers at the speed of thought")

for message in st.session_state.history:
    role=message['role']
    content=message['content']
    st.chat_message(role).markdown(content)



query=st.chat_input("Asky Pippa anything...")

if query:

    st.chat_message('User').markdown(query)
    st.session_state.history.append({'role':'user','content':query})


res=agent.stream(
                 {'messages':[{'role':'user','content':query}]},
                 {"configurable": {"thread_id": st.session_state.thread_id}},
                 stream_mode='messages'
                 )



ai_container= st.chat_message('AI')
with ai_container:
    space=st.empty()

    message=''
    for chunk in res:
        message+= chunk[0].text
        space.write(message)

# ans=(res['messages'][-1].text)
# st.chat_message('AI').markdown(ans)
    st.session_state.history.append({'role':'AI','content':message})
    
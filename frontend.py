import streamlit as st
from backend import chatbot
from langchain_core.messages import HumanMessage, AIMessage

CONFIG={
        'configurable':{
            'thread_id': 'thread-1'
        }
    }

#session state to store message history
if 'message_history' not in st.session_state:
    st.session_state['message_history'] = []


# {'role':'user','content':'Write a simple chatbot using streamlit.'}

for message in st.session_state['message_history']:
    if message['role'] == 'user':
        with st.chat_message("user"):
            st.text(message['content'])
    else:
        with st.chat_message("assistant"):
            st.text(message['content'])

user_input=st.chat_input('type your message here...')

if user_input:
    # Append user input to message history
    st.session_state['message_history'].append({'role':'user','content':user_input})
    with st.chat_message("user"):
        st.text(user_input)
    # Generate response using the chatbot
    
    response=chatbot.invoke({'message':[HumanMessage(content=user_input)]}, config=CONFIG)
    ai_message=response['message'][-1].content
    st.session_state['message_history'].append({'role':'assistant','content':ai_message})
    with st.chat_message("assistant"):
        st.text(ai_message)

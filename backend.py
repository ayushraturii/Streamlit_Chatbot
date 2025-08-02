from langgraph.graph import StateGraph,START,END
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph.message import add_messages
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage,AIMessage,BaseMessage
from typing import Annotated,TypedDict
from dotenv import load_dotenv

load_dotenv()

# Initialize the Google Generative AI chat model
chat_model = ChatGoogleGenerativeAI(
    model="gemini-1.5-flash",
    temperature=0.2
)

# Define the state graph for the chat application

class ChatState(TypedDict):
    message:Annotated[list[BaseMessage],add_messages]

def chat_node(state:ChatState):
    # Process the chat message and generate a response
    message=state['message']

    response=chat_model.invoke(message)

    return {"message": [response]}

checkpoint_saver=InMemorySaver()

graph= StateGraph(ChatState)

graph.add_node("chat_node",chat_node)

graph.add_edge(START,"chat_node")
graph.add_edge("chat_node",END)

chatbot=graph.compile(checkpointer=checkpoint_saver)





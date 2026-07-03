from typing import Annotated
from typing_extensions import TypedDict

from dotenv import load_dotenv

from langgraph.graph import StateGraph, START
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode, tools_condition
from langgraph.checkpoint.memory import MemorySaver

from langchain_google_genai import ChatGoogleGenerativeAI

from prompts.system_prompts import SYSTEM_PROMPT
from tools.iss_tool import iss_tool
from tools.nasa_tool import nasa_tool
from tools.launch_tool import launch_tool
from langchain_core.messages import SystemMessage
load_dotenv()


# -----------------------
# LLM
# -----------------------

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0,
)

tools = [
    iss_tool,
    nasa_tool,
    launch_tool,
]

llm_with_tools = llm.bind_tools(tools)


# -----------------------
# State
# -----------------------

class State(TypedDict):
    messages: Annotated[list, add_messages]


# -----------------------
# Chatbot Node
# -----------------------

def chatbot(state):

    messages = [

        SystemMessage(content=SYSTEM_PROMPT)

    ] + state["messages"]

    response = llm_with_tools.invoke(messages)

    return {

        "messages":[response]

    }

# -----------------------
# Graph Builder
# -----------------------

builder = StateGraph(State)

builder.add_node("chatbot", chatbot)
builder.add_node("tools", ToolNode(tools))

builder.add_edge(START, "chatbot")

builder.add_conditional_edges(
    "chatbot",
    tools_condition,
)

builder.add_edge(
    "tools",
    "chatbot",
)


# -----------------------
# Memory
# -----------------------

memory = MemorySaver()

graph = builder.compile(
    checkpointer=memory
)
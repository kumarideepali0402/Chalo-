from typing import Annotated, TypedDict
from langchain_core.messages import AnyMessage, SystemMessage
from langgraph.graph import StateGraph, START
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode, tools_condition
from app.llm import get_cheap_llm
from app.tools.mock import search_hotels


class HotelState(TypedDict):
    messages: Annotated[list[AnyMessage], add_messages ]


async def agent(state: HotelState) -> dict:
    message = SystemMessage(content="You are a hotel search agent . ALways  call search_hotels to ge the options then compare the results yourself to answer questions about price or rating")
    llm = get_cheap_llm().bind_tools([search_hotels])
    reply = await llm.ainvoke([message] + state["messages"] )
    return {"messages" : reply}

def build_hotel_agent():
    builder = StateGraph(HotelState)

    builder.add_node("agent", agent)
    builder.add_node("tools", ToolNode([search_hotels]))

    builder.add_edge(START, "agent")
    builder.add_conditional_edges("agent", tools_condition)
    builder.add_edge("tools", "agent")

    return builder.compile()


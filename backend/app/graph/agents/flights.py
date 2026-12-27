from typing import TypedDict, Annotated
from langchain_core.messages import AnyMessage, SystemMessage
from langgraph.graph import StateGraph, START
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode, tools_condition
from app.llm import get_cheap_llm
from app.tools.mock import search_flights


class FlightState(TypedDict):
    messages : Annotated[list[AnyMessage], add_messages]


async def agent(state: FlightState) -> dict:
    llm = get_cheap_llm().bind_tools([search_flights]) 
    reply = await llm.ainvoke(state["messages"])
    return {"messages":[reply]}


def build_flight_agent() :
    builder = StateGraph(FlightState)
    builder.add_node("agent",agent )
    builder.add_node("tools", ToolNode([search_flights]))

    builder.add_edge(START, "agent")
    builder.add_conditional_edges("agent", tools_condition)
    builder.add_edge("tools", "agent")

    return builder.compile()



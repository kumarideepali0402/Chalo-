from typing import TypedDict, Annotated
from langchain_core.messages import AnyMessage, SystemMessage
from langgraph.graph import StateGraph, START
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode, tools_condition
from app.llm import get_cheap_llm
from app.tools.mock import search_activities



class ActivityState(TypedDict):
    messages: Annotated[list[AnyMessage], add_messages]

async def agent(state: ActivityState) -> dict:
    message = SystemMessage(content="call search_activities immediately with the destination, don't ask for more details, then compare the results yourself.")
    llm = get_cheap_llm().bind_tools([search_activities])
    reply = await llm.ainvoke([message]+ state["messages"])
    return {"messages" : reply}

def build_activity_agent():
    builder = StateGraph(ActivityState)

    builder.add_node("agent", agent)
    builder.add_node("tools", ToolNode([search_activities]))

    builder.add_edge(START, "agent")
    builder.add_conditional_edges("agent" , tools_condition )
    builder.add_edge("tools", "agent" )

    return builder.compile()


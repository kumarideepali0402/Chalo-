from langchain_core.messages import HumanMessage
from app.graph.state import TripState
from app.graph.agents.flights import build_flight_agent
from app.graph.agents.hotels import build_hotel_agent
from app.graph.agents.activities import build_activity_agent


flight_agent = build_flight_agent()
hotel_agent = build_hotel_agent()
activity_agent = build_activity_agent()



async def flights_node(state: TripState) -> dict:
    prefs = state["preferences"]
    question= HumanMessage(content=f"What are the flights available for the destination {prefs.destination}")
    result = await flight_agent.ainvoke({"messages": [question]})
    answer = result["messages"][-1].content
    return {"tool_results": {"flights": answer}}

async def hotels_node(state: TripState) -> dict:
    prefs = state["preferences"]
    question = HumanMessage(content=f"What are the hotels available for the destination {prefs.destination}")
    result = await hotel_agent.ainvoke({"messages": [question]})
    answer = result["messages"][-1].content
    return {"tool_results": {"hotels": answer}}

async def activity_node(state: TripState) -> dict:
    prefs = state["preferences"]
    question = HumanMessage(content=f"What are the activities available for the destination {prefs.destination}")
    result = await activity_agent.ainvoke({"messages": [question]})
    answer = result["messages"][-1].content
    return {"tool_results": {"activities": answer}}
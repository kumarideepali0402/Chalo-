from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver
from app.graph.state import TripState
from app.graph.nodes.preference_collector import preference_collector
from app.graph.nodes.itinerary_builder import itinerary_builder
from app.graph.nodes.finalize import finalize
from app.graph.routing import route_after_preferences




def build_graph():
    builder = StateGraph(TripState)

    builder.add_node("preference_collector", preference_collector )
    builder.add_node("itinerary_builder", itinerary_builder)
    builder.add_node("finalize", finalize)



    builder.add_edge(START, "preference_collector") 
    builder.add_conditional_edges("preference_collector", route_after_preferences, ["itinerary_builder", END])
    builder.add_edge("itinerary_builder", "finalize")
    builder.add_edge("finalize", END)
    return builder.compile(checkpointer=InMemorySaver())


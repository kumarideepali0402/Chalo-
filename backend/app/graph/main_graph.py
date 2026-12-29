from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver
from app.graph.state import TripState
from app.graph.nodes.preference_collector import preference_collector
from app.graph.nodes.itinerary_builder import itinerary_builder
from app.graph.nodes.finalize import finalize
from app.graph.routing import route_after_preferences, route_after_budget
from app.graph.nodes.specialists import flights_node, hotels_node, activity_node
from app.graph.nodes.human_approval import human_approval
from app.graph.nodes.budget_checker import budget_checker
from app.graph.nodes.budget_optimizer import budget_optimizer






def build_graph():
    builder = StateGraph(TripState)

    builder.add_node("preference_collector", preference_collector )
    builder.add_node("itinerary_builder", itinerary_builder)
    builder.add_node("finalize", finalize)
    builder.add_node("flights", flights_node)
    builder.add_node("hotels", hotels_node)
    builder.add_node("activities", activity_node)
    builder.add_node("human_approval", human_approval)
    builder.add_node("budget_checker", budget_checker)
    builder.add_node("budget_optimizer", budget_optimizer)




    builder.add_edge(START, "preference_collector") 
    builder.add_conditional_edges("preference_collector", route_after_preferences, ["flights", "hotels", "activities", END])
    builder.add_edge(["flights", "hotels", "activities"], "itinerary_builder")
    builder.add_edge("itinerary_builder", "budget_checker")
    builder.add_conditional_edges("budget_checker", route_after_budget,["human_approval", "budget_optimizer" ] )
    builder.add_edge("budget_optimizer", "itinerary_builder")

    builder.add_edge("finalize", END)
    return builder.compile(checkpointer=InMemorySaver())


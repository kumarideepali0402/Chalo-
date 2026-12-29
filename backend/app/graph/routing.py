from langgraph.graph import END
from app.graph.state import TripState

def route_after_preferences(state: TripState) -> str | list[str]:
    if (state["missing_info"]): return END
    return ["flights", "hotels", "activities"]     



def route_after_budget(state: TripState) -> str:
    revision_count = state["revision_count"] 
    budget_feedback = state["budget_feedback"]
    if budget_feedback is not None and revision_count <=2:  return "itinerary_builder"
    else: return "human_approval"
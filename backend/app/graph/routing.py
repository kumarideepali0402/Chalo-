from langgraph.graph import END
from app.graph.state import TripState

def route_after_preferences(state: TripState) -> str | list[str]:
    if (state["missing_info"]): return END
    return ["flights", "hotels", "activities"]     

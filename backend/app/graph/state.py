
from typing import TypedDict, Annotated
from langchain_core.messages import AnyMessage
from langgraph.graph.message import add_messages
from app.graph.models import Preferences, Itinerary


def merge_preferences(old: Preferences, new: Preferences) -> Preferences:
    if old is None: 
        return new
    updates = new.model_dump(exclude_none=True)
    updates["dietary_needs"] = list(dict.fromkeys(old.dietary_needs + new.dietary_needs))
    return old.model_copy(update=updates)

def merge_results(old: dict, new: dict) -> dict :
    if not old: return new
    merged = {**old, **new }
    return merged



class TripState(TypedDict):
    messages: Annotated[list[AnyMessage], add_messages]
    preferences: Annotated[Preferences, merge_preferences]
    missing_info: list[str]
    itinerary: Itinerary | None
    tool_results: Annotated[dict, merge_results]
    budget_feedback: str | None
    revision_count: int
    
    


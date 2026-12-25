from langchain_core.messages import SystemMessage
from app.llm import get_strong_llm
from app.graph.state import TripState, Itinerary


def itinerary_builder(state: TripState) -> dict:
    prefs = state["preferences"]
    system = SystemMessage(content=f"Plan a {prefs.num_days}-day trip to {prefs.destination} within a budget of {prefs.budget} in {prefs.currency or 'INR'} as per their vibe {prefs.vibe or 'balanced'} and dietary needs {prefs.dietary_needs or 'none'}. give exactly that many days, with an estimated cost for each activity, and keep the total within the budget.")
    llm = get_strong_llm().with_structured_output(Itinerary)
    itinerary = llm.invoke([system] + state["messages"])

    return {"itinerary": itinerary}

from langchain_core.messages import SystemMessage
from app.llm import get_strong_llm
from app.graph.state import TripState, Itinerary


def itinerary_builder(state: TripState) -> dict:
    prefs = state["preferences"]
    results = state.get("tool_results", {})
    system = SystemMessage(content=(
        f"Plan a {prefs.num_days}-day trip to {prefs.destination} "
        f"within a budget of {prefs.budget} {prefs.currency or 'INR'}. "
        f"Trip style: {prefs.vibe or 'balanced'}. "
        f"Dietary needs: {prefs.dietary_needs or 'none'}. "
        f"Number of travellers: {prefs.group_size or 1}.\n\n"
        f"Flight options:\n{results.get('flights', 'none')}\n\n"
        f"Hotel options:\n{results.get('hotels', 'none')}\n\n"
        f"Activity options:\n{results.get('activities', 'none')}\n\n"
        "Choose flights and a hotel only from the options above. "
        "Flight prices are per person and one way. Hotel prices are per room per night. "
        "List the flight and the hotel check-in as activities on day 1. "
        "Give exactly the requested number of days, with an estimated cost for each activity. "
        "Each estimated_cost is the total for all travellers. "
        "The flight cost is price x travellers x 2 (return). "
        "The hotel check-in cost is price x rooms x nights. "
        "Never put 0 for the flight or the hotel. "
                "Keep the total within the budget by choosing cheaper options or fewer paid activities. "
        "Never lower a listed price or leave out flights, hotel or meals to fit. "
        "If the trip cannot fit, show the real cost even though it is over budget."
        f"\n\n{state.get('budget_feedback') or ''}"
    ))
    llm = get_strong_llm().with_structured_output(Itinerary)
    itinerary = llm.invoke([system] + state["messages"])
    itinerary.total_estimated_cost = sum(
     a.estimated_cost for day in itinerary.days for a in day.activities
    )

    return {"itinerary": itinerary}

from app.graph.state import TripState


def budget_checker(state: TripState):
    budget = state["preferences"].budget
    estimated_cost = state["itinerary"].total_estimated_cost

    if(budget is not None and estimated_cost > budget):
        return {
            "budget_feedback": f"The estimated cost of itinerary is exceeding by {estimated_cost - budget}, bring it inside the budget",
            "revision_count": state.get("revision_count", 0) +1
        }

    return {
            "budget_feedback": None,
            "revision_count": 0
        }

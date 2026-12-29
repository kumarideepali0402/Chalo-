from app.graph.state import TripState

def budget_optimizer(state: TripState) -> dict:
    activities = [a for day in state["itinerary"].days for a in day.activities if a.estimated_cost > 0]
    expensive = sorted(activities, key = lambda a: a.estimated_cost, reverse=True)[:3]
    items = ", ".join(f"{a.name} ({a.estimated_cost})" for a in expensive)
    return {"budget_feedback": state["budget_feedback"] + f". Find cheaper options for: {items}"}

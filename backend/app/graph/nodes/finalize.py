from langchain_core.messages import AIMessage
from app.graph.state import TripState


def finalize(state: TripState) -> dict:
    itinerary = state["itinerary"]
    lines = [f"A trip to {itinerary.destination}"]


    
    for day in itinerary.days:
        lines.append(f"Day{day.day_number} : {day.title}")
        

        for activity in day.activities:
            lines.append(f"  {activity.time}   {activity.name}   {activity.estimated_cost}")


    lines.append(f"Total: {itinerary.total_estimated_cost}")
    text = "\n".join(lines)

    return { "messages" : [AIMessage(content=text)]}

    

    

    


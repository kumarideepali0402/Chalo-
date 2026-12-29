from typing import Literal
from langchain_core.messages import HumanMessage
from langgraph.graph import END
from langgraph.types import interrupt, Command
from app.graph.state import TripState


def human_approval(state: TripState) -> Command[Literal["finalize", "preference_collector", "__end__"]]:
    answer = interrupt({
               "question": (
            ("WARNING: this plan is over your budget.\n" if state.get("budget_feedback") else "")
            + "Type 'approve', 'cancel', or describe the change you want"
        ),
        "itinerary": state["itinerary"].model_dump()
    })

    choice = answer.strip().lower()

    if (choice == "approve"):
        return Command(goto="finalize")
    if (choice == "cancel"):
        return Command(goto=END)
    return Command(
        goto="preference_collector",
        update={"messages": [HumanMessage(content=answer)]}
    )
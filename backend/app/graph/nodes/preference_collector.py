from langchain_core.messages import AIMessage, SystemMessage
from app.llm import get_cheap_llm
from app.graph.state import TripState, merge_preferences
from app.graph.models import Preferences 


REQUIRED = ["destination", "num_days", "budget"]

def compute_missing(prefs):
    missing = []
    for i in REQUIRED:
        if i not in prefs:
            missing.append(i)
    return missing

ACTIONS = {
    "destination": "where you'd like to go?",
    "num_days": "how many days",
    "budget": "your total budget"
} 

def build_question(missing):
    if len(missing) == 0: return ""; 
    message = "Could you tell me"

    for miss in missing:
            message += ACTIONS[miss]
            

    return message.join(',') + '?'

 preference_collector(state: TripState) -> dict:




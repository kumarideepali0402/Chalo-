from langchain_core.messages import AIMessage, SystemMessage
from app.llm import get_cheap_llm
from app.graph.state import TripState, merge_preferences
from app.graph.models import Preferences 


REQUIRED = ["destination", "num_days", "budget"]

def compute_missing(prefs):
    missing = []
    for i in REQUIRED:
        if not getattr(prefs, i):
            missing.append(i)
    return missing

ACTIONS = {
    "destination": "where you'd like to go",
    "num_days": "how many days",
    "budget": "your total budget"
} 

def build_question(missing):
    if len(missing) == 0: return ""
    message = "Could you tell me "
    message_list = []

    for miss in missing:
            message_list.append(ACTIONS[miss])
            

    return message + (', ').join(message_list) + '?'

def preference_collector(state: TripState) -> dict:
     system = SystemMessage(content="Extract where the user wants to go, what's the budget, how many people will be travelling and the details about the Trip and do not guess anything")

     llm = get_cheap_llm().with_structured_output(Preferences)

     extracted = llm.invoke([system] + state["messages"])
     combined_preferences =  merge_preferences(state.get("preferences") , extracted )
     missing =compute_missing(combined_preferences)

     update =  {"preferences": extracted,
             "missing_info": missing,
             "budget_feedback": None,
             "revision_count": 0}

     if missing: 
          update["messages"] = [AIMessage(content=build_question(missing))]

     return update




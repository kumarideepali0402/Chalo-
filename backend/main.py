from app.config import settings
from app.graph.state import TripState
from langgraph.graph import StateGraph, START, END
from langchain.chat_models import init_chat_model


llm = init_chat_model(
    f"openai:{settings.llm_model}",
    base_url=settings.llm_base_url,
    api_key=settings.openai_api_key,
)



def chat_node(state: TripState):
    response = llm.invoke(state["messages"])
    return {"messages" : [response]}

def main():
    result = graph.invoke({"messages":[("user", "Suggest one weekend trip from Delhi in one sentence")]})
    print(result["messages"][-1].content)


builder=StateGraph(TripState)
builder.add_node("chat", chat_node)
builder.add_edge(START, "chat")
builder.add_edge("chat", END)
graph = builder.compile()




if __name__ == "__main__":
    main()

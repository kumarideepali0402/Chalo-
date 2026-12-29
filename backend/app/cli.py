import asyncio
from langchain_core.messages import HumanMessage
from app.graph.main_graph import build_graph
from langgraph.types import Command

def show_plan(plan):
    for day in plan["days"]:
        print(f"\nDay {day['day_number']}: {day['title']}")
        for a in day["activities"]:
            print(f"  {a['time']}  {a['name']} ({a['estimated_cost']})")
    print(f"\nTotal: {plan['total_estimated_cost']}")

async def main():
    graph = build_graph()
    config = {"configurable" : {"thread_id" : "1"}}

    while True:
        text = input("You: ")
        if (text == "quit"):
            break
        result = await graph.ainvoke({"messages": [HumanMessage(content=text)]},config)
        # print("Agent:", result["messages"][-1].content )
        reply = ""
        while "__interrupt__" in result:
            payload = result["__interrupt__"][0].value
            show_plan(payload["itinerary"])
            print(payload["question"])
            reply = input("You: ")
            result = await graph.ainvoke(Command(resume=reply), config)

        if reply.strip().lower() == "cancel":
            print("Agent: Okay, trip cancelled")
        else:
            print("Agent:", result["messages"][-1].content)




if __name__ == "__main__":
    asyncio.run(main())


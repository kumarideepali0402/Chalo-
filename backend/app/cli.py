import asyncio
from langchain_core.messages import HumanMessage
from app.graph.main_graph import build_graph


async def main():
    graph = build_graph()
    config = {"configurable" : {"thread_id" : "1"}}

    while True:
        text = input("You: ")
        if (text == "quit"):
            break
        result = await graph.ainvoke({"messages": [HumanMessage(content=text)]},config)
        print("Agent:", result["messages"][-1].content )


if __name__ == "__main__":
    asyncio.run(main())


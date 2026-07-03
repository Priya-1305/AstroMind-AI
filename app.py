from langchain_core.messages import HumanMessage

from graph.astro_graph import graph


config = {
    "configurable": {
        "thread_id": "astro-session"
    }
}


print("=" * 60)
print("🌌 AstroMind")
print("Type exit to quit")
print("=" * 60)


while True:

    question = input("\nYou : ")

    if question.lower() == "exit":
        break

    response = graph.invoke(
        {
            "messages": [
                HumanMessage(content=question)
            ]
        },
        config=config,
    )

    print("\n🤖 AstroMind:\n")

    print(response["messages"][-1].content)
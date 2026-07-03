from langchain_core.messages import HumanMessage

from graph.astro_graph import graph


config = {
    "configurable": {
        "thread_id": "astro-session"
    }
}


while True:

    question = input("You : ")

    if question.lower() == "exit":
        break

    for event in graph.stream(
        {
            "messages": [
                HumanMessage(content=question)
            ]
        },
        config=config,
        stream_mode="values"
    ):

        event["messages"][-1].pretty_print()
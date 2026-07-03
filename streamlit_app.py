import streamlit as st

from langchain_core.messages import HumanMessage

from graph.astro_graph import graph


config = {

    "configurable":{

        "thread_id":"streamlit"

    }

}


st.set_page_config(
    page_title="AstroMind",
    page_icon="🌌"
)

st.title("🌌 AstroMind")

question = st.chat_input(
    "Ask anything about Space..."
)

if question:

    st.chat_message("user").write(question)

    response = graph.invoke(

        {

            "messages":[

                HumanMessage(content=question)

            ]

        },

        config=config

    )

    answer = response["messages"][-1].content

    st.chat_message("assistant").write(answer)
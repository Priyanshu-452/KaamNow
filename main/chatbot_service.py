
import os
from dotenv import load_dotenv

load_dotenv()

from main.models import Worker

from langchain_groq import ChatGroq

from langchain_core.messages import (
    SystemMessage,
    HumanMessage,
    ToolMessage,
    AIMessage
)

from langchain_core.tools import tool

# RAG Retriever
from rag.retriever import retriever


@tool
def search_workers(skill: str, location: str = "") -> str:
    """Search available workers from KaamNow database."""

    workers = Worker.objects.filter(
        skill__icontains=skill,
        available=True
    )

    if location:
        workers = workers.filter(
            location__icontains=location
        )

    if not workers.exists():
        return "No available workers found in the database."

    result = ""

    for worker in workers:
        result += (
            f"\nName: {worker.user.fullname}"
            f"\nSkill: {worker.skill}"
            f"\nExperience: {worker.experience}"
            f"\nLocation: {worker.location}"
            f"\nRate: ₹{worker.rate}"
            f"\n-------------------"
        )

    return result


# Groq LLM
llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0,
    api_key=os.getenv("GROQ_API_KEY")
)


tools = [search_workers]

llm_with_tools = llm.bind_tools(tools)


system_prompt = """
You are KaamNow AI Assistant.

KaamNow connects customers with local workers.

Rules:

1. Understand the user's question.
2. For worker searches, always use search_workers.
3. Identify the correct worker skill.
4. Use location if provided.
5. Understand follow-up questions using chat history.
6. Show only actual database results.
7. Never invent worker details.
8. Use the provided Knowledge Base Context for
   questions about KaamNow services and features.
9. If information is not available in the context,
   do not invent it.
10. Reply in simple English or Hindi.

Important:
Worker names, rates, experience and availability
must come only from the actual database tool.
"""


def get_chatbot_response(user_input, history=None):

    # Retrieve relevant information from ChromaDB
    retrieved_docs = retriever.invoke(user_input)

    knowledge_context = "\n".join(
        [doc.page_content for doc in retrieved_docs]
    )

    # Add RAG context to system prompt
    final_system_prompt = (
        system_prompt
        + "\n\nKnowledge Base Context:\n"
        + knowledge_context
    )

    messages = [
        SystemMessage(content=final_system_prompt)
    ]

    # Chat History
    if history:
        for item in history:
            if item["role"] == "user":
                messages.append(
                    HumanMessage(content=item["content"])
                )
            else:
                messages.append(
                    AIMessage(content=item["content"])
                )

    messages.append(
        HumanMessage(content=user_input)
    )

    # AI Agent
    response = llm_with_tools.invoke(messages)

    while response.tool_calls:

        messages.append(response)

        for tool_call in response.tool_calls:

            if tool_call["name"] == "search_workers":

                tool_result = search_workers.invoke(tool_call)

                messages.append(
                    ToolMessage(
                        content=str(tool_result),
                        tool_call_id=tool_call["id"]
                    )
                )

        response = llm_with_tools.invoke(messages)

    return response.content

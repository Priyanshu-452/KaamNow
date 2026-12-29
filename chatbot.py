
import os
import django

os.environ.setdefault(
    'DJANGO_SETTINGS_MODULE',
    'kaamnow_backend.settings'
)

django.setup()

from main.models import Worker, User, Booking
from langchain_groq import ChatGroq
from langchain_core.messages import (
    SystemMessage,
    HumanMessage,
    ToolMessage
)
from langchain_core.tools import tool


@tool
def search_workers(skill: str, location: str = "") -> str:
    """Search available workers from KaamNow database by skill and optional location."""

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


llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0
)

tools = [search_workers]

llm_with_tools = llm.bind_tools(tools)

system_prompt = """Rules:
1. Understand the user's question.
2. If the user searches for any worker or service,
   ALWAYS use the search_workers tool.
3. Identify the correct worker skill from the question.
4. If the user mentions a location, pass that location
   to the search_workers tool.
5. If location is not mentioned, search without location.
6. If the user asks a follow-up question without
   mentioning the worker skill, use the skill from
   the previous conversation.
7. If the user changes the location, search again
   using the previous skill and new location.
8. Understand short follow-up questions using
   conversation history.
9. Show only workers returned by the database.
10. Never invent worker names, rates or experience.
11. If no worker is found, clearly say so.
12. Always reply in simple English or Hindi."""
messages = [SystemMessage(content=system_prompt)]

print("KaamNow AI Assistant Started!")
print("Type 'exit' to stop.")

while True:

    user_input = input("You: ")

    if user_input.lower() == "exit":
        break

    messages.append(HumanMessage(content=user_input))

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

    print("Chatbot:", response.content)

    messages.append(response)

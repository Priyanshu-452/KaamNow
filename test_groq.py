from langchain_groq import ChatGroq
llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0
)
response = llm.invoke(
    "What is Generative AI? Explain in simple words."
)
print(response.content)

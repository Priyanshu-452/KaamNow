
from langchain_core.documents import Document

# KaamNow Knowledge Base

documents = [

    Document(
        page_content="KaamNow is an on-demand labour and service platform that connects customers with nearby skilled workers.",
        metadata={"category": "about"}
    ),

    Document(
        page_content="KaamNow provides services such as painter, plumber, electrician, carpenter, cleaner, labour, gardener and shifting services.",
        metadata={"category": "services"}
    ),

    Document(
        page_content="Customers can search workers according to skill, location, budget, date, time and number of workers required.",
        metadata={"category": "worker_search"}
    ),

    Document(
        page_content="Customers can book a worker by selecting the required service, location, booking date, booking time and budget.",
        metadata={"category": "booking"}
    ),

    Document(
        page_content="Workers can register on KaamNow by providing their name, skill, experience, location and service rate.",
        metadata={"category": "worker_registration"}
    ),

    Document(
        page_content="Workers can accept or reject available job requests from their worker dashboard.",
        metadata={"category": "jobs"}
    ),

    Document(
        page_content="After a booking is accepted, customers can complete the payment through the KaamNow payment process.",
        metadata={"category": "payment"}
    ),

    Document(
        page_content="After a worker starts the journey, KaamNow can share the worker's live GPS location with the customer.",
        metadata={"category": "tracking"}
    )

]

print("KaamNow Knowledge Base Loaded!")
print("Total Documents:", len(documents))

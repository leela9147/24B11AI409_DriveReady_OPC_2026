
import uuid

from langgraph.types import Command
from graph import graph


print("==========================================")
print("     GREEN AGRO PESTICIDES AI ASSISTANT")
print("==========================================")
print("Location: Gandepalle, Andhra Pradesh")
print("Ask questions or submit an order enquiry.")
print("Type 'quit' to exit.")
print("------------------------------------------")


while True:

    msg = input("\nCustomer: ").strip()

    if msg.lower() == "quit":
        print("Thank you for contacting Green Agro Pesticides!")
        break

    if not msg:
        print("Bot: Please enter a message.")
        continue

    # Create a separate conversation thread for each order
    config = {
        "configurable": {
            "thread_id": str(uuid.uuid4())
        }
    }

    try:

        # Run the LangGraph workflow
        result = graph.invoke(
            {"message": msg},
            config
        )

        # Check whether owner approval is required
        if "__interrupt__" in result:

            order = result["__interrupt__"][0].value["order"]

            print("\n========== OWNER APPROVAL ==========")

            print(f"Customer Name : {order['name']}")
            print(f"Product       : {order['product']}")
            print(f"Quantity      : {order['quantity']}")
            print(f"Unit          : {order['unit']}")
            print(f"Village       : {order['village']}")

            print("====================================")

            answer = input(
                "Owner, approve saving this enquiry? (yes/no): "
            ).strip()

            # Resume the interrupted workflow
            result = graph.invoke(
                Command(resume=answer),
                config
            )

        # Display the final response
        print("\nBot:", result["reply"])

    except Exception as e:

        print(
            "\nBot: Sorry, I couldn't process your enquiry. "
            "Please provide your name, product, quantity, unit and village."
        )

        print("Error:", e)

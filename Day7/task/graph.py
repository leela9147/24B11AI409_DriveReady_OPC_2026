
from typing import TypedDict
from pydantic import BaseModel, Field

from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import interrupt, Command

from tools import llm, save_order


# --------------------------------
# 1. Define the Agro Order Schema
# --------------------------------

class Order(BaseModel):
    """An agro-product order enquiry from a customer."""

    name: str = Field(
        description="Customer's name"
    )

    product: str = Field(
        description="Name of the pesticide, herbicide, fungicide or fertilizer"
    )

    quantity: int = Field(
        description="Required quantity",
        ge=1
    )

    unit: str = Field(
        description="Unit such as bags, kg, litres, bottles or packets"
    )

    village: str = Field(
        description="Customer's village"
    )


# --------------------------------
# 2. Define Graph State
# --------------------------------

class AgroState(TypedDict, total=False):
    message: str
    order: dict
    approved: bool
    reply: str


# --------------------------------
# 3. Structured Output Extractor
# --------------------------------

extractor = llm.with_structured_output(Order)


# --------------------------------
# 4. Sales Node
# --------------------------------

def sales(state: AgroState) -> dict:
    """Extract customer order details."""

    order = extractor.invoke(
        "Extract the customer's order details from this message. "
        "Do not invent missing information. "
        "If information is missing, ask for clarification instead.\n\n"
        f"Customer message: {state['message']}"
    )

    return {
        "order": order.model_dump()
    }


# --------------------------------
# 5. Owner Approval Node
# --------------------------------

def owner_approval(state: AgroState) -> dict:
    """Pause the workflow and request owner approval."""

    decision = interrupt({
        "question": "Review this agro-product order enquiry. Approve saving it?",
        "order": state["order"]
    })

    return {
        "approved": str(decision).strip().lower() in ("yes", "y")
    }


# --------------------------------
# 6. Operations Node
# --------------------------------

def operations(state: AgroState) -> dict:
    """Save the approved order enquiry."""

    order = state["order"]

    save_order(order)

    return {
        "reply": (
            f"Thank you, {order['name']}! "
            f"Your enquiry for {order['quantity']} "
            f"{order['unit']} of {order['product']} "
            f"from {order['village']} has been recorded. "
            "The shop owner will confirm the order."
        )
    }


# --------------------------------
# 7. Decline Node
# --------------------------------

def decline(state: AgroState) -> dict:
    """Handle an order enquiry that was not approved."""

    return {
        "reply": (
            "Your order enquiry has not been recorded. "
            "Please contact Green Agro Pesticides for assistance."
        )
    }


# --------------------------------
# 8. Conditional Routing
# --------------------------------

def after_approval(state: AgroState) -> str:

    return "operations" if state["approved"] else "decline"


# --------------------------------
# 9. Build LangGraph Workflow
# --------------------------------

builder = StateGraph(AgroState)

builder.add_node("sales", sales)
builder.add_node("owner_approval", owner_approval)
builder.add_node("operations", operations)
builder.add_node("decline", decline)

builder.add_edge(START, "sales")

builder.add_edge("sales", "owner_approval")

builder.add_conditional_edges(
    "owner_approval",
    after_approval,
    {
        "operations": "operations",
        "decline": "decline"
    }
)

builder.add_edge("operations", END)
builder.add_edge("decline", END)


# --------------------------------
# 10. Compile Graph with Memory
# --------------------------------

graph = builder.compile(
    checkpointer=InMemorySaver()
)

print("Green Agro Pesticides Agent Graph Created Successfully!")

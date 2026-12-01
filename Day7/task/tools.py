
import csv
import os
from datetime import date
from dotenv import load_dotenv
from langchain_groq import ChatGroq

# Load API key from .env file
load_dotenv()

# Initialize Groq LLM
llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.2,
    max_retries=3
)

# Green Agro Pesticides product catalogue
# Actual prices and stock must be confirmed by the shop owner.

PRODUCTS = {
    "pesticides": ["Insecticides", "Crop protection products"],
    "herbicides": ["Weed control products"],
    "fungicides": ["Fungal disease control products"],
    "fertilizers": ["Agricultural fertilizers"]
}


def get_price(product_name: str) -> str:
    """Return the price information for an agro product."""
    return (
        f"Price for {product_name} is not currently available. "
        "Please confirm the latest price with the shop owner."
    )


def check_stock(product_name: str) -> str:
    """Check stock availability for an agro product."""
    return (
        f"Stock information for {product_name} is not currently available. "
        "Please contact Green Agro Pesticides for confirmation."
    )


def save_order(order: dict, path: str = "data/orders.csv") -> None:
    """Save a customer order enquiry to the CSV file."""

    os.makedirs("data", exist_ok=True)

    fields = [
        "name",
        "product",
        "quantity",
        "unit",
        "village",
        "date",
        "status"
    ]

    is_new = not os.path.exists(path)

    with open(path, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields)

        if is_new:
            writer.writeheader()

        order_data = {
            "name": order.get("name", ""),
            "product": order.get("product", ""),
            "quantity": order.get("quantity", ""),
            "unit": order.get("unit", ""),
            "village": order.get("village", ""),
            "date": order.get("date", str(date.today())),
            "status": "Pending owner confirmation"
        }

        writer.writerow(order_data)

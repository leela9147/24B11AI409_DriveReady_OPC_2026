# Day 6 – Workflows, Planning and LangGraph
## Green Agro Pesticides – AI Agent Workshop

### Project Overview

Green Agro Pesticides is an agricultural products shop located in Gandepalle, Andhra Pradesh, India.

The objective of Day 6 was to develop a structured AI workflow using LangGraph. The workflow classifies customer messages and routes them to the appropriate specialized agent.

The assistant is designed to handle customer enquiries about pesticides, herbicides, fungicides, fertilizers, prices, stock availability, and order enquiries.

### Day 6 Objectives

The following concepts were explored:

1. Understanding workflows and planning in AI agents.
2. Learning the fundamentals of LangGraph.
3. Creating a custom workflow state.
4. Implementing intent classification using structured output.
5. Creating specialized FAQ and Order agents.
6. Implementing conditional routing.
7. Building a StateGraph workflow.
8. Visualizing and testing workflow execution.

### Tasks Completed

#### Task 1: Installing Required Packages

Installed the required libraries:

- LangChain
- LangChain-Core
- LangChain-Groq
- LangGraph
- Pydantic
- Typing Extensions

These libraries were used to build and execute the Green Agro Pesticides workflow.

#### Task 2: Connecting Groq LLM

- Connected the Groq API.
- Configured the `openai/gpt-oss-20b` model.
- Used the ChatGroq integration.
- Prepared the language model for classification and agent execution.

#### Task 3: Creating Business Tools

Created custom tools for Green Agro Pesticides.

**search_faq**
- Searches general business information.
- Provides information about products, location, delivery, opening hours, and safety.

**get_price**
- Handles product price enquiries.
- Directs customers to the shop owner when current prices are unavailable.

**check_stock**
- Handles product availability enquiries.
- Avoids inventing stock information.

**log_order**
- Records customer order enquiries.
- Collects customer name, product name, quantity, and village.
- Does not treat an enquiry as a confirmed order.

#### Task 4: Creating Workflow State

- Created a custom `AgroState` using `TypedDict`.
- Defined the following state fields:
  - `message`
  - `intent`
  - `reply`
- Understood how state stores information as it moves through workflow nodes.

#### Task 5: Implementing Intent Classification

- Created a Pydantic model named `Intent`.
- Defined three possible customer intents:
  - `order`
  - `faq`
  - `other`
- Used structured JSON output for classification.
- Created a classifier to identify the purpose of customer messages.

#### Task 6: Creating Specialized Agents

Created two specialized agents using LangChain's `create_agent`.

**FAQ Agent**
- Handles general business questions.
- Uses `search_faq` for business information.
- Uses `get_price` for price enquiries.
- Uses `check_stock` for availability enquiries.
- Avoids providing unsupported business information.

**Order Agent**
- Handles customer order enquiries.
- Collects customer name, product name, quantity, and village.
- Asks for missing details.
- Uses price and stock tools when required.
- Uses `log_order` only after collecting the required information.

#### Task 7: Building the LangGraph Workflow

- Created a workflow using `StateGraph`.
- Added nodes for:
  - `classify`
  - `faq`
  - `order`
  - `other`
- Connected the starting node to the classification node.
- Implemented conditional routing based on customer intent.
- Connected each response node to the ending node.
- Compiled the workflow into an executable graph.

#### Task 8: Visualizing the Workflow

- Used LangGraph graph visualization.
- Generated a Mermaid representation of the workflow.
- Observed how customer messages move between nodes.

#### Task 9: Streaming Workflow Execution

- Used `graph.stream()` to execute the workflow.
- Observed individual workflow updates.
- Checked how the classification node routes messages to the correct agent.
- Tested different types of customer messages.

#### Task 10: Testing the Complete Workflow

Tested the workflow using customer messages such as:

1. What products are available in your shop?
2. I want to order five bags of fertilizer.
3. Hello, good morning!
4. Where is Green Agro Pesticides located?
5. What is the price of a pesticide?
6. Do you have fungicides in stock?
7. I want to place an order.
8. Thank you!

The workflow was designed to classify each message and route it to the appropriate response node.

### Workflow Architecture

The Green Agro Pesticides LangGraph workflow follows this structure:

```text
          START
            |
            v
        CLASSIFY
            |
     Conditional Routing
       /     |      \\
      /      |       \\
   ORDER    FAQ     OTHER
     |       |        |
     v       v        v
   ORDER    FAQ     GREETING
   AGENT   AGENT    RESPONSE
     |       |        |
     v       v        v
             END
```

### Technologies Used

- Python
- Google Colab
- Groq API
- `openai/gpt-oss-20b` model
- LangChain
- LangChain-Groq
- LangGraph
- Pydantic
- TypedDict
- Structured JSON Output
- StateGraph
- Conditional Routing
- AI Agents

### Key Learnings

- Understood the difference between simple chatbots and workflow-based AI agents.
- Learned how LangGraph manages workflow execution.
- Practiced creating custom states using TypedDict.
- Implemented intent classification using structured output.
- Created specialized agents for FAQs and order enquiries.
- Learned how conditional edges route messages.
- Built and compiled a StateGraph workflow.
- Visualized the workflow using Mermaid.
- Used streaming to observe workflow execution.
- Understood how multiple agents can work together in a business application.

### Important Business Safety Rules

- Actual product prices must be confirmed by the shop owner.
- Live stock information must not be invented.
- Delivery availability and charges must be verified.
- Customer enquiries must not be treated as confirmed orders.
- Pesticide dosage and chemical-mixing instructions must follow approved product labels or guidance from qualified agricultural professionals.

### Future Scope

The Green Agro Pesticides workflow can be extended with:

- More specialized agents.
- Verified product catalogue integration.
- Real-time inventory management.
- Customer order tracking.
- Persistent conversation memory.
- Improved FAQ retrieval using ChromaDB.
- Human approval before confirming customer orders.
- More advanced multi-step LangGraph workflows.

### Conclusion

Day 6 focused on building a workflow-based AI agent for Green Agro Pesticides using LangGraph.

By implementing intent classification, specialized FAQ and Order agents, conditional routing, and workflow visualization, the project moved toward a structured multi-agent customer support system.

This workflow provides a foundation for developing a more reliable and intelligent agricultural business assistant.

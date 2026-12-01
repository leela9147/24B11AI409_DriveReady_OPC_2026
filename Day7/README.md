# Day 7 – VS Code, Hand-offs and Owner Approval
## Green Agro Pesticides AI Agent

### Project Overview

Day 7 focused on developing a structured AI Agent project using Python files and LangGraph. The main objective was to move from the earlier workshop experiments to a more organized application and implement a human-in-the-loop approval workflow.

For this task, the Sweet Crumbs Home Bakery example was adapted into an AI assistant for **Green Agro Pesticides**, located in Gandepalle, Andhra Pradesh, India.

The agent handles agro-product order enquiries and introduces an owner approval step before saving an enquiry to the CSV file.

### Objectives

- Understand the transition from Google Colab to VS Code.
- Organize the AI Agent into separate Python files.
- Understand virtual environments and environment variables.
- Learn why an AI Agent should be divided into different responsibilities.
- Understand state-based communication between workflow nodes.
- Implement checkpoints using LangGraph.
- Implement human-in-the-loop approval using `interrupt()` and `Command(resume=...)`.
- Build an approval workflow using LangGraph.

### Tasks Completed

#### 1. Project Structure and VS Code

Organized the Green Agro Pesticides Agent into separate Python files instead of keeping all the code in a single notebook.

The project contains:

- `tools.py` – Initializes the Groq LLM and provides product-related functions and order enquiry storage.
- `graph.py` – Defines the order schema, workflow state, nodes, approval logic and LangGraph workflow.
- `app.py` – Provides the customer interaction through a terminal-based application.
- `.env` – Stores the Groq API key.
- `data/orders.csv` – Stores customer order enquiries.

#### 2. Virtual Environment and Secrets

Learned the importance of maintaining a separate Python environment for the project.

Important concepts:
- `.venv` – Creates an isolated environment for project dependencies.
- `requirements.txt` – Lists the Python libraries required by the project.
- `.env` – Stores sensitive information such as the Groq API key.
- `.gitignore` – Prevents sensitive files and unnecessary folders from being uploaded to GitHub.

#### 3. Splitting an Agent into Different Responsibilities

Understood why a single agent should sometimes be separated into multiple responsibilities.

For Green Agro Pesticides, the workflow is divided into:

**Sales and Support**
- Receives customer order enquiries.
- Extracts customer information.
- Prepares the order details for approval.

**Operations**
- Receives the approved order details.
- Saves the enquiry into the CSV file.
- Returns a response to the customer.

**Owner Approval**
- Reviews the prepared order enquiry.
- Decides whether the enquiry can be saved.

#### 4. State-Based Hand-off

Implemented a shared workflow state using `TypedDict`.

The `AgroState` contains:

- `message` – Customer's original message.
- `order` – Extracted customer order details.
- `approved` – Owner's approval decision.
- `reply` – Final response returned by the workflow.

The order information is passed between workflow nodes through the shared state.

A Pydantic `Order` model is used to define the expected order fields:

- Customer name
- Product name
- Quantity
- Unit
- Village

#### 5. Checkpoints

Learned how LangGraph checkpoints store workflow state during execution.

Used `InMemorySaver()` when compiling the graph.

A `thread_id` identifies the workflow execution and allows the application to resume a paused workflow.

#### 6. Human-in-the-Loop Approval

Implemented a human approval mechanism using LangGraph.

The workflow pauses at the owner approval node and displays the extracted order details.

The owner can choose:

- **Yes:** Continue to the operations node and save the order enquiry.
- **No:** Continue to the decline node and return a response without saving the enquiry.

This ensures that the workflow does not save an order enquiry without the owner's approval.

#### 7. Interrupt and Resume

Used the following LangGraph features:

- `interrupt()` – Pauses the workflow and requests owner approval.
- `Command(resume=...)` – Resumes the paused workflow with the owner's decision.
- `__interrupt__` – Identifies the interrupted workflow result.

The same workflow configuration is used when resuming the execution.

#### 8. Building the Approval Graph

Created a four-node LangGraph workflow:

1. `sales` – Extracts the customer order details.
2. `owner_approval` – Pauses and asks the owner to approve.
3. `operations` – Saves the approved enquiry.
4. `decline` – Handles rejected enquiries.

The workflow follows this structure:

START → SALES → OWNER APPROVAL

- YES → OPERATIONS → END
- NO → DECLINE → END

#### 9. Customer Interaction Using app.py

Created a terminal-based application that:

- Accepts customer messages.
- Invokes the LangGraph workflow.
- Displays the order details for owner review.
- Accepts a yes/no approval decision.
- Resumes the workflow.
- Displays the final response.

A separate thread ID is generated for each new order enquiry.

### Technologies Used

- Python
- VS Code
- LangChain
- LangGraph
- Groq API
- Pydantic
- Python-dotenv
- CSV

### Key Learnings

1. VS Code provides a structured environment for developing Python applications.
2. Virtual environments help manage project dependencies.
3. API keys should be stored securely in `.env` files.
4. Agents can be divided according to their responsibilities.
5. LangGraph state enables structured communication between workflow nodes.
6. Checkpointers allow workflows to save and resume state

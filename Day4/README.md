# Day 4 – AI Agents, Tools and Google Sheets Integration
## Green Agro Pesticides – AI Agent Workshop

### Project Overview

Green Agro Pesticides is an agricultural products shop located in Gandepalle, Andhra Pradesh, India.

The objective of Day 4 was to develop a more capable customer support AI agent by integrating custom business tools, structured order information, and Google Sheets.

The assistant is designed to help customers with enquiries about pesticides, herbicides, fungicides, fertilizers, product prices, stock availability, and order enquiries.

### Day 4 Objectives

The following concepts were explored:

1. Creating an AI agent using LangChain.
2. Connecting custom Python functions as agent tools.
3. Checking product prices and stock availability.
4. Extracting structured customer order information.
5. Integrating Google Sheets with the AI agent.
6. Recording customer order enquiries.
7. Understanding tool selection and agent execution traces.

### Tasks Completed

#### Task 1: Installing Required Packages

Installed the required Python libraries:

- LangChain
- LangChain-Groq
- Gspread
- Pydantic

These libraries were used to create the AI agent, connect to Groq, validate customer information, and interact with Google Sheets.

#### Task 2: Connecting Groq LLM

- Connected the Groq API with the project.
- Configured the `openai/gpt-oss-20b` model.
- Used the ChatGroq integration.
- Prepared the language model for agent development.

#### Task 3: Creating a Business Product Catalogue

- Created a sample product catalogue for Green Agro Pesticides.
- Organized agricultural products into relevant categories.
- Prepared sample price and stock information for tool demonstrations.

Note: Demonstration catalogue values are not verified shop prices or live stock information.

#### Task 4: Creating Custom Tools

Created custom tools using the LangChain `@tool` decorator.

**get_price**
- Used to retrieve product price information.
- Demonstrated how an agent can call a custom price lookup tool.

**check_stock**
- Used to check product availability.
- Demonstrated how tools can provide information to an AI agent.

#### Task 5: Structured Order Information

- Created a Pydantic model named `OrderRecord`.
- Defined fields for customer order information.
- Used structured output to extract customer details.
- Practiced validating structured information.

#### Task 6: Extracting Customer Order Details

- Prepared sample customer messages.
- Extracted order details using the language model.
- Organized the extracted information into structured records.

#### Task 7: Google Sheets Integration

- Authenticated Google Colab with Google services.
- Connected to Google Sheets using Gspread.
- Created a spreadsheet named **Green Agro Pesticides - Customer Orders**.
- Prepared the spreadsheet to store customer order enquiries.

#### Task 8: Recording Customer Enquiries

- Created a custom `log_order` tool.
- Connected the tool with Google Sheets.
- Used the tool to append customer enquiry information.
- Practiced recording customer name, product name, quantity, and village.

Customer enquiries are recorded for shop-owner review. Recording an enquiry does not mean that an order has been placed or confirmed.

#### Task 9: Creating the AI Agent

- Created an AI agent using LangChain's `create_agent`.
- Connected the Groq language model with custom tools.
- Added the `get_price`, `check_stock`, and `log_order` tools.
- Configured system instructions for Green Agro Pesticides.
- Tested the agent with customer enquiries.

#### Task 10: Comparing Tool Names

- Compared a poorly named tool such as `tool1` with a descriptive tool such as `get_price`.
- Observed how meaningful tool names and descriptions help an AI model select appropriate tools.
- Understood the importance of clear tool documentation.

#### Task 11: Inspecting Agent Execution

- Examined the agent's execution process.
- Observed how the model selects and invokes tools.
- Practiced understanding agent traces and tool calls.

### Sample Customer Enquiries

The agent was designed to handle enquiries such as:

1. What is the price of a fertilizer?
2. Is a particular pesticide available?
3. I want to order fertilizer.
4. Can you check the stock of fungicides?
5. I want to enquire about five bags of fertilizer.
6. Can you record my order enquiry?

### Technologies Used

- Python
- Google Colab
- Groq API
- `openai/gpt-oss-20b` model
- LangChain
- LangChain-Groq
- Pydantic
- Gspread
- Google Sheets
- Function Calling
- AI Agents

### Key Learnings

- Learned how to create AI agents using LangChain.
- Understood how custom Python functions become agent tools.
- Practiced using the `@tool` decorator.
- Learned structured data extraction using Pydantic.
- Integrated Google Sheets with a Python application.
- Understood how an AI agent selects and executes tools.
- Learned the importance of meaningful tool names and descriptions.
- Explored agent execution traces.

### Important Business Safety Rules

- Actual product prices must be confirmed by the shop owner.
- Live stock information must not be invented.
- Customer order enquiries require owner confirmation.
- The assistant must never claim an order is confirmed merely because an enquiry was recorded.
- Pesticide dosage and chemical-mixing instructions must follow approved product labels or guidance from qualified agricultural professionals.

### Future Scope

The Day 4 AI agent can be extended with:

- Verified product catalogue integration.
- Live inventory management.
- Customer order enquiry tracking.
- Business FAQ search using vector databases.
- Conversation memory.
- Multi-step workflows using LangGraph.
- Improved customer support automation.

### Conclusion

Day 4 focused on developing a tool-using AI agent for Green Agro Pesticides. By integrating LangChain tools, Pydantic structured output, Groq, and Google Sheets, the project moved beyond a basic chatbot toward a practical customer support assistant capable of handling business enquiries and recording customer order requests.

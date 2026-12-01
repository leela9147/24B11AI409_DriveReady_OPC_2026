# Day 2 – Prompt Engineering and AI Agent Development
## Green Agro Pesticides – AI Agent Workshop

### Project Overview

Green Agro Pesticides is an agricultural products shop located in Gandepalle, Andhra Pradesh, India.

The objective of Day 2 was to improve the customer support AI assistant using prompt engineering, few-shot prompting, structured output, conversation memory, and custom business functions.

The assistant is designed to help customers with enquiries about pesticides, herbicides, fungicides, fertilizers, prices, stock availability, and order enquiries.

### Day 2 Objectives

The following concepts were explored:

1. Understanding prompt engineering and prompt rules.
2. Implementing few-shot prompting.
3. Extracting structured information in JSON format.
4. Understanding conversation memory.
5. Creating custom functions for business-related enquiries.
6. Developing a Green Agro Pesticides chatbot using Groq.

### Tasks Completed

#### Task 1: Prompt Rules Comparison

- Experimented with different prompt instructions.
- Compared AI responses with and without specific rules.
- Understood how clear instructions improve response quality.
- Created rules to prevent the assistant from inventing business information.

#### Task 2: Few-Shot Classification

- Implemented few-shot prompting using example customer messages.
- Provided examples to help the model classify customer enquiries.
- Tested how examples influence the model's responses.
- Applied classification to agricultural shop-related questions.

#### Task 3: JSON Order Extraction

- Implemented structured information extraction.
- Extracted customer order details in JSON format.
- Practiced identifying important fields such as:
  - Customer name
  - Product name
  - Quantity
  - Village
- Understood how structured output makes customer information easier to process.

#### Task 4: Conversation Memory

- Implemented conversation memory using a limited number of previous turns.
- Used `MAX_TURNS = 2` to control the amount of conversation history.
- Observed how previous messages help the assistant maintain context.
- Understood the importance of memory in multi-turn customer conversations.

#### Task 5: Custom Business Functions and Chatbot

- Created a custom Green Agro Pesticides product catalogue.
- Implemented Python functions for business-related enquiries.
- Used decorators to define custom tools.
- Connected the business functions with the Groq-powered language model.
- Developed a customer support chatbot for Green Agro Pesticides.

### Sample Customer Enquiries

The assistant was designed to handle questions such as:

1. What products are available in your shop?
2. What is the price of pesticides?
3. Do you have fertilizers?
4. Is a particular pesticide available?
5. I want to place an order.
6. Can you help me with product information?

### Technologies Used

- Python
- Google Colab
- Groq API
- `openai/gpt-oss-20b` model
- Prompt Engineering
- JSON
- Python Functions
- Function Calling
- Conversation Memory

### Key Learnings

- Learned how prompt instructions influence LLM responses.
- Understood few-shot prompting and classification.
- Practiced extracting structured information using JSON.
- Learned how conversation history supports memory.
- Created custom Python functions for business operations.
- Understood how tools and language models work together.
- Developed a basic AI customer support chatbot for a real-world business.

### Important Business Safety Rules

- Actual product prices must be confirmed by the shop owner.
- Stock availability must not be invented.
- Order enquiries are not confirmed orders.
- Pesticide dosage and chemical-mixing instructions must follow approved product labels or guidance from qualified agricultural professionals.

### Future Scope

The Day 2 chatbot can be extended with:

- Real-time product price lookup.
- Product stock checking.
- Customer order enquiry management.
- Google Sheets integration.
- Business FAQ search.
- Persistent conversation memory.
- Multi-agent workflows.

### Conclusion

Day 2 focused on improving the Green Agro Pesticides AI assistant through prompt engineering, few-shot learning, structured JSON extraction, conversation memory, and custom Python functions.

These concepts provide the foundation for building a more useful and reliable AI-powered customer support assistant.

# Day 5 – Memory and RAG (Retrieval-Augmented Generation)
## Green Agro Pesticides – AI Agent Workshop

### Project Overview

Green Agro Pesticides is an agricultural products shop located in Gandepalle, Andhra Pradesh, India.

The objective of Day 5 was to improve the customer support AI agent by introducing business knowledge retrieval, conversation memory, and Retrieval-Augmented Generation (RAG).

The assistant is designed to answer customer enquiries using stored business information instead of relying only on the language model's general knowledge.

### Day 5 Objectives

The following concepts were explored:

1. Understanding conversation memory.
2. Understanding customer memory and knowledge bases.
3. Learning about Retrieval-Augmented Generation (RAG).
4. Creating a business FAQ knowledge base.
5. Storing business information in ChromaDB.
6. Creating a FAQ search tool.
7. Integrating FAQ search with the existing AI agent.
8. Using conversation threads and a checkpointer.

### Tasks Completed

#### Task 1: Creating a Business Knowledge Base

- Prepared business-related facts for Green Agro Pesticides.
- Organized information into individual FAQ entries.
- Added information about:
  - Shop location
  - Available product categories
  - Pesticides
  - Herbicides
  - Fungicides
  - Fertilizers
  - Product prices
  - Stock availability
  - Delivery information
  - Delivery charges
  - Opening hours
  - Order enquiries
  - Discounts
  - Product safety
  - Pesticide dosage and chemical mixing

The knowledge base distinguishes confirmed business facts from information that requires shop-owner verification.

#### Task 2: Storing Information in ChromaDB

- Installed the ChromaDB library.
- Created a ChromaDB client.
- Created a collection named `green_agro_faq`.
- Stored business FAQ information as individual documents.
- Used unique IDs for each business fact.
- Practiced inserting and retrieving information from a vector database.

#### Task 3: Creating a FAQ Search Tool

- Created a custom tool named `search_faq`.
- Used the LangChain `@tool` decorator.
- Connected the FAQ search function to ChromaDB.
- Used semantic similarity search to retrieve relevant business information.
- Retrieved the most relevant FAQ documents for customer questions.

#### Task 4: Integrating FAQ Search with the AI Agent

- Reused the Green Agro Pesticides AI agent from Day 4.
- Added the `search_faq` tool to the agent.
- Connected the FAQ search tool with existing business tools.
- Updated the system prompt to guide the agent on when to use FAQ search.
- Ensured the assistant responds using retrieved information.

#### Task 5: Implementing Conversation Memory

- Used LangGraph's `InMemorySaver` checkpointer.
- Added conversation memory to the agent.
- Used thread IDs to identify separate conversations.
- Tested how the agent maintains context across multiple messages.
- Compared conversations using different thread IDs.

#### Task 6: Handling Unsupported Questions

- Tested questions that were not answered by the available knowledge base.
- Added instructions to avoid generating unsupported business information.
- Configured the assistant to direct customers to the shop owner when information is unavailable.
- Understood the importance of reducing hallucinations through retrieval and verification.

#### Task 7: Testing the Agent

- Tested business-related questions using the FAQ search tool.
- Checked whether relevant information was retrieved.
- Tested conversation memory using separate threads.
- Evaluated whether the assistant handled unsupported questions appropriately.

### Sample Customer Questions

The following questions can be used to test the Day 5 agent:

1. Where is Green Agro Pesticides located?
2. What products are available in your shop?
3. Do you sell fertilizers?
4. Do you have herbicides?
5. What are your shop opening hours?
6. What are the delivery charges?
7. Is a particular pesticide available in stock?
8. What is the price of a fertilizer?
9. Can you provide pesticide dosage information?
10. Do you offer discounts?

### Technologies Used

- Python
- Google Colab
- Groq API
- `openai/gpt-oss-20b` model
- LangChain
- LangGraph
- ChromaDB
- Vector Database
- Embeddings
- Retrieval-Augmented Generation (RAG)
- Conversation Memory
- InMemorySaver
- Python Functions

### Key Learnings

- Understood the difference between conversation memory and a knowledge base.
- Learned the fundamentals of Retrieval-Augmented Generation.
- Practiced storing business information in ChromaDB.
- Understood how vector databases retrieve relevant information.
- Created a custom FAQ search tool using LangChain.
- Integrated retrieval tools into an existing AI agent.
- Learned how thread IDs maintain separate conversations.
- Used a checkpointer to preserve conversation state.
- Understood how retrieval can help reduce unsupported AI responses.

### Important Business Safety Rules

- Actual product prices must be confirmed by the shop owner.
- Live stock information must not be invented.
- Delivery availability and charges must be verified.
- Opening hours and discounts must be confirmed.
- Pesticide dosage and chemical-mixing instructions must follow approved product labels or guidance from qualified agricultural professionals.
- Customer order enquiries must not be treated as confirmed orders.

### Future Scope

The Day 5 AI agent can be extended with:

- A larger verified business knowledge base.
- Real-time product catalogue integration.
- Live inventory checking.
- Persistent customer conversation history.
- Improved semantic search.
- Customer order tracking.
- Multi-agent workflows using LangGraph.

### Conclusion

Day 5 focused on adding memory and Retrieval-Augmented Generation to the Green Agro Pesticides AI agent.

By using ChromaDB as a vector database, creating a custom FAQ search tool, and integrating conversation memory through LangGraph, the assistant became better equipped to retrieve business information and maintain context across customer conversations.

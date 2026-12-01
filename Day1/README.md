# Day 1 – Introduction to AI Agents
## Green Agro Pesticides – AI Agent Workshop

### Project Overview
Green Agro Pesticides is an agricultural products shop located in Gandepalle, Andhra Pradesh, India.

The objective of this project is to understand the fundamentals of AI agents and explore how an AI-powered customer support assistant can help customers with enquiries about pesticides, herbicides, fungicides, fertilizers, and other shop-related information.

### Day 1 Objectives
The following tasks were completed on Day 1:

1. Understanding the basics of AI agents.
2. Exploring the effect of temperature on AI responses.
3. Understanding hallucinations in Large Language Models (LLMs).
4. Learning how memory works in AI conversations.
5. Comparing token usage for English and Telugu messages.
6. Creating a custom system prompt for Green Agro Pesticides.
7. Testing the AI assistant with customer questions.

### Tasks Completed

#### Task 1: Temperature Experiment
- Tested the AI model with temperature values of `0.2` and `1.2`.
- Observed how temperature affects the creativity and randomness of responses.
- Understood the difference between more consistent and more creative answers.

#### Task 2: Understanding Hallucinations
- Tested the model with and without providing supporting facts.
- Observed how an LLM can generate incorrect or unsupported information.
- Learned why business information such as product prices and stock availability must be verified.

#### Task 3: Understanding Memory
- Tested conversations using separate API calls.
- Compared responses when previous conversation history was passed to the model.
- Understood how conversation memory helps an AI assistant maintain context.

#### Task 4: English vs Telugu Token Comparison
- Compared token counts for English and Telugu messages.
- Observed that different languages can require different numbers of tokens.
- Understood the importance of token usage when working with LLM APIs.

#### Task 5: Custom System Prompt
Created a custom system prompt for the Green Agro Pesticides customer support assistant.

The assistant was designed to:
- Greet customers politely.
- Answer general questions about shop products.
- Help customers with pesticide, herbicide, fungicide, and fertilizer enquiries.
- Avoid inventing prices and stock information.
- Direct customers to the shop owner when information is unavailable.
- Avoid giving unverified pesticide dosage or chemical-mixing instructions.

### Sample Customer Questions
The following questions were used to test the assistant:

1. What products are available in your shop?
2. What is the price of pesticides for cotton?
3. Which fertilizers are available for paddy?
4. Do you have fungicides?
5. Is a particular pesticide available in stock?
6. Do you provide delivery to nearby villages?
7. What are your shop opening hours?
8. Can you provide information about herbicides?
9. What is the price of five fertilizer bags?
10. I want to place a pesticide order.

### Technologies Used
- Python
- Google Colab
- Groq API
- Large Language Models (LLMs)
- Prompt Engineering

### Key Learnings
- Understood the basic working principles of AI agents.
- Learned how temperature affects LLM responses.
- Understood hallucinations and the importance of reliable information.
- Learned how conversation history provides memory.
- Explored tokenization in English and Telugu.
- Practiced writing system prompts for a real-world business use case.

### Future Scope
The Green Agro Pesticides AI assistant can be extended with:
- Product price lookup.
- Live stock checking.
- Customer order enquiry collection.
- Google Sheets integration.
- Business FAQ search.
- Conversation memory.
- LangGraph-based workflow automation.

### Conclusion
Day 1 provided a foundation in AI agents, LLM behaviour, prompt engineering, memory, and tokenization. These concepts will be used to develop a customer support AI agent for Green Agro Pesticides in the upcoming workshop tasks.

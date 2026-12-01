# Day 3 – Testing, Evaluation and Python Tools
## Green Agro Pesticides – AI Agent Workshop

### Project Overview

Green Agro Pesticides is an agricultural products shop located in Gandepalle, Andhra Pradesh, India.

The objective of Day 3 was to improve the reliability of the customer support AI assistant through prompt improvement, automated testing, response evaluation, temperature experiments, and Python tool development.

The assistant is designed to help customers with enquiries about pesticides, herbicides, fungicides, fertilizers, prices, stock availability, and order enquiries.

### Day 3 Objectives

The following concepts were explored:

1. Improving system prompts.
2. Creating automated test cases using CSV files.
3. Evaluating AI responses using keyword-based testing.
4. Comparing responses at different temperature settings.
5. Understanding when to use Python functions, LLM calls, and AI agents.
6. Creating Python functions with type hints and docstrings.

### Tasks Completed

#### Task 1: Improving the System Prompt

- Reviewed the existing system prompt.
- Rewrote the instructions for the Green Agro Pesticides assistant.
- Added clear rules for answering customer questions.
- Improved response consistency and reliability.
- Added instructions to avoid inventing prices, stock details, and delivery information.

#### Task 2: Creating Automated Test Cases

- Created a `tests.csv` file containing 10 customer questions.
- Added expected keywords using a `must_include` column.
- Used the CSV file to test the assistant's responses.
- Practiced evaluating responses automatically.

#### Task 3: Prompt Improvement and Testing

- Improved the system prompt based on the test results.
- Reran the automated tests.
- Compared the results before and after prompt improvement.
- Observed how better instructions can improve response quality.

#### Task 4: Temperature Experiment

- Tested the AI model with a temperature value of `1.0`.
- Executed the same questions multiple times.
- Compared the generated responses.
- Observed how temperature affects response variation and consistency.

#### Task 5: Understanding Python Functions, LLM Calls and Agents

Classified different Green Agro Pesticides business tasks into three categories:

**Plain Python Functions**
- Calculating the total cost when verified product prices are available.
- Validating customer order details.
- Checking whether required information has been provided.

**Single LLM Calls**
- Answering general customer questions.
- Classifying customer messages.
- Generating polite customer support responses.

**AI Agents**
- Handling multi-step customer enquiries.
- Collecting missing order details.
- Using multiple business tools to respond to customers.

#### Task 6: Creating Python Functions

- Created two Python functions for business-related operations.
- Used type hints to specify input and return types.
- Added docstrings to explain the purpose of each function.
- Practiced writing reusable and readable Python code.

### Sample Customer Questions

The assistant was tested using business-related questions such as:

1. What products are available in your shop?
2. What is the price of pesticides?
3. Do you have fertilizers?
4. Are fungicides available?
5. Do you provide delivery to nearby villages?
6. What are your shop opening hours?
7. Can you provide information about herbicides?
8. Is a particular pesticide available in stock?
9. I want to place an order.
10. What is the location of Green Agro Pesticides?

### Testing and Evaluation

- Created a set of 10 test questions.
- Evaluated responses using expected keywords.
- Compared results before and after prompt improvement.
- Observed response consistency using repeated model calls.

**Test result:** The second run achieved 10/10 test cases (100%) according to the keyword-based evaluation.

Note: Keyword-based testing checks whether expected words appear in responses. It does not guarantee complete factual correctness.

### Technologies Used

- Python
- Google Colab
- Groq API
- `openai/gpt-oss-20b` model
- Pandas
- CSV
- Prompt Engineering
- Automated Testing
- Python Functions
- Type Hints and Docstrings

### Key Learnings

- Learned how to improve system prompts.
- Understood automated testing of LLM responses.
- Practiced creating and using CSV-based test datasets.
- Learned how temperature affects AI response variation.
- Understood the difference between Python functions, LLM calls, and AI agents.
- Practiced writing reusable Python functions with type hints and docstrings.
- Learned why response evaluation is important when developing reliable AI assistants.

### Important Business Safety Rules

- Actual product prices must be confirmed by the shop owner.
- Stock availability must not be invented.
- Delivery charges and opening hours must be verified.
- Order enquiries must not be presented as confirmed orders.
- Pesticide dosage and chemical-mixing instructions must follow approved product labels or guidance from qualified agricultural professionals.

### Future Scope

The Day 3 assistant can be extended with:

- Real-time product price lookup.
- Live stock checking.
- Customer order enquiry management.
- Google Sheets integration.
- Business FAQ search.
- Conversation memory.
- Multi-agent workflows using LangGraph.

### Conclusion

Day 3 focused on improving the reliability and performance of the Green Agro Pesticides AI assistant through prompt engineering, automated testing, temperature experiments, and Python function development.

These concepts help build a more consistent, testable, and reliable AI-powered customer support assistant.

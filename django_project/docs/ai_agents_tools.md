 **Agents with Tool Integration**

---

# Task 6 — Technical Documentation

### Creating Agents with Tool Integration

---

## 1 Overview

This module introduces **LLM agents** that can use **external tools** (such as calculators, search APIs, or custom utilities) to enhance reasoning and interactivity.

The goal is to design a **modular Django app** (`ai_agents`) that:

* Integrates multiple tools dynamically
* Works with any LLM provider (Groq, OpenAI, etc.)
* Exposes agent interactions through both Python and REST API interfaces
* Can be reused independently in other projects

---

## 2 Project 

---

## 3 Core Components

### a) **Tool Modules (`ai_agents/tools/`)**

Each file defines an independent tool.
Tools are simple Python functions decorated with `@tool` from LangChain.
Examples:

* `calculator_tool`: Evaluates arithmetic expressions.
* `web_search_tool`: Retrieves summarized search results via API.

All tools are designed to be **stateless**, **self-contained**, and **interchangeable**.

---

### b) **Agent Builder (`agent_builder.py`)**

Responsible for:

* Loading the LLM model (default Groq)
* Dynamically attaching available tools
* Creating an agent via `initialize_agent()` using LangChain’s `AgentType.ZERO_SHOT_REACT_DESCRIPTION`

This class hides all initialization logic and returns a ready-to-use agent instance.

---

### c) **Agent API View (`views.py`)**

Provides a REST API interface using Django REST Framework.
`POST /agent/` → accepts JSON `{"query": "<user input>"}` and returns the agent’s response.
This enables easy integration with UIs or frontend applications.

---

### d) **Utility Script (`utils.py`)**

Demonstrates direct, code-level usage of the agent factory for testing or CLI tasks.

---

## 4 Key Design Principles

| Principle             | Description                                                                           |
| --------------------- | ------------------------------------------------------------------------------------- |
| **Modularity**        | Each tool and LLM integration is isolated — easy to add, remove, or replace.          |
| **Extensibility**     | New tools or models can be registered by simply importing them in `agent_builder.py`. |
| **Provider-Agnostic** | Works with any LLM backend supported by LangChain (`ChatGroq`, `ChatOpenAI`, etc.).   |
| **Error Isolation**   | Each component handles its own logging and exceptions, avoiding cascading failures.   |
| **Reusability**       | The app can be dropped into other Django or standalone AI projects.                   |

---

## 5 Integration Flow

1. **User Input** → A query such as *“Calculate 25 × 3 + 10”*
2. **API Request** → Sent to `/agent/` endpoint or directly into `AgentFactory.run()`
3. **AgentFactory**

   * Initializes LLM backend
   * Loads and registers tool functions
   * Builds an `AgentExecutor` instance
4. **LangChain Agent**

   * Parses user intent
   * Decides whether to call a tool or respond directly
   * Executes chosen tool(s) and merges results
5. **Response Returned** → As JSON via REST API or printed to console

---

## 6 Environment & Dependencies

| Package                        | Purpose                                |
| ------------------------------ | -------------------------------------- |
| **Django**                     | Web framework and ORM for modular apps |
| **djangorestframework**        | Exposes REST API endpoints             |
| **langchain**                  | Agent and tool orchestration           |
| **langchain-groq**             | Groq LLM interface                     |
| **requests**                   | Used in example web search tool        |
| **python-dotenv** *(optional)* | For environment variable management    |

---

## 7 API Specification

**Endpoint:** `/agent/`
**Method:** `POST`
**Body:**

```json
{
  "query": "Search for the latest AI news"
}
```

**Response:**

```json
{
  "response": "AI continues to evolve with generative models and multi-agent systems..."
}
```

---

## 8 Logging & Monitoring

* Each agent invocation logs:

  * LLM provider & model used
  * Selected tools
  * Execution duration
* Failures are caught and logged under the `ai_agents` logger.
* (Optional) Integration with the **token_tracker** app from Task 5 can be added to measure usage and cost per agent run.

---

## 9 Extending the System

To add a new tool:

1. Create a new file in `ai_agents/tools/` (e.g., `database_query.py`).
2. Define a function with the `@tool` decorator.
3. Import it in `agent_builder.py` and append to the tool list.

To support a new provider:

1. Implement a small LLM wrapper in `ai_core/llm_engine/`.
2. Pass it into `AgentFactory` during initialization.

---

##  Testing & Verification

* **Unit Tests:**
  Test each tool’s function output independently.
* **Integration Test:**
  Use `test_agent()` in `ai_agents/utils.py` to simulate agent queries and verify correct tool selection.
* **API Test:**
  Send a POST request via Postman or curl to `/agent/` and check the JSON response.

---

## Outcome

A **flexible, provider-independent Agent System** that:

* Leverages **LangChain’s agent framework**
* Is fully modular within Django
* Can dynamically integrate tools for real-world reasoning and automation

---




| **Agent Type**                                     | **What It Does (in plain English)**                                                                 | **When to Use It**                                                         |
| -------------------------------------------------- | --------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
|  **ZERO_SHOT_REACT_DESCRIPTION**                 | The agent reads your question, decides what tool to use, and gives an answer — no examples needed.  | For basic reasoning tasks with multiple tools (default choice).            |
|  **CONVERSATIONAL_REACT_DESCRIPTION**            | Same as above, but it remembers your previous chat messages.                                        | For chatbots that need to continue a conversation naturally.               |
|  **OPENAI_FUNCTIONS**                            | Lets the model call tools or APIs directly using structured data (like calling a function in code). | For OpenAI, Groq, or other API-based models that support function calling. |
|  **STRUCTURED_CHAT_ZERO_SHOT_REACT_DESCRIPTION** | Similar to ReAct, but can handle tools that need multiple inputs or structured data.                | For complex tools (like APIs needing city, date, etc.).                    |
|  **CHAT_ZERO_SHOT_REACT_DESCRIPTION**            | Works like the basic ReAct agent but uses a chat format instead of plain text.                      | For chat-based assistants using modern LLMs.                               |



| **Goal**                              | **Best Agent Type**                           |
| ------------------------------------- | --------------------------------------------- |
| Simple smart assistant                | `ZERO_SHOT_REACT_DESCRIPTION`                 |
| Chatbot that remembers conversation   | `CONVERSATIONAL_REACT_DESCRIPTION`            |
| LLM that calls APIs or tools directly | `OPENAI_FUNCTIONS`                            |
| Tool with several input fields        | `STRUCTURED_CHAT_ZERO_SHOT_REACT_DESCRIPTION` |
| Chat-style reasoning assistant        | `CHAT_ZERO_SHOT_REACT_DESCRIPTION`            |

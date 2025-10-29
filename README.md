
---

#  Generative AI 

## Basic: Python + Django

### Overview

This guide outlines the essential components for training **Generative AI (Gen AI) developers**.
The focus areas include:

* Data extraction
* Vector databases
* Chat history management
* Interaction with Large Language Models (LLMs)
* Token tracking
* Agent creation
* Custom tool and workflow development

---

## 1. Data Extraction from Source/File

**Objective:**
Efficiently load data from various sources for processing by Gen AI models.

**Implementation:**

* Create a class `FileHandling` or `SourceHandling` to manage data loading (data loaders) from different sources such as:

  * Text files
  * PDFs
  * DOCX
* Ensure robust error handling and logging.

---

## 2. Vector Database (Vector DB)

**Objective:**
Enable efficient storage and retrieval of embeddings for similarity search.

**Implementation:**

* Create separate classes for different Vector DBs, e.g., **Qdrant**, **Pinecone**.
* Implement functionalities:

  * **Storage:** includes text splitting and embedding generation using models like OpenAI, Hugging Face, Cohere, etc.
  * **Retrieval:** efficient similarity search and ranking of documents.

**Considerations:**

* Dynamize options in text splitters.
* Dynamize embedding models based on use cases.

---

## 3. Chat History Management

**Objective:**
Store and retrieve previous chat interactions in a database to enhance user experience and improve LLM responses.

---

## 4. Data Flow to LLM for Response Generation

**Objective:**
Effectively utilize chat history and retrieved context for generating accurate responses.

**Implementation:**

* Pass the retrieved context and chat history to the LLM.
* Implement **prompt engineering techniques** to improve response quality.

---

## 5. Token Usage Tracking

**Objective:**
Monitor and optimize token consumption to manage costs and performance.

**Implementation:**

* Implement **logging handlers** or **callbacks** to track token usage per request.

---

## 6. Creating Agents with Tool Integration

**Objective:**
Enhance LLM capabilities by integrating tools and APIs.

**Implementation:**

* Attach available tools to agents, such as:

  * Search engines
  * Database queries
  * APIs (third-party services)

---

## 7. Custom Tool Development

**Objective:**
Build specialized tools that can be bound to an LLM for specific tasks.

**Implementation:**

* Define tool functionality (e.g., financial data retrieval, automated coding assistants, etc.).
* Integrate with the LLM using **direct function calls (binding)**.

---

## 8. Workflow Exploration and Use Case Development

**Objective:**
Develop workflows for various Generative AI use cases.

**Implementation:**

* Explore different **workflows**.
* For each workflow, create corresponding **use cases** with:

  * Proper code implementation
  * Visual **workflow graph**

---


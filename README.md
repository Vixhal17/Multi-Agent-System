# 🤖 Multi-Agent AI Research System

An intelligent **Multi-Agent AI Research Assistant** built using **LangGraph, LangChain, Groq (Llama 3.3), and Tavily Search**. The system employs multiple specialized AI agents that collaborate to search, analyze, synthesize, and review information to generate high-quality research reports on any topic.

---

## 🚀 Features

- 🔍 **Search Agent**
  - Searches the web using the Tavily Search API
  - Retrieves recent, reliable, and relevant information

- 📖 **Reader Agent**
  - Selects the most relevant source
  - Scrapes webpage content for detailed insights

- ✍️ **Writer Chain**
  - Combines search results and scraped information
  - Produces a structured, comprehensive research report

- 🧐 **Critic Chain**
  - Reviews the generated report
  - Suggests improvements for clarity, completeness, and accuracy

- ⚡ **LangGraph Workflow**
  - Modular multi-agent architecture
  - Easy to extend with additional agents or tools

- 🔄 **LLM Powered**
  - Uses Groq-hosted Llama models for fast inference
  - Easily configurable to work with Gemini, OpenAI, or Ollama

---

# 🏗️ Architecture Diagram

```text
                          +----------------------+
                          |      User Query      |
                          +----------+-----------+
                                     |
                                     v
                     +---------------+----------------+
                     |      Research Pipeline         |
                     +---------------+----------------+
                                     |
                                     v
                   +-----------------+-----------------+
                   | 🔍 Search Agent (LangGraph Agent) |
                   |-----------------------------------|
                   | • Uses Tavily Search API          |
                   | • Finds relevant sources          |
                   +-----------------+-----------------+
                                     |
                                     |
                                     v
                  +------------------+------------------+
                  | 📖 Reader Agent (LangGraph Agent)   |
                  |-------------------------------------|
                  | • Selects best URL                  |
                  | • Scrapes webpage content           |
                  | • Extracts useful information       |
                  +------------------+------------------+
                                     |
                                     |
                                     v
                  +------------------+------------------+
                  | ✍️ Writer Chain                    |
                  |-------------------------------------|
                  | • Combines search + scraped data    |
                  | • Generates research report         |
                  +------------------+------------------+
                                     |
                                     |
                                     v
                  +------------------+------------------+
                  | 🧐 Critic Chain                    |
                  |-------------------------------------|
                  | • Reviews report                   |
                  | • Suggests improvements            |
                  | • Checks completeness              |
                  +------------------+------------------+
                                     |
                                     |
                                     v
                          +----------+-----------+
                          |   Final Research     |
                          |       Report         |
                          +----------------------+
```

---

## 📊 Workflow

```text
User Input
    │
    ▼
Search Agent
    │
    ▼
Search Results
    │
    ▼
Reader Agent
    │
    ▼
Scraped Content
    │
    ▼
Writer Chain
    │
    ▼
Draft Report
    │
    ▼
Critic Chain
    │
    ▼
Final Research Report
```

---

## 🛠️ Tech Stack

| Technology | Purpose |
|------------|---------|
| **Python** | Backend Development |
| **LangChain** | LLM Framework |
| **LangGraph** | Multi-Agent Workflow |
| **Groq API** | Llama 3.3 Model Inference |
| **Tavily Search API** | Web Search |
| **BeautifulSoup4** | Web Scraping |
| **python-dotenv** | Environment Variable Management |

---

## 📂 Project Structure

```text
Multi-Agent-System/
│
├── agent.py               # LangGraph agents
├── pipeline.py            # Main research workflow
├── prompts.py             # Prompt templates
├── tools.py               # Tavily & scraping tools
├── pyproject.toml
├── uv.lock
├── .env
├── .gitignore
├── README.md
└── requirements.txt
```

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/yourusername/Multi-Agent-System.git
cd Multi-Agent-System
```

### 2. Create a virtual environment

```bash
uv venv
```

### 3. Activate the environment

#### Windows

```bash
.venv\Scripts\activate
```

#### Linux / macOS

```bash
source .venv/bin/activate
```

### 4. Install dependencies

Using **uv**

```bash
uv sync
```

Or using pip

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file in the project root.

```env
GROQ_API_KEY=your_groq_api_key
TAVILY_API_KEY=your_tavily_api_key
```

---

## ▶️ Running the Project

```bash
uv run pipeline.py
```

Example

```text
Enter the topic:

Impact of Artificial Intelligence on Healthcare
```

---

## 📌 Sample Pipeline Execution

```text
==================================================
Step 1 - Search Agent
==================================================
✔ Searching the web using Tavily

==================================================
Step 2 - Reader Agent
==================================================
✔ Scraping the most relevant webpage

==================================================
Step 3 - Writer Chain
==================================================
✔ Drafting the research report

==================================================
Step 4 - Critic Chain
==================================================
✔ Reviewing and improving the report

==================================================
Final Research Report Generated Successfully
==================================================
```

---

## 📈 Future Improvements

- 📄 PDF report generation
- 🌐 Streamlit/Gradio web interface
- 📚 Automatic citation generation
- 💾 Memory-enabled agents
- ⚡ Parallel agent execution
- 🧠 Multi-document summarization
- 📊 Report quality scoring
- 🔄 Support for multiple LLM providers
  - Groq
  - Gemini
  - OpenAI
  - Ollama

---

## 🎯 Learning Outcomes

This project demonstrates practical implementation of:

- Multi-Agent AI Systems
- LangGraph State Management
- LangChain Agents
- Tool Calling
- Prompt Engineering
- LLM Orchestration
- AI Workflow Design
- Web Search Integration
- Web Scraping
- Research Automation

---

## 🤝 Contributing

Contributions are welcome!

1. Fork this repository
2. Create a feature branch

```bash
git checkout -b feature-name
```

3. Commit your changes

```bash
git commit -m "Add feature"
```

4. Push to your branch

```bash
git push origin feature-name
```

5. Open a Pull Request

---

## 📜 License

This project is licensed under the **MIT License**.

---

## 👨‍💻 Author

**Vishal Chauhan**

- GitHub: https://github.com/yourusername
- LinkedIn: https://linkedin.com/in/yourprofile

---

## ⭐ Support

If you found this project helpful, please consider giving it a ⭐ on GitHub.

It helps others discover the project and motivates future improvements.

# Pippa — AI Assistant 🤖

Pippa is a conversational AI assistant built using **Streamlit, LangChain, and LangGraph**. It uses Groq for LLM-powered responses and Google Serper for web searches, allowing users to ask questions and retrieve current information through a conversational interface.

## 🌐 Live Demo

[![Pippa AI Assistant](assets/pippa-demo.png)](https://pippa-ai-agent-cqshkkk38mrn5cxdshjcof.streamlit.app)

### 🎥 Project Demo

[Watch Pippa in Action](assets/pippa-demo-video.mov)

**[Click here to try Pippa Live](https://pippa-ai-agent-cqshkkk38mrn5cxdshjcof.streamlit.app)**
💻 **GitHub Repository:** [Pippa-AI-Agent](https://github.com/avanipatel-16/Pippa-AI-Agent)

## ✨ Features

- **Conversational AI:** Interact with Pippa through a chat interface.
- **LLM Integration:** Uses Groq with the `openai/gpt-oss-20b` model.
- **Web Search:** Uses Google Serper to retrieve current information.
- **Tool Calling:** The LangChain agent can invoke Google Search when needed.
- **Streaming Responses:** Displays responses as they are generated.
- **Session-Based Memory:** Uses LangGraph's `InMemorySaver` for conversation checkpointing.

## 🛠️ Tech Stack

| Component | Technology |
|---|---|
| Frontend | Streamlit |
| Agent Framework | LangChain |
| LLM Provider | Groq |
| Language Model | openai/gpt-oss-20b |
| Web Search | Google Serper |
| Memory / Checkpointing | LangGraph |
| Deployment | Streamlit Community Cloud |

## 🏗️ System Architecture

```mermaid

flowchart TD
    A["User"] --> B["Streamlit Chat Interface"]
    B --> C["LangChain Agent"]

    C <-->|Model requests and responses| D["Groq LLM"]

    C <-->|Search tool calls and results| E["Google Search Tool"]
    E <-->|Search queries and results| F["Google Serper API"]

    C <-->|Conversation checkpoints| G["LangGraph InMemorySaver"]

    C -->|Streamed response| B
    B --> A

```





## ⚙️ How It Works

1. The user enters a message through the Streamlit chat interface.
2. The LangChain agent processes the message using the Groq-hosted language model.
3. When current information is required, the agent can invoke the Google Search tool.
4. The search tool retrieves results using Google Serper.
5. The agent generates a response using the available context.
6. The response is streamed to the user through Streamlit.

## 🚀 Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/avanipatel-16/Pippa-AI-Agent.git
cd Pippa-AI-Agent
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure API keys

Create `.streamlit/secrets.toml`:

```toml
GROQ_API_KEY = "your_groq_api_key"
SERPER_API_KEY = "your_serper_api_key"
```

Obtain your keys from:

- [Groq Console](https://console.groq.com/keys)
- [Serper](https://serper.dev/)

Never commit API keys or share them publicly.

### 5. Run the application

```bash
streamlit run apps.py
```

## ☁️ Deployment

Pippa is deployed using Streamlit Community Cloud.

To deploy your own instance:

1. Push the project to GitHub.
2. Connect your GitHub repository to Streamlit Community Cloud.
3. Select the `main` branch.
4. Set the main file path to `apps.py`.
5. Add `GROQ_API_KEY` and `SERPER_API_KEY` under app Settings → Secrets.
6. Deploy the application.

## ⚠️ Current Limitations

- **Temporary memory:** `InMemorySaver` does not provide permanent storage. Conversation checkpoints can be lost when the application restarts.
- **External API dependency:** The application requires valid Groq and Serper API credentials.
- **Session-based context:** Conversation continuity depends on the active session and thread configuration.

## 🔮 Future Improvements

- Persistent conversation memory using a database.
- Chat history management and multiple conversation threads.
- Source citations for web-search responses.
- Improved exception handling and API failure management.
- More polished and interactive user interface.
- Automated testing and usage monitoring.

## 📁 Project Structure

```text
## 📁 Project Structure

```text
Pippa-AI-Agent/
│
├── assets/
│   ├── pippa-demo.png
│   └── pippa-demo-video.mov
│
├── apps.py
├── requirements.txt
├── config.toml
├── .gitignore
└── README.md
```

**Note:** API credentials are stored locally in `.streamlit/secrets.toml` and configured separately in Streamlit Community Cloud. This file is not committed to GitHub.
```

---

**Pippa — Answers at the speed of thought.**

Built to explore LLM-powered agents, tool calling, streaming responses, and conversational AI.

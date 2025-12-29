# 🤖 Code Assistant

An AI-powered Code Assistant built with **LangChain LCEL** and **Streamlit**. Get help with coding tasks, generate clean code, and receive explanations!

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.9+-blue.svg" alt="Python">
  <img src="https://img.shields.io/badge/LangChain-LCEL-green.svg" alt="LangChain">
  <img src="https://img.shields.io/badge/Streamlit-1.28+-red.svg" alt="Streamlit">
  <img src="https://img.shields.io/badge/OpenAI-GPT--4o--mini-purple.svg" alt="OpenAI">
</p>

---

## ✨ Features

- 🤖 AI-powered code generation
- 💡 Clean, well-commented code output
- 📝 Detailed explanations
- 🎨 Beautiful Streamlit UI
- ⚡ Built with LangChain LCEL (modern approach)

---

## 🆕 LangChain LCEL

This project uses **LCEL (LangChain Expression Language)** - the modern way to build LLM chains:

```python
# ✅ New Way (LCEL) - Simple pipe syntax
chain = prompt | llm | parser

# ❌ Old Way (Deprecated)
chain = LLMChain(llm=llm, prompt=prompt)
```

### LCEL Flow
```
User Input → Prompt (formats) → LLM (generates) → Parser (extracts) → Response
     │              │                 │                  │
     └──────────────┴─────────────────┴──────────────────┘
                         PIPE "|" operator
```

---

## 🛠️ Tech Stack

| Component | Technology |
|-----------|------------|
| Framework | LangChain (LCEL) |
| LLM | OpenAI GPT-4o-mini |
| UI | Streamlit |
| Language | Python 3.9+ |

---

## 📦 Installation

```bash
# 1. Clone the repository
git clone https://github.com/YOUR_USERNAME/code-assistant.git
cd code-assistant

# 2. Create virtual environment
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

# 3. Install dependencies
pip install -r requirements.txt

# 4. Configure environment
cp .env.example .env
# Edit .env and add your OpenAI API key
```

---

## ⚙️ Configuration

Create a `.env` file:

```env
OPENAI_API_KEY=sk-your-api-key-here
```

---

## 🚀 Usage

```bash
streamlit run app.py
```

The app will open at `http://localhost:8501`

### Example Tasks

Try these prompts:
- "Write a Python function to reverse a string"
- "Create a REST API with FastAPI"
- "Write a SQL query to find duplicate records"
- "Build a binary search algorithm"

---

## 📁 Project Structure

```
code-assistant/
├── app.py              # Main Streamlit application
├── requirements.txt    # Dependencies
├── .env.example        # Environment template
├── .gitignore          # Git ignore file
└── README.md           # This file
```

---

## 📸 Screenshot

```
┌─────────────────────────────────────────┐
│  🤖 Code Assistant                      │
├─────────────────────────────────────────┤
│                                         │
│  Describe your coding task:             │
│  ┌─────────────────────────────────┐    │
│  │ Write a function to calculate   │    │
│  │ fibonacci sequence              │    │
│  └─────────────────────────────────┘    │
│                                         │
│  [Generate Code]                        │
│                                         │
│  Assistant Response:                    │
│  ┌─────────────────────────────────┐    │
│  │ def fibonacci(n):               │    │
│  │     # Base cases                │    │
│  │     if n <= 0:                  │    │
│  │         return []               │    │
│  │     ...                         │    │
│  └─────────────────────────────────┘    │
└─────────────────────────────────────────┘
```

---

## 🔑 Key Concepts

### PromptTemplate
```python
prompt = PromptTemplate(
    input_variables=["code_task"],
    template="You are a code assistant. Task: {code_task}"
)
```

### LCEL Chain
```python
chain = prompt | llm | parser
response = chain.invoke({"code_task": "Write a sort function"})
```

### Output Parser
```python
from langchain_core.output_parsers import StrOutputParser
parser = StrOutputParser()  # Extracts string from LLM response
```

---

## 📋 Requirements

```
streamlit>=1.28.0
langchain>=0.1.0
langchain-core>=0.1.0
langchain-openai>=0.0.5
python-dotenv>=1.0.0
openai>=1.0.0
```

---

## 🔧 Common Issues

### Issue: Invalid model name
```
❌ model="gpt4o"
✅ model="gpt-4o-mini"
```

### Issue: Chain order wrong
```
❌ chain = llm | prompt  # Wrong order!
✅ chain = prompt | llm  # Correct order!
```

---

## 📚 Learning Resources

- [LangChain LCEL Docs](https://python.langchain.com/docs/concepts/lcel/)
- [Streamlit Docs](https://docs.streamlit.io/)
- [OpenAI API](https://platform.openai.com/docs/)

---

## 👨‍💻 Author

**Sathish**  

---

## 📄 License

MIT License

---

## ⭐ Show Your Support

If you found this helpful, give it a ⭐!

# 🤖 Agentic Coding Assistant (Gemini Tool-Calling Agent)

This project is an **AI-powered coding agent** built using the Google Gemini API.  
It can read codebases, inspect files, execute Python scripts, and apply fixes using tool-calling.

The agent behaves like a simplified version of tools such as Cursor or Claude Code, where the model can:
- Explore a project structure
- Read and analyze files
- Execute Python files
- Fix bugs by modifying code
- Iterate until the task is complete

---

# 🚀 Features

- 🔍 File system exploration (`get_files_info`)
- 📄 File reading (`get_file_content`)
- ✏️ File editing (`write_file`)
- 🐍 Python execution (`run_python_file`)
- 🧠 Gemini-powered reasoning loop
- 🔁 Multi-step autonomous tool execution
- ⚡ Automatic retry handling for API limits

---

# 🏗️ Project Structure


.
├── main.py # Entry point for the AI agent loop
├── call_function.py # Tool dispatcher (maps LLM calls → Python functions)
├── prompts.py # System prompt for the agent behavior
├── functions/ # Tool implementations
│ ├── get_files_info.py
│ ├── get_file_content.py
│ ├── write_file.py
│ └── run_python_file.py
├── calculator/ # Example project the agent can debug
│ ├── pkg/
│ └── main.py
└── README.md


---

# ⚙️ How It Works

1. User provides a prompt:
   ```bash
   uv run main.py "Fix the bug in the calculator"
The Gemini model:
Analyzes the request
Calls tools when needed
Reads or modifies files
Executes Python code
The agent loops until:
A final answer is produced
Or max iteration limit is reached
🧠 System Design

The agent follows a tool-augmented reasoning loop:

User Prompt
   ↓
Gemini Model
   ↓
Tool Calls (if needed)
   ↓
Python executes tools
   ↓
Results sent back to model
   ↓
Repeat until final answer
▶️ Usage
Run a prompt
uv run main.py "list the contents of pkg"
Enable verbose mode
uv run main.py "fix calculator bug" --verbose
🔐 Environment Setup

Create a .env file:

GEMINI_API_KEY=your_api_key_here
📦 Requirements
Python 3.10+
Google Gemini API access
google-genai package
python-dotenv
🧪 Example Tasks

You can ask the agent to:

File operations
"List all files in the project"
"Read main.py"
Debugging
"Fix the bug in calculator"
"Why does 3 + 7 * 2 return wrong result?"
Code changes
"Refactor the calculator module"
"Improve code structure"

🧠 TerminalGPT-AutoCoder
TerminalGPT-AutoCoder is a command-line automation assistant that transforms natural language prompts into fully executable Python code. It intelligently enhances prompts, generates reliable code, installs dependencies, and runs the script—all in one seamless workflow.

📌 Overview
This tool bridges the gap between human language and terminal automation using the power of GPT-3.5 and GPT-4 through LangChain. Designed for developers, testers, and automation enthusiasts, it simplifies scripting tasks by interpreting natural language commands and executing them as Python scripts with full error handling and minimal memory persistence.

✨ Features
🗣 Natural Language Automation – Start with a plain English prompt.

🔧 Prompt Enhancement – Refined using GPT-3.5 with LangChain templates.

🧠 Code Generation – Python code created via GPT-4.

⚙️ Auto Execution – Script is saved and run from a temporary file.

📦 Smart Dependency Handling – Detects and installs missing libraries automatically.

🧾 Minimal Memory – Last interaction is stored in a JSON file; older ones are discarded.

🧍 Human-in-the-Loop – Requests manual input when code hangs or fails to complete.

🛡 Safe & Modular – Sandbox-style design avoids code clutter and keeps the system clean.

⚙️ Installation
bash
Copy
Edit
git clone https://github.com/yourusername/TerminalGPT-AutoCoder.git
cd TerminalGPT-AutoCoder
pip install -r requirements.txt
Create a .env file with your OpenAI API key:

ini
Copy
Edit
OPENAI_API_KEY=your-key-here
🚀 Usage Instructions
Run the tool:

bash
Copy
Edit
python main.py
Enter your task in natural language (e.g., “Download all image links from a webpage”).

The system will:

Enhance your prompt using GPT-3.5 via LangChain.

Generate executable Python code using GPT-4.

Save and run the code.

Install missing dependencies if needed.

Prompt you if the code cannot continue without help.

The most recent interaction is saved in a lightweight JSON file for future reference or debugging.

🧱 Architecture
plaintext
Copy
Edit
User Prompt
   ↓
LangChain (GPT-3.5) – Prompt Enhancement
   ↓
LangChain (GPT-4) – Code Generation
   ↓
Temp File Creation & Execution
   ↓
Error Handling (Auto Install + Retry)
   ↓
Minimal Memory via JSON (Last Turn Only)
   ↓
Manual Input if Needed
🧰 Technologies Used
Python 3.8+

LangChain – Prompt management and memory wrapper

OpenAI GPT-3.5 & GPT-4

dotenv – For managing API keys

subprocess, tempfile, os – For secure script execution

JSON – Lightweight custom memory

🤝 Contribution Guidelines
We welcome contributions! To get started:

Fork this repository.

Create a new branch for your feature/fix.

Submit a pull request with a clear description.

For major changes, open an issue first to discuss.

All contributions should follow PEP8 guidelines and include tests where applicable.

MIT License – use freely, but credit the project if shared.

# 🧠 Terminal-AI: Natural Language Powered Automation in Terminal

## 📌 Overview
**Terminal-AI** is an intelligent automation tool that turns natural language commands into executable Python scripts. Using GPT-3.5 and GPT-4 via LangChain, it streamlines coding tasks by enhancing prompts and generating scripts on the fly — making terminal usage more accessible and AI-powered.

---

## ✨ Features

- 🔹 **Natural Language to Code**: Converts user prompts into working Python scripts using GPT-4.
- 🔹 **Prompt Enhancement**: Uses LangChain with GPT-3.5 to refine user input for better code quality.
- 🔹 **Self-Healing Execution**: Detects and installs missing libraries, then re-executes the code automatically.
- 🔹 **Short-Term Memory**: Maintains a minimal chat history in a JSON file to keep the interaction efficient and relevant.
- 🔹 **Human Intervention Support**: If the generated code fails or gets stuck, it requests additional input from the user and resumes execution.
- 🔹 **Modular & Extensible**: Easy to maintain and expand with separate logic for prompt handling, memory, and execution.

---

## ⚙️ Installation

```bash
git clone https://github.com/yourusername/terminal-ai.git
cd terminal-ai
pip install -r requirements.txt
Make sure you have your OpenAI API key stored in a .env file:

env
Copy
Edit
OPENAI_API_KEY=your_openai_api_key
▶️ Usage Instructions
bash
Copy
Edit
python3 main.py
Enter your command in plain English.

Let GPT-3.5 enhance the prompt via LangChain.

Watch GPT-4 generate and execute the Python code.

If any error occurs, the system will auto-resolve or ask for your input.

🧩 Architecture
pgsql
Copy
Edit
User Input ➡️ Prompt Enhancer (GPT-3.5 + LangChain)
           ➡️ GPT-4 Code Generator
           ➡️ Temp File Executor
           ➡️ Auto Dependency Installer (on ImportError)
           ➡️ JSON Memory Storage
           ↳ Human Input Fallback if needed
🧪 Technologies Used
🔷 Python 3.10+

🔷 OpenAI GPT-3.5 & GPT-4 APIs

🔷 LangChain

🔷 JSON-based memory

🔷 dotenv, subprocess, tempfile

🤝 Contribution Guidelines
Fork the repo and create your branch.

Write clear, concise commits.

Make sure code is modular and well-commented.

Create a pull request with proper documentation.

📄 License
This project is licensed under the MIT License.




Make sure you have your OpenAI API key stored in a .env file:

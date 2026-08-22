live link: https://researchmind9.streamlit.app/
 
 ResearchMind

AI-Powered Multi-Agent Research System

ResearchMind is an AI-powered research assistant that uses multiple specialized AI agents to search the web, collect information, analyze sources, generate structured research reports, and critically evaluate the final output.

Instead of relying on a single AI response, ResearchMind divides the research process into multiple stages, allowing each agent to focus on a specific task.

🌐 Live Demo

🚀 Live Demo: Coming Soon

The live Streamlit application link will be added here after deployment.

🎯 Project Objective

The main goal of ResearchMind is to automate the research workflow.

Traditional research often requires manually:

Searching multiple websites
Reading different sources
Collecting important information
Writing a structured report
Checking the quality of the report

ResearchMind automates this workflow using a multi-agent architecture.

ResearchMind workflow:
User Topic
     ↓
Search Agent
     ↓
Reader Agent
     ↓
Writer Chain
     ↓
Critic Chain
     ↓
Final Research Report
🤖 Multi-Agent Architecture

ResearchMind consists of four major components.

1. 🔍 Search Agent

The Search Agent searches the web for recent and relevant information.

Responsibilities:
Search the internet
Find relevant sources
Collect URLs
Extract useful snippets
Provide recent information

The project uses Tavily Search API for web search.

2. 📄 Reader Agent

The Reader Agent analyzes the search results and selects relevant sources for deeper reading.

Responsibilities:
Select relevant URLs
Scrape web pages
Extract useful text
Remove unnecessary HTML elements
Provide deeper research content

The project uses:

Requests
BeautifulSoup

for web-page extraction.

3. ✍️ Writer Chain

The Writer Chain converts the collected research into a structured research report.

It generates sections such as:

Introduction
Key Findings
Conclusion
Sources

The Writer Chain is designed to produce reports that are:

Structured
Clear
Professional
Detailed
Based on gathered research
4. 🧐 Critic Chain

The Critic Chain evaluates the generated report.

It provides:

Score: X/10

Strengths:
- ...
- ...

Areas to Improve:
- ...
- ...

One line verdict:
...

This creates an additional quality-control stage before the research is considered complete.

🧠 Why Multi-Agent?

A traditional chatbot generally follows:

User → AI → Answer

ResearchMind follows:

User
  ↓
Search
  ↓
Read
  ↓
Write
  ↓
Critic
  ↓
Final Report

Each component has a specific responsibility.

This makes the system more suitable for research-oriented tasks because the workflow separates information gathering, content extraction, writing, and evaluation.

🛠️ Technologies Used
Technology	Purpose
Python	Core programming language
LangChain	AI application and agent framework
LangGraph	Agent workflow execution
Groq	Fast LLM inference
Tavily	Web search
BeautifulSoup	Web scraping
Requests	HTTP requests
Streamlit	Web interface
python-dotenv	Environment variable management
📁 Project Structure
ResearchMind/
│
├── app.py
├── agents.py
├── tools.py
├── pipeline.py
├── requirements.txt
├── .gitignore
│
├── 0.6.0
├── 1.0.0
├── 1.1
└── 5.0.0
app.py

Contains the Streamlit user interface and research pipeline execution.

agents.py

Contains:

Search Agent
Reader Agent
Writer Chain
Critic Chain
tools.py

Contains the tools used by the agents:

Web search
URL scraping
pipeline.py

Contains the research workflow/pipeline logic.

requirements.txt

Contains the Python dependencies required to run the project.

⚙️ Installation
1. Clone the repository
git clone https://github.com/kishorxxrv/Researchmind.git
cd Researchmind
2. Create a virtual environment
Windows
python -m venv venv

Activate it:

venv\Scripts\activate
Linux / macOS
python3 -m venv venv
source venv/bin/activate
3. Install dependencies
pip install -r requirements.txt
🔑 Environment Variables

Create a .env file in the project directory.

GROQ_API_KEY=your_groq_api_key
TAVILY_API_KEY=your_tavily_api_key
GROQ_MODEL=openai/gpt-oss-120b

⚠️ Never upload your .env file to GitHub.

The project .gitignore already excludes:

.env
venv/
__pycache__/
*.pyc
▶️ Run the Application

Start the Streamlit application:

streamlit run app.py

Then open the local URL shown by Streamlit, usually:

http://localhost:8501
💡 Example Usage

Enter a research topic such as:

Latest developments in Artificial Intelligence in 2026

ResearchMind will:

Search the web
Collect relevant sources
Scrape selected sources
Generate a research report
Critically evaluate the report
Display the final result in the Streamlit interface
📊 Example Workflow
                 ┌─────────────────┐
                 │   User Topic    │
                 └────────┬────────┘
                          ↓
                 ┌─────────────────┐
                 │  Search Agent   │
                 │    (Tavily)     │
                 └────────┬────────┘
                          ↓
                 ┌─────────────────┐
                 │  Reader Agent   │
                 │ Web Scraping    │
                 └────────┬────────┘
                          ↓
                 ┌─────────────────┐
                 │  Writer Chain   │
                 │ Research Report │
                 └────────┬────────┘
                          ↓
                 ┌─────────────────┐
                 │  Critic Chain   │
                 │ Quality Review  │
                 └────────┬────────┘
                          ↓
                 ┌─────────────────┐
                 │  Final Report   │
                 └─────────────────┘
🚀 Key Features
🔍 Automated web research
🤖 Multi-agent AI architecture
📄 Web content extraction
✍️ Automated research report generation
🧐 AI-powered report evaluation
📊 Structured research output
⚡ Fast LLM inference using Groq
🌐 Interactive Streamlit interface
📥 Downloadable research report
🔐 Environment-variable based API key management
🔮 Future Improvements

ResearchMind can be extended with several advanced features.

📊 Data Mining

Add data-mining capabilities to:

Extract structured information from multiple sources
Identify patterns
Compare datasets
Perform statistical analysis
Generate visualizations
🧠 Better Source Verification

Add source-ranking and fact-verification agents to improve research reliability.

📚 PDF Research

Allow users to upload:

Research papers
PDFs
Documents
Books

and let ResearchMind analyze them.

🗃️ Research Memory

Add a vector database so the system can remember previous research and retrieve relevant information.

📈 Data Visualization

Automatically generate:

Charts
Graphs
Tables
Statistical summaries

from collected research data.

🌐 Multi-language Research

Support research and report generation in languages such as:

English
Nepali
Hindi
🆚 ResearchMind vs Traditional Chatbots
Feature	Traditional Chatbot	ResearchMind
Web Search	Limited/varies	✅
Source Collection	Manual/limited	✅
Web Scraping	❌	✅
Multi-Agent Workflow	❌	✅
Automated Report	✅	✅
Report Criticism	❌	✅
Source-Based Research	Limited	✅
Specialized Agents	❌	✅
Downloadable Report	Usually limited	✅

ResearchMind is designed specifically around a research workflow, rather than simply providing a conversational answer.

🎓 Academic Value

This project demonstrates practical implementation of:

Artificial Intelligence
Large Language Models
AI Agents
Multi-Agent Systems
Natural Language Processing
Web Search
Web Scraping
Prompt Engineering
Workflow Automation
Generative AI
Human-AI interaction

It can also be extended toward data mining and intelligent information retrieval.

👨‍💻 Author

Kishor Karki

GitHub:
@kishorxxrv

📄 License

This project is intended for educational and research purposes.

⭐ If you like this project

Consider giving the repository a ⭐ on GitHub.

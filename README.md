ResearchMind

A multi-agent research assistant. Give it a topic and it searches the web, reads the sources, writes a structured report, and reviews the report's quality.

Live demo: https://researchmind9.streamlit.app/

How it works

A single prompt to an LLM mixes searching, reading, writing and checking in one step. ResearchMind splits them into four stages, each handled by a dedicated component:

Topic -> Search Agent -> Reader Agent -> Writer Chain -> Critic Chain -> Final report
Stage	Responsibility
Search Agent	Finds recent, relevant sources on the web (Tavily Search API) and collects URLs and snippets
Reader Agent	Picks the most relevant URLs, scrapes the pages and strips unnecessary HTML (Requests, BeautifulSoup)
Writer Chain	Produces a structured report: Introduction, Key Findings, Conclusion, Sources
Critic Chain	Reviews the report and returns a score out of 10, strengths, areas to improve and a one-line verdict
Tech stack
Python
LangChain and LangGraph (agents and workflow)
Groq (LLM inference)
Tavily (web search)
Requests and BeautifulSoup (page scraping)
Streamlit (web interface)
python-dotenv (environment variables)
Project structure
ResearchMind/
├── app.py            # Streamlit UI, runs the research pipeline
├── agents.py         # Search Agent, Reader Agent, Writer Chain, Critic Chain
├── tools.py          # Web search and URL scraping tools
├── pipeline.py       # Research workflow logic
├── requirements.txt
└── .gitignore
Setup

1. Clone the repository

bash
git clone https://github.com/kishorxxrv/Researchmind.git
cd Researchmind

2. Create and activate a virtual environment

bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux / macOS
source venv/bin/activate

3. Install dependencies

bash
pip install -r requirements.txt

4. Configure environment variables

Create a .env file in the project root:

env
GROQ_API_KEY=your_groq_api_key
TAVILY_API_KEY=your_tavily_api_key
GROQ_MODEL=openai/gpt-oss-120b

.env is listed in .gitignore. Do not commit it.

Run
bash
streamlit run app.py

Open the URL Streamlit prints, usually http://localhost:8501.

Usage
Enter a research topic, for example: Latest developments in Artificial Intelligence in 2026.
The app searches, reads the selected sources, writes the report and reviews it.
The report and the critic's evaluation appear in the interface, and the report can be downloaded.
Features
Automated web research with source collection
Web page content extraction
Structured report generation
Automated report evaluation (score, strengths, improvements)
Downloadable report
API keys managed through environment variables
Roadmap
Source ranking and fact verification
PDF and document upload for analysis
Vector-database memory for earlier research
Charts and tables from collected data
Multi-language reports (English, Nepali, Hindi)
Author

Kishor Karki - @kishorxxrv

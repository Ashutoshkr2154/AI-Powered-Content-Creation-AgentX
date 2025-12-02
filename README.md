🚀 AgentX - AI-Powered Content Creator

AgentX is an autonomous multi-agent content generation pipeline. It transforms a simple topic into a fully researched, SEO-optimized, and formatted blog post with a custom AI-generated image.

This project has been migrated to use the Euri API (OpenAI-compatible) for cost-effective and high-performance inference.

✨ Features

🤖 Multi-Agent Workflow:

Research Agent: Scrapes and summarizes factual background info.

Outline Agent: Structures the content logically.

Writer Agent: Drafts engaging, human-like content.

Editor Agent: Refines grammar, tone, and flow.

SEO Agent: Extracts high-value keywords.

Image Agent: Generates relevant visuals (via Flux/DALL-E).

⚙️ Dual Pipelines: Switch between linear Chains (LangChain) and stateful Graphs (LangGraph).

🖥️ Dual Interface:

CLI: Quick generation from the terminal.

Web UI: User-friendly Flask dashboard.

mb Exports: Automatically saves results as Markdown (.md) and PDF (.pdf).

🛠️ Tech Stack

Python 3.10+

Euri API (LLM & Image Generation)

LangChain & LangGraph (Orchestration)

Flask (Web Backend)

OpenAI SDK (Client)

FPDF (PDF Generation)

🚀 Getting Started

1. Clone the Repository

git clone https://github.com/Ashutoshkr2154/AI-Powered-Content-Creation-AgentX

cd agentx-content-creator


2. Create a Virtual Environment (Recommended)

# Windows
python -m venv venv
venv\Scripts\activate

# Mac/Linux
python3 -m venv venv
source venv/bin/activate


3. Install Dependencies

pip install -r requirements.txt


4. Configure Environment Variables

Create a file named .env in the root directory and add your Euri API key:

# .env file
EURI_API_KEY=your_actual_euri_api_key_here


🖥️ Usage

Option A: Run the Web Interface (Recommended)

Start the Flask server to use the graphical interface.

python app.py


Open your browser at http://127.0.0.1:5000

Enter a topic, select a tone, and click Generate.

Download your PDF/Markdown files directly from the UI.

Option B: Run the CLI

Run the pipeline directly in your terminal.

python main.py


Follow the on-screen prompts.

Check the console for real-time agent feedback.

📂 Project Structure

agentx-content-creator/
├── agents/                 # Logic for individual AI agents
│   ├── editor_agent.py
│   ├── image_agent.py
│   ├── langchain_agents.py
│   ├── langgraph_pipeline.py
│   ├── outline_agent.py
│   ├── research_agent.py
│   └── writer_agent.py
├── static/
│   ├── css/                # Stylesheets
│   └── exports/            # Generated PDFs and Markdown files
├── templates/
│   └── index.html          # Web UI HTML
├── utils/
│   └── exporter.py         # PDF and File saving logic
├── .env                    # API Keys (Not pushed to GitHub)
├── .gitignore              # Files to ignore
├── app.py                  # Flask Entry Point
├── main.py                 # CLI Entry Point
└── requirements.txt        # Python Dependencies


🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

Fork the project

Create your Feature Branch (git checkout -b feature/AmazingFeature)

Commit your changes (git commit -m 'Add some AmazingFeature')

Push to the Branch (git push origin feature/AmazingFeature)

Open a Pull Request

📄 License

This project is licensed under the MIT License.
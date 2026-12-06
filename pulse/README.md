# 🌾 Sankranthi 2027 - Sankranthi Pulse

## Cultural, Business and Harvesting Sentiment Analysis

### Project Overview

Sankranthi Pulse is an AI-powered research and sentiment analysis project designed to analyze cultural celebrations, business opportunities, and agricultural harvesting trends for Sankranthi 2027 across five South Indian states.

### States Covered

1. Andhra Pradesh
2. Telangana
3. Tamil Nadu
4. Kerala
5. Karnataka

### Key Features

- Google Gemini AI integration
- LangChain-based AI research
- Five-state regional analysis
- Cultural sentiment analysis
- Business sentiment analysis
- Agricultural harvesting analysis
- Business region identification
- Reliable source identification
- Evidence-based research
- Structured JSON report generation
- JSON validation
- Automated testing

### Technology Stack

- Python
- Google Gemini API
- LangChain
- Streamlit
- JSON
- Git and GitHub

### Project Structure

```text
prompt_auto/
│
├── pulse/
│   └── research.py
│
├── data/
│   └── sankranthi_2027_report.json
│
├── docs/
├── examples/
├── tests/
│   └── test_research.py
│
├── main.py
├── simple_prompt.py
├── requirements.txt
├── README.md
├── .gitignore
└── .env.example
```

### Installation

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Configure your Google Gemini API key in the `.env` file:

```text
GOOGLE_API_KEY=your_api_key_here
```

### Run Application

```bash
streamlit run main.py
```

### Run Tests

```bash
python -m unittest discover -s tests -v
```

### Output

The application generates a structured JSON research report containing:

- Five-state sentiment analysis
- Cultural insights
- Business opportunities
- Harvesting insights
- Regional comparisons
- Research sources
- Recommendations
- Data limitations

### Security

API keys and confidential credentials must never be uploaded to GitHub.

### Project Objective

To develop an AI-powered regional festival intelligence platform that supports cultural research, business insights, and agricultural trend analysis for Sankranthi 2027.

### Author

Developed as an AI Research and Sentiment Analysis Project.
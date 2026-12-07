
# InsightAI – LLM-Powered Business Intelligence Assistant

## Project Overview
InsightAI is an AI-powered business intelligence and data analytics assistant that helps users explore retail business data through interactive dashboards and natural-language questions.

It combines traditional data analytics with a locally hosted Large Language Model (LLM).

## Key Features
- Interactive business intelligence dashboard
- Revenue, orders and customer KPI analysis
- Monthly sales trend visualization
- Top 10 product performance analysis
- Country-wise revenue analysis
- Top 10 customer revenue analysis
- Natural-language chatbot
- AI-generated business insights using Llama 3.2

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Programming |
| Pandas | Data cleaning and analysis |
| NumPy | Numerical operations |
| Streamlit | Interactive dashboard |
| Plotly | Data visualization |
| Ollama | Local LLM integration |
| Llama 3.2 | AI-generated responses |

## Dataset
UCI Online Retail Dataset.

The dataset contains retail transaction information, including:
- Invoice number
- Product description
- Quantity
- Invoice date
- Unit price
- Customer ID
- Country

## Project Architecture

1. Load the retail dataset using Pandas.
2. Clean and preprocess transaction records.
3. Calculate business KPIs.
4. Visualize business performance using Plotly.
5. Prepare business summaries for the LLM.
6. Generate natural-language responses using Llama 3.2 through Ollama.

## Installation

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd InsightAI
```

Create a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

Install dependencies:

```bash
pip install pandas numpy openpyxl streamlit plotly ollama
```

Download the Llama model:

```bash
ollama pull llama3.2:3b
```

Run the application:

```bash
streamlit run app.py
```

## Project Structure

```text
InsightAI/
├── app.py
├── chatbot.py
├── data/
├── modules/
│   ├── data_loader.py
│   ├── data_cleaning.py
│   └── analytics.py
├── README.md
└── .gitignore
```

## Future Improvements
- Advanced natural-language data querying
- Customer segmentation
- Sales forecasting
- Conversation memory
- Automated business reports

## Author
Ritika Nanda

B.Tech – Artificial Intelligence and Machine Learning

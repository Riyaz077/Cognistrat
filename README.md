# CogniStrat — Cognitive Decision Intelligence Framework

### Transform Data Into Decisions. Simulate Strategies. Drive Better Outcomes.

CogniStrat is an interactive decision intelligence platform that transforms raw business datasets into actionable insights, predictive analytics, and strategic recommendations. Combining automated data profiling, predictive driver analysis, multi-scenario simulations, and intelligent decision support, it provides a unified environment for exploring business performance and evaluating strategic opportunities.

Designed to bridge the gap between data analytics and business decision-making, CogniStrat enables users to understand what drives performance, simulate alternative strategies, quantify potential outcomes, and track decisions against actual results.

---

## Overview

CogniStrat brings business intelligence, predictive modelling, scenario planning, and strategic decision support together in a unified application.

Upload a dataset, identify important business drivers, select a target KPI, experiment with different strategic levers, and compare potential outcomes before committing to a decision.

The platform features a premium single-page interface with intuitive navigation, interactive visualizations, and a structured workflow for turning data into informed business strategies.

## Key Features

### 01. Executive Intelligence Dashboard
- Automated dataset profiling and KPI identification.
- Data completeness, missing-value, and quality assessment.
- Plain-language business situation analysis.
- Identification of potential risks and growth opportunities.
- Interactive overview of important business metrics.

### 02. Advanced Business Analytics
- Driver impact and feature relationship analysis.
- Trend and time-series exploration.
- Segment-level performance comparisons.
- Correlation analysis and interactive visualizations.
- Comprehensive data profiling and statistical summaries.

### 03. Multi-Scenario Simulation Workspace
- Multivariate predictive modelling using Ridge Regression.
- Simultaneous evaluation of three business scenarios.
- Adjustable strategic levers and operational parameters.
- Combined KPI outcome predictions with uncertainty estimates.
- Scenario comparison based on growth potential, risk, and implementation effort.
- Dynamic strategy ranking with customizable objective weights.

### 04. AI Strategy Advisor
- Interactive, rule-based business intelligence assistant.
- Answers questions about KPI performance and business drivers.
- Evaluates hypothetical business changes.
- Identifies unusual observations and potential outliers.
- Generates data-driven strategic recommendations.

### 05. Strategic Decision Tracker
- Commit and record selected business strategies.
- Maintain a history of strategic decisions.
- Record actual business outcomes.
- Compare predicted and actual performance.
- Evaluate forecast errors and decision effectiveness.

### 06. Flexible Data Integration
- Upload datasets in multiple supported formats.
- Automatic data profiling and column identification.
- Support for CSV, TSV, TXT, JSON, XLSX, XLS, and ODS files.
- Bundled sample business dataset for immediate exploration.
- Interactive dataset analysis without requiring a predefined schema.

---

## How It Works

CogniStrat follows a structured decision intelligence workflow:

1. **Ingest:** Upload a business dataset or load the bundled sample.
2. **Profile:** Examine data quality, distributions, missing values, and important variables.
3. **Analyze:** Identify performance drivers, correlations, trends, and segment-level patterns.
4. **Simulate:** Adjust strategic variables and evaluate multiple what-if scenarios.
5. **Evaluate:** Compare predicted KPI outcomes, uncertainty, risk, and implementation effort.
6. **Recommend:** Use the Strategy Advisor to explore potential business actions.
7. **Track:** Record strategic decisions and compare actual results against forecasts.

---

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Application Framework | Streamlit |
| Data Processing | Pandas, NumPy |
| Predictive Modelling | Scikit-learn, Ridge Regression |
| Data Visualization | Plotly |
| Statistical Analysis | Correlation and Regression Analysis |
| Data Formats | CSV, TSV, TXT, JSON, Excel, ODS |
| Configuration | TOML |

---

## Project Architecture

```text
Cognistrat/
│
├── app.py
│   └── Main application interface, navigation,
│       dashboards, charts, and user interactions
│
├── engine.py
│   └── Data ingestion, profiling, predictive modelling,
│       scenario simulation, and strategy advisor
│
├── data/
│   └── sample_business_data.csv
│
├── .streamlit/
│   └── config.toml
│
├── requirements.txt
│
├── README.md
│
└── .gitignore
```

---

## Installation & Local Setup

### Prerequisites
- Python 3.10 or newer
- Git
- Visual Studio Code (recommended)

### 1. Clone the Repository

```bash
git clone https://github.com/Riyaz077/Cognistrat.git
```

### 2. Navigate to the Project Directory

```bash
cd Cognistrat
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

macOS / Linux:

```bash
source .venv/bin/activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Launch the Application

```bash
streamlit run app.py
```

Access the application at:

```text
http://localhost:8501
```

---

## Getting Started

Once the application launches:

- Select **Load sample data** to explore the platform using the bundled business dataset.
- Alternatively, upload your own dataset using the dataset upload option.
- Navigate through Overview and Insights to understand business performance.
- Select a target KPI and explore its influencing variables.
- Open the Simulation Workspace to configure and compare three strategic scenarios.
- Use the AI Strategy Advisor to investigate business questions.
- Record your preferred strategy in the Decision Tracker and evaluate its actual performance later.

---

## Deployment

CogniStrat can be deployed using Streamlit Community Cloud.

1. Push the project repository to GitHub.
2. Visit https://share.streamlit.io/.
3. Select **Create app**.
4. Connect your GitHub repository.
5. Select the `main` branch.
6. Set `app.py` as the main application file.
7. Select **Deploy**.

Dependencies are installed automatically using `requirements.txt`.

---

## Important Considerations & Limitations

- The predictive engine uses Ridge Regression; its predictions represent statistical relationships rather than proven causal effects.
- Scenario predictions depend on the quality, structure, and distribution of the uploaded dataset.
- Only the first worksheet of an Excel workbook is processed.
- The rule-based Strategy Advisor is not a generative AI or large language model.
- Decision Tracker records are stored locally in the browser or application environment, depending on the implementation. Streamlit Cloud local files may reset when the application restarts.
- Persistent decision history requires an external database or durable storage solution.

---

## Future Enhancements

- Advanced machine learning models and ensemble forecasting.
- Explainable AI and feature attribution.
- Automated strategy optimization.
- Monte Carlo simulation and probabilistic forecasting.
- Advanced scenario sensitivity analysis.
- Persistent decision management through database integration.
- Generative AI-powered strategic consultation.

---

## Project Information

**Project:** CogniStrat — Cognitive Decision Intelligence Framework

**Category:** Business Intelligence | Predictive Analytics | Decision Intelligence

**Developer:** Mohamed Riyaz S.

**Repository:** https://github.com/Riyaz077/Cognistrat

---

### CogniStrat

Transform Data Into Decisions. Simulate Strategies. Drive Better Outcomes.

Designed & Developed by **Mohamed Riyaz S.**

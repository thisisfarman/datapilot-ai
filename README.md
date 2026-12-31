# DataPilot AI 🚀
### Autonomous AI Data Analyst & Machine Learning Platform

DataPilot AI is an intelligent, agent-powered data analysis and machine learning platform that allows users to interact with their datasets using natural language.

Built using **LangGraph, Groq, Python, Pandas, Scikit-learn, and Streamlit**, DataPilot AI simplifies data exploration, statistical analysis, visualization, and machine learning workflows.

Instead of manually writing code for every analytical task, users can upload their CSV datasets and ask questions in plain English. The AI agent understands the request, selects the appropriate tools, processes the data, and presents meaningful results.

---

## ✨ Key Features

### 1. Multi-Dataset Management
- Upload multiple CSV datasets.
- Register and manage uploaded datasets.
- Retrieve and inspect individual datasets.
- Work with multiple datasets in analytical workflows.

### 2. Intelligent Data Analysis
- Dataset row and column information.
- Missing value detection.
- Duplicate record identification.
- Numerical column statistics.
- Mean, median, standard deviation, minimum and maximum.
- Potential outlier detection using the IQR method.

### 3. Natural Language Data Querying
- Interact with datasets using natural language.
- Perform data filtering and aggregation.
- Ask questions about uploaded datasets.
- Execute analytical operations through AI-powered tool selection.

### 4. Machine Learning Integration
- Classification and regression workflows.
- Dataset-based model training.
- Prediction on data.
- Model evaluation and performance metrics.
- Accuracy and other relevant evaluation results.

### 5. Data Visualization
- Generate visualizations from uploaded datasets.
- Explore data through graphical representations.
- Understand analytical results visually.

### 6. Dataset Operations
- Join multiple datasets.
- Export processed data to CSV.
- Export results to Excel.

---

## 🏗️ System Architecture

```text
                  USER
                    |
                    v
             STREAMLIT UI
                    |
          CSV Upload + Chat Input
                    |
                    v
              LANGGRAPH AGENT
                    |
              GROQ LLM
                    |
          Understand User Intent
                    |
                    v
             TOOL SELECTION
                    |
       +------------+------------+
       |            |            |
       v            v            v
   DATA ANALYSIS   ML TOOLS   DATA OPERATIONS
       |            |            |
       |        Classification   |
       |        Regression       |
       |        Prediction       |
       |        Evaluation       |
       |                         |
       +------------+------------+
                    |
                    v
             PANDAS / NUMPY
                    |
                    v
          RESULTS + VISUALIZATIONS
                    |
                    v
                STREAMLIT
```

---

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Frontend | Streamlit |
| AI Orchestration | LangGraph |
| LLM | Groq |
| LLM Integration | LangChain |
| Data Processing | Pandas, NumPy |
| Machine Learning | Scikit-learn |
| Visualization | Plotly |
| Dataset Handling | CSV, Excel |
| Version Control | Git, GitHub |

---

## 📂 Project Structure

```text
CSV intelligent agent/
│
├── main.py
├── langgraph_workflow.py
│
├── services/
│   ├── dataset_register.py
│   ├── dataset_tools.py
│   ├── query_tools.py
│   ├── join_tools.py
│   ├── profilling_tool.py
│   ├── statistical_tools.py
│   ├── visualization_tools.py
│   ├── export_tools.py
│   │
│   └── ml/
│       └── ...
│
├── requirements.txt
├── .gitignore
└── README.md
```

---

## ⚙️ Installation and Setup

### Prerequisites

- Python 3.10+
- Git
- Groq API key

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/datapilot-ai.git
```

```bash
cd datapilot-ai
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the Groq API key

Create the following directory and file:

```text
.streamlit/
    secrets.toml
```

Add your API key:

```toml
chatgroq = "YOUR_GROQ_API_KEY"
```

Never commit your API key or secrets file to GitHub.

### 5. Run the application

```bash
streamlit run main.py
```

Open the local Streamlit URL displayed in your terminal.

---

## 💬 Example Use Cases

### Dataset Analysis

**User:**
"Analyze all uploaded datasets and show missing values, duplicates, numerical statistics and potential outliers using the IQR method."

**DataPilot:**
Inspects the uploaded datasets and returns structured analytical results.

### Data Querying

**User:**
"Calculate the total sales and identify the highest-performing category."

**DataPilot:**
Uses the appropriate data analysis tools to retrieve the requested information.

### Machine Learning

**User:**
"Build a model to predict customer churn."

**DataPilot:**
Supports classification or regression workflows, trains a model, generates predictions and presents relevant evaluation metrics.

### Dataset Joining

**User:**
"Join customers.csv and orders.csv using customer_id."

**DataPilot:**
Uses the dataset joining functionality to combine the datasets.

---

## 🔐 Important Implementation Notes

- Dataset operations are performed programmatically using Python tools.
- The LLM coordinates analytical workflows and tool selection.
- Raw datasets are processed using Pandas rather than being unnecessarily passed into the LLM.
- Model evaluation is performed using machine learning metrics.
- API credentials should be stored securely using Streamlit secrets.

---

## 🎯 Project Objective

The objective of DataPilot AI is to make data analysis and machine learning more accessible through intelligent agent-based workflows.

It combines LLM-powered reasoning, tool execution, data processing and machine learning into a single interactive application.

---

## 👨‍💻 Author

**Mohammed Farman Ibrahim**

- GitHub: [thisisfarman](https://github.com/thisisfarman)
- LinkedIn: [Mohammed Farman Ibrahim](https://www.linkedin.com/in/mohammed-farman-ibrahim-a7b55334b/)

---

⭐ If you find this project interesting, consider giving it a star!

**DataPilot AI — From Raw Data to Intelligent Insights.**

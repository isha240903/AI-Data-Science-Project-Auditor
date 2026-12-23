AI Data Science Project Auditor

An AI-powered application that audits Data Science projects by detecting dataset quality issues, Python code problems, and Jupyter Notebook issues. It also uses an LLM to explain findings and provide recommendations.

Features

Dataset Auditing: Detects missing values, duplicate records, invalid numeric values, negative values, and outliers.

Python Code Auditing: Checks Python syntax and identifies unused imports.

Jupyter Notebook Auditing: Checks notebook code cells for syntax errors and unused imports.

AI-Powered Explanations: Uses the Groq API to explain detected issues and suggest possible fixes.

Audit Dashboard: Displays quality scores, issue counts, and risk assessments.

Downloadable Reports: Generates downloadable JSON audit reports.

Technologies Used

Python

Pandas and NumPy

Streamlit

Abstract Syntax Tree (AST)

nbformat

Groq API

LLM (openai/gpt-oss-120b)

Project Structure

AI-Data-Science-Project-Auditor/
│
├── audit_engine/
│   ├── code_auditor.py
│   ├── dataset_profiler.py
│   ├── llm_explainer.py
│   └── notebook_auditor.py
│
├── frontend/
│   └── app.py
│
├── main.py
├── requirements.txt
├── test_code.py
├── test_dataset.csv
└── .gitignore

Installation and Setup

Clone the repository:

git clone https://github.com/isha240903/AI-Data-Science-Project-Auditor.git

Navigate to the project folder:

cd AI-Data-Science-Project-Auditor

Create a virtual environment:

python -m venv .venv

Activate the environment on Windows:

.venv\Scripts\activate

Install dependencies:

pip install -r requirements.txt
pip install groq

Create a .env file in the project root and add your Groq API key:

GROQ_API_KEY=your_groq_api_key

Keep your API key private. Do not upload the .env file.

Run the Application

streamlit run frontend/app.py

Open the local URL displayed in your terminal to access the application.

Supported File Formats

CSV

Excel (.xlsx)

Python (.py)

Jupyter Notebook (.ipynb)

Future Scope

Machine learning model evaluation auditing.

Data leakage detection.

Automated code improvement suggestions.

Support for larger datasets and complete project folders.

Author

Isha

GitHub: isha240903 

## Application Screenshots

### Audit Dashboard
![Audit Dashboard](screenshots/dashboard.png)

### Audit Findings
![Audit Findings](screenshots/audit_findings.png)

### AI-Powered Explanation
![AI Explanation](screenshots/ai_explanation.png)
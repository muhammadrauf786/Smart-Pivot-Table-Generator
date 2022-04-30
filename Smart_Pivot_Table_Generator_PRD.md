# Product Requirements Document (PRD)

**Project Title:** Day 078 - Smart Pivot Table Generator
**Category:** Python & Pandas - AI Data Engineering
**Target Audience:** Financial Analysts, Marketing Managers.

## 1. Executive Summary & Objective
Creating the right pivot table requires knowing the data well. The "Smart Pivot Table Generator" allows a user to ask a natural language question (e.g., "Show me the total revenue per product category, broken down by month") and automatically translates it into the correct `pd.pivot_table()` code, executing it and saving the result to Excel.

## 2. Core Features & Capabilities
- **NL to Pivot:** LLM converts English questions into precise Pandas parameters (`index`, `columns`, `values`, `aggfunc`).
- **Data Validation:** Checks if the requested columns actually exist in the dataframe before attempting the pivot.
- **Multi-Sheet Excel Export:** Can generate multiple pivot tables based on an array of questions and save them into separate tabs of an `.xlsx` file.

## 3. Technical Specifications & Architecture
- **Language:** Python 3.9+
- **Paradigm:** Natural Language to Code.
- **Argument Parsing:** `sys.argv`.
- **Dependencies:** `python-dotenv`, `openai`, `pandas`, `openpyxl`.

### 3.1 Required Directory Structure
```text
Day_078_Smart_Pivot_Table_Generator/
├── Day_078_Smart_Pivot_Table_Generator_PRD.md
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
├── src/
│   ├── __init__.py
│   ├── nl_parser.py
│   ├── pivot_engine.py
│   └── excel_exporter.py
└── tests/
    ├── __init__.py
    └── test_pivot.py
```

## 4. Organic Git & Anti-Bot Strategy
- **README Style:** "Business Intelligence" style. Shows examples of natural language converting to Excel reports.
- **Commit Strategy (Backdating Script):**
  - **Commit 1:** Message: `Init Smart Pivot Generator`.
  - **Commit 2:** Message: `Add NLP to Pandas mapping`.
  - **Commit 3:** Message: `Integrate openpyxl for multi-sheet Excel export`.

## 5. Security & Edge Cases
- **Aggregation Hallucinations:** The user might ask for "the average", but the LLM uses `sum`. The script must enforce strict validation against allowed aggregation functions (`mean`, `sum`, `count`, `max`, `min`).

# Autonomous SQL Analyst 📊🤖

[![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![LangChain](https://img.shields.io/badge/LangChain-SQL_Agents-green)](https://github.com/langchain-ai/langchain)
[![OpenAI](https://img.shields.io/badge/OpenAI-GPT--4o-black)](https://openai.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

**Autonomous SQL Analyst** is an advanced AI system designed to bridge the gap between natural language and structured data. By leveraging LLMs (like GPT-4o) and LangChain's SQL agents, this tool allows users to query databases using plain English. The agent autonomously explores the database schema, constructs optimized SQL queries, executes them, and synthesizes the results into clear, actionable insights.

## 🌟 Key Features

- **🗣️ Natural Language to SQL**: Ask complex data questions in English (e.g., "What was our highest-selling product category in Q3?").
- **🔍 Autonomous Schema Exploration**: The agent automatically identifies relevant tables, columns, and relationships.
- **🛡️ Safe Execution**: Built-in guardrails to prevent destructive queries (e.g., DELETE, DROP).
- **📈 Data Synthesis**: Beyond just raw data, the agent explains *what* the results mean for your business.
- **🔌 Database Agnostic**: Supports SQLite, PostgreSQL, MySQL, and more via SQLAlchemy.

## 🏗️ How it Works

1.  **Input**: User provides a natural language question.
2.  **Plan**: The agent retrieves the database schema and plans the necessary joins and aggregations.
3.  **Execute**: An optimized SQL query is generated and executed against the database.
4.  **Refine**: If the query fails or returns no results, the agent self-corrects and tries again.
5.  **Visualize/Explain**: Results are formatted and explained in context.

## 🚀 Getting Started

### Prerequisites
- Python 3.9+
- OpenAI API Key

### Installation
`ash
git clone https://github.com/samraat22/Autonomous-SQL-Analyst.git
cd Autonomous-SQL-Analyst
pip install -r requirements.txt
`

### Usage
`python
from analyst import SQLAnalyst

# Initialize with your database URI
analyst = SQLAnalyst(db_uri="sqlite:///sales_data.db")

# Ask a question
response = analyst.ask("Show me the monthly revenue growth for 2024.")
print(response)
`

## 🛠️ Tech Stack
- **Framework**: LangChain
- **LLM**: OpenAI GPT-4o / GPT-3.5
- **ORM**: SQLAlchemy
- **Environment**: Python-dotenv

---
Developed with ❤️ by [Samraat](https://github.com/samraat22)
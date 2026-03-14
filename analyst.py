import os
from langchain_community.agent_toolkits import create_sql_agent
from langchain_openai import ChatOpenAI
from langchain_community.utilities import SQLDatabase
from dotenv import load_dotenv

load_dotenv()

class SQLAnalyst:
    """
    An autonomous SQL Data Analyst that translates natural language questions
    into executable SQL queries and provides human-readable insights.
    """
    def __init__(self, db_uri: str, model: str = "gpt-4o"):
        self.db = SQLDatabase.from_uri(db_uri)
        self.llm = ChatOpenAI(model=model, temperature=0)
        
        # Create the SQL Agent
        self.agent_executor = create_sql_agent(
            self.llm,
            db=self.db,
            agent_type="openai-tools",
            verbose=True
        )

    def ask(self, question: str) -> str:
        """Process a natural language question and return the result."""
        print(f"--- ANALYZING QUESTION: {question} ---")
        try:
            response = self.agent_executor.invoke({"input": question})
            return response["output"]
        except Exception as e:
            return f"An error occurred while analyzing the data: {str(e)}"

    def get_schema(self) -> str:
        """Retrieve the database schema for context."""
        return self.db.get_table_info()

if __name__ == "__main__":
    # Sample Mock Run using SQLite
    # analyst = SQLAnalyst(db_uri="sqlite:///sales.db")
    # print(analyst.ask("Which region had the highest revenue growth in the last quarter?"))
    pass
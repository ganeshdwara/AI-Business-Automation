
import asyncio

from app.llm.gemini_provider import GeminiProvider
from app.tools.research_mcp_client import run_research_tools
from app.tools.research_database_client import save_research_to_database


class ResearchAgent:

    def __init__(self):
        self.llm = GeminiProvider()

    def research(self, query):

        research_data = asyncio.run(
            run_research_tools(query)
        )

        prompt = f"""
        You are a professional Business Research Analyst.

        USER QUERY:
        {query}

        RESEARCH DATA FROM MCP TOOLS:
        {research_data}

        Prepare a structured research report containing:

        1. Business overview
        2. Target customers
        3. Market opportunities
        4. Industry trends and research areas
        5. Competitor considerations
        6. Business challenges
        7. Recommendations

        Important:
        - Do not invent market statistics.
        - Clearly distinguish assumptions from verified facts.
        - Mention when additional research is required.
        """

        report = self.llm.generate_response(prompt)

        # Save research report into MongoDB
        save_result = asyncio.run(
            save_research_to_database(query, report)
        )

        print("\nMongoDB:", save_result)

        return report

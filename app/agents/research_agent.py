
import asyncio

from app.llm.gemini_provider import GeminiProvider
from app.tools.research_mcp_client import run_research_tools


class ResearchAgent:

    def __init__(self):
        self.llm = GeminiProvider()

    def research(self, query):

        # Step 1: Call Research MCP tools
        research_data = asyncio.run(
            run_research_tools(query)
        )

        # Step 2: Send MCP results to Gemini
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

        return self.llm.generate_response(prompt)

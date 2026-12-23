
import json
import asyncio

from app.llm.gemini_provider import GeminiProvider
from app.tools.finance_mcp_client import calculate_financial_metrics


class FinanceAnalystAgent:

    def __init__(self):
        self.llm = GeminiProvider()

    def analyse_finances(self, business_analysis, marketing_strategy):

        # Step 1: Generate financial assumptions
        prompt = f"""
        You are a professional Financial Analyst.

        BUSINESS ANALYSIS:
        {business_analysis}

        MARKETING STRATEGY:
        {marketing_strategy}

        Estimate the following financial values in INR:

        - revenue
        - expenses
        - investment
        - return_amount

        Return only valid JSON.

        Example structure:
        {{
            "revenue": 100000,
            "expenses": 60000,
            "investment": 50000,
            "return_amount": 75000
        }}

        All figures must be realistic estimates.
        """

        assumptions_text = self.llm.generate_response(prompt)

        # Remove Markdown code fences
        assumptions_text = assumptions_text.strip()

        if assumptions_text.startswith("```"):
            assumptions_text = assumptions_text.replace("```json", "")
            assumptions_text = assumptions_text.replace("```", "")

        # Parse JSON
        assumptions = json.loads(assumptions_text.strip())

        revenue = float(assumptions["revenue"])
        expenses = float(assumptions["expenses"])
        investment = float(assumptions["investment"])
        return_amount = float(assumptions["return_amount"])

        # Step 2: Calculate financial metrics using MCP
        metrics = asyncio.run(
            calculate_financial_metrics(
                revenue,
                expenses,
                investment,
                return_amount
            )
        )

        # Step 3: Generate final financial report
        final_prompt = f"""
        You are a professional Financial Analyst.

        Financial assumptions:
        {assumptions}

        Actual calculated metrics from MCP tools:
        {metrics}

        Prepare a financial report including:

        1. Startup costs
        2. Monthly operating expenses
        3. Estimated revenue
        4. Estimated profit
        5. Profit margin
        6. Return on Investment (ROI)
        7. Financial risks
        8. Cost-saving recommendations

        Use the MCP calculated values for profit,
        profit margin and ROI.

        Clearly label all financial figures as estimates.
        """

        return self.llm.generate_response(final_prompt)


import asyncio

from app.llm.gemini_provider import GeminiProvider
from app.tools.customer_mcp_client import run_customer_tools


class CustomerSupportAgent:

    def __init__(self):
        self.llm = GeminiProvider()

    def handle_customer_queries(self, business_analysis):

        prompt = f"""
        You are a professional Customer Support Specialist.

        BUSINESS INFORMATION:
        {business_analysis}

        Prepare a customer support strategy.

        Include:

        1. Common customer questions and answers
        2. Customer complaint handling
        3. Suggested solutions for common problems
        4. Customer communication guidelines
        5. Customer satisfaction improvement strategies
        6. Escalation procedures for serious complaints

        Provide professional, friendly and practical responses.
        Do not invent specific company policies or guarantees.
        """

        response = self.llm.generate_response(prompt)

        return response

    def save_customer_information(self, name, email, query):

        result = asyncio.run(run_customer_tools(
            name=name,
            email=email,
            query=query
        ))

        return result


from app.llm.gemini_provider import GeminiProvider


class BusinessReportAgent:

    def __init__(self):
        self.llm = GeminiProvider()

    def generate_report(
        self,
        research_report,
        business_analysis,
        marketing_strategy,
        financial_report,
        operations_plan,
        sales_strategy,
        customer_support_plan
    ):

        prompt = f"""
        You are a professional Business Intelligence Consultant.

        Create a concise and actionable business report
        using the information provided below.

        RESEARCH:
        {research_report}

        BUSINESS ANALYSIS:
        {business_analysis}

        MARKETING:
        {marketing_strategy}

        FINANCIAL:
        {financial_report}

        OPERATIONS:
        {operations_plan}

        SALES:
        {sales_strategy}

        CUSTOMER SUPPORT:
        {customer_support_plan}

        Use these sections:

        1. Executive Summary
        2. Business Overview
        3. Market Opportunities
        4. Marketing and Sales Strategy
        5. Financial Overview
        6. Operations and Customer Support
        7. Risks and Challenges
        8. Final Recommendations

        Instructions:
        - Keep the complete report under 700 words.
        - Use clear headings and bullet points.
        - Avoid repeating information.
        - Highlight the most important insights.
        - Label financial figures as estimates.
        - Do not invent verified market data.
        - Give practical recommendations.
        - Use simple professional English.
        """

        response = self.llm.generate_response(prompt)

        return response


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
        You are a professional Business Report Generator.

        Combine the following reports into one comprehensive
        and professional business report.

        RESEARCH REPORT:
        {research_report}

        BUSINESS ANALYSIS:
        {business_analysis}

        MARKETING STRATEGY:
        {marketing_strategy}

        FINANCIAL REPORT:
        {financial_report}

        OPERATIONS PLAN:
        {operations_plan}

        SALES STRATEGY:
        {sales_strategy}

        CUSTOMER SUPPORT PLAN:
        {customer_support_plan}

        Prepare the final report with these sections:

        1. Executive Summary
        2. Business Overview
        3. Market Opportunities
        4. Business Strategy
        5. Marketing Plan
        6. Financial Overview
        7. Operations Plan
        8. Sales Strategy
        9. Customer Support Plan
        10. Risks and Challenges
        11. Final Recommendations

        Requirements:
        - Avoid unnecessary repetition.
        - Organise information clearly.
        - Highlight important business insights.
        - Keep financial figures clearly labelled as estimates.
        - Provide practical recommendations.
        """

        response = self.llm.generate_response(prompt)

        return response

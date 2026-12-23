
from app.llm.gemini_provider import GeminiProvider


class SalesStrategyAgent:

    def __init__(self):

        self.llm = GeminiProvider()

    def create_sales_strategy(
        self,
        business_analysis,
        marketing_strategy,
        financial_report
    ):

        prompt = f"""
        You are a professional Sales Strategy Consultant.

        BUSINESS ANALYSIS:
        {business_analysis}

        MARKETING STRATEGY:
        {marketing_strategy}

        FINANCIAL REPORT:
        {financial_report}

        Create a practical sales strategy.

        Include:

        1. Target customers
        2. Lead generation strategies
        3. Sales techniques
        4. Customer conversion strategies
        5. Sales targets and KPIs
        6. Customer retention strategies
        7. Sales improvement recommendations

        Provide realistic and actionable suggestions.
        """

        response = self.llm.generate_response(prompt)

        return response

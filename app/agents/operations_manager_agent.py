
from app.llm.gemini_provider import GeminiProvider


class OperationsManagerAgent:

    def __init__(self):

        self.llm = GeminiProvider()

    def create_operations_plan(
        self,
        business_analysis,
        marketing_strategy,
        financial_report
    ):

        prompt = f"""
        You are a professional Operations Manager.

        BUSINESS ANALYSIS:
        {business_analysis}

        MARKETING STRATEGY:
        {marketing_strategy}

        FINANCIAL REPORT:
        {financial_report}

        Create a practical business operations plan.

        Include:

        1. Daily business operations
        2. Required resources and team roles
        3. Task allocation and responsibilities
        4. Implementation timeline
        5. Operational risks
        6. Solutions to operational problems
        7. Performance monitoring and KPIs

        Give realistic and actionable recommendations.
        """

        response = self.llm.generate_response(prompt)

        return response

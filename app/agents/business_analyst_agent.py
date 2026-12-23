
from app.llm.gemini_provider import GeminiProvider


class BusinessAnalystAgent:

    def __init__(self):

        self.llm = GeminiProvider()

    def analyse(self, research_report):

        prompt = f"""
        You are a professional Business Analyst.

        Analyse the following research report:

        {research_report}

        Provide:

        1. Business opportunities
        2. Potential target customers
        3. Possible revenue models
        4. Business risks
        5. Growth strategies

        Give practical and realistic recommendations.
        """

        response = self.llm.generate_response(prompt)

        return response

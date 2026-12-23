
from app.llm.gemini_provider import GeminiProvider


class MarketingStrategistAgent:

    def __init__(self):

        self.llm = GeminiProvider()

    def create_strategy(self, business_analysis):

        prompt = f"""
        You are a professional Marketing Strategist.

        Analyse the following business analysis:

        {business_analysis}

        Create a practical marketing strategy.

        Include:

        1. Target audience
        2. Marketing channels
        3. Social media strategy
        4. Customer acquisition strategy
        5. Marketing budget recommendations
        6. Brand positioning
        7. Expected marketing outcomes

        Give realistic and actionable recommendations.
        """

        response = self.llm.generate_response(prompt)

        return response


import os
import time

from dotenv import load_dotenv
from google import genai


class GeminiProvider:

    def __init__(self):

        load_dotenv()

        api_key = os.getenv("GEMINI_API_KEY")

        if not api_key:
            raise ValueError("Gemini API key not found!")

        self.client = genai.Client(api_key=api_key)

        self.model = "gemini-3.5-flash-lite"

    def generate_response(self, prompt):

        for attempt in range(5):

            try:

                response = self.client.models.generate_content(
                    model=self.model,
                    contents=prompt
                )

                if not response.text:
                    raise ValueError(
                        "Gemini returned an empty response."
                    )

                return response.text

            except Exception as error:

                if "503" in str(error) and attempt < 4:

                    wait_time = 5 * (attempt + 1)

                    print(
                        f"Gemini is busy. Retrying in "
                        f"{wait_time} seconds... "
                        f"({attempt + 1}/5)"
                    )

                    time.sleep(wait_time)

                else:
                    raise

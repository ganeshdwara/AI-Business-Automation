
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

        max_attempts = 5

        for attempt in range(max_attempts):

            try:

                response = self.client.models.generate_content(
                    model=self.model,
                    contents=prompt,
                    config={
                        "max_output_tokens": 600,
                        "temperature": 0.4
                    }
                )

                if not response.text:
                    raise ValueError(
                        "Gemini returned an empty response."
                    )

                return response.text

            except Exception as error:

                error_message = str(error)

                is_temporary = (
                    "503" in error_message
                    or "429" in error_message
                    or "504" in error_message
                )

                if is_temporary and attempt < max_attempts - 1:

                    wait_time = 10 * (attempt + 1)

                    print(
                        f"Gemini temporarily unavailable. "
                        f"Retrying in {wait_time} seconds "
                        f"({attempt + 1}/{max_attempts})"
                    )

                    time.sleep(wait_time)

                else:
                    raise

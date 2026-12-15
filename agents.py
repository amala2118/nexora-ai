
# NEXORA AI Marketing Agency
# Author: Amala Elsa Joseph

import os
import time
from google import genai
from google.genai import errors
from dotenv import load_dotenv

load_dotenv()

AGENTS = [
    (
        "Agency Manager",
        "Define campaign objectives and prepare a task plan."
    ),
    (
        "Market Researcher",
        "Analyze the market, competitors, trends and opportunities. "
        "Clearly identify assumptions and unverified information."
    ),
    (
        "Audience Analyst",
        "Identify target audiences, customer personas, "
        "needs and buying behavior."
    ),
    (
        "Marketing Strategist",
        "Develop marketing strategies, campaign channels, "
        "budget allocation and measurable objectives."
    ),
    (
        "Content Creator",
        "Create engaging content ideas, video concepts "
        "and promotional materials."
    ),
    (
        "Copywriter",
        "Write advertising copy, headlines, slogans, "
        "emails and calls to action."
    ),
    (
        "Social Media Manager",
        "Create a seven-day social media content calendar "
        "with captions, platforms and hashtags."
    ),
    (
        "Performance Analyst",
        "Evaluate the proposed campaign, identify risks, "
        "recommend KPIs and suggest improvements. "
        "Do not invent actual performance results."
    )
]


def run_agent(name, role, business_details, previous_results):
    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError("Gemini API key is missing.")

    client = genai.Client(api_key=api_key)

    context = "\n\n".join(
        f"{agent}: {result}"
        for agent, result in previous_results.items()
    )

    prompt = f"""
You are the {name} of NEXORA AI Marketing Agency.

Your responsibility:
{role}

Business and campaign information:
{business_details}

Reports from previous AI agents:
{context if context else "No previous reports."}

Instructions:
- Collaborate using previous agents' reports.
- Provide practical and professional recommendations.
- Use clear headings and bullet points.
- Avoid unnecessary repetition.
- Do not invent verified facts or actual statistics.
- Keep the response within approximately 300 words.
"""

    model_name = os.getenv(
        "GEMINI_MODEL",
        "gemini-3.5-flash-lite"
    )

    for attempt in range(5):
        try:
            print(f"{name}: Generating report...")

            response = client.models.generate_content(
                model=model_name,
                contents=prompt
            )

            if not response.text:
                raise RuntimeError(
                    f"No response received from {name}."
                )

            print(f"{name}: Completed successfully.")

            return response.text

        except errors.APIError as error:
            if error.code not in (429, 500, 502, 503, 504):
                raise

            if attempt == 4:
                raise

            wait_time = 5 * (2 ** attempt)

            print(
                f"{name}: Temporary API error. "
                f"Retrying in {wait_time} seconds..."
            )

            time.sleep(wait_time)


def run_agency(business_details, progress_callback=None):
    results = {}

    for index, (name, role) in enumerate(AGENTS):

        if progress_callback:
            progress_callback(index, name)

        result = run_agent(
            name,
            role,
            business_details,
            results
        )

        results[name] = result

        if index < len(AGENTS) - 1:
            time.sleep(3)

    return results

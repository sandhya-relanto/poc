from openai import OpenAI
import os

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def generate_battlecard(company, competitor, research):
    prompt = f"""Create battlecard:
Company: {company}
Competitor: {competitor}
Research: {research}
Format sections clearly"""

    res = client.chat.completions.create(
        model="gpt-4.1",
        messages=[{"role": "user", "content": prompt}]
    )
    return res.choices[0].message.content

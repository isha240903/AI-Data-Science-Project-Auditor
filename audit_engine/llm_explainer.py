
import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv(override=True)

client = Groq(
    api_key=os.getenv("GROQ_API_KEY").strip()
)

MODEL = "openai/gpt-oss-120b"


def explain_audit_results(audit_results):

    if not audit_results:
        return "No issues were detected. Your project passed the available automated checks!"

    findings_text = str(audit_results)

    prompt = f"""
    You are an expert Data Science and Machine Learning auditor.

    Analyze the following automated audit findings:

    {findings_text}

    For each finding, explain:

    1. What the issue means.
    2. Why it matters in a Data Science project.
    3. How to fix it.
    4. A practical recommendation.

    Use simple language and clear headings.
    Do not invent findings that are not provided.
    """

    try:
        response = client.chat.completions.create(
            model=MODEL,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.3
        )

        return response.choices[0].message.content

    except Exception as e:
        return f"AI explanation failed: {str(e)}"

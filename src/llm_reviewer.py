import os
from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def get_llm_review(diff: str, static_findings: dict) -> str:
    """Sends the filtered diff and static findings to the LLM for deep architectural review."""
    if not diff.strip():
        return "No code changes detected."

    max_chars = 30000 
    truncated_diff = diff[:max_chars] + ("\n...[DIFF TRUNCATED]" if len(diff) > max_chars else "")

    system_prompt = """You are a Senior Backend Engineer reviewing a pull request. 
    Analyze the provided git diff and static analysis findings. 
    Focus on:
    1. Database Query Analysis (missing indexes, N+1 patterns, table scans).
    2. Code Context Review (duplicate logic, DRY/SOLID violations, architectural inconsistencies).
    
    Output a concise summary strictly adhering to this Markdown format:
    ###  DB Findings
    - [Point 1]
    
    ###  Code Context Findings
    - [Point 1]
    
    ###  Risk Level
    [Low / Medium / High]
    
    ###  Suggested Improvements
    - [Point 1]
    """

    user_prompt = f"Static Analysis Pre-Scan Findings:\n{static_findings}\n\nGit Diff to Review:\n{truncated_diff}"

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            temperature=0.2 
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Error connecting to LLM: {str(e)}"
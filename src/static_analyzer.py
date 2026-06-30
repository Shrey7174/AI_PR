import re
from typing import Dict, List

def run_static_analysis(diff_text: str) -> Dict[str, List[str]]:
    """Runs a rule-based scan on the diff to save LLM tokens."""
    findings = {
        "db_issues": [],
        "code_issues": []
    }

    if re.search(r'SELECT\s+\*\s+FROM', diff_text, re.IGNORECASE):
        findings["db_issues"].append("Detected 'SELECT *'. Specify required columns to prevent large table scans.")

    if re.search(r'(for|while).*:\n\s*.*(SELECT|UPDATE|INSERT|DELETE|\.query|\.filter)', diff_text, re.IGNORECASE):
        findings["db_issues"].append("Potential N+1 query pattern detected: Database operation found within a loop.")

    if re.search(r'^\+.*print\(', diff_text, flags=re.MULTILINE):
        findings["code_issues"].append("Leftover print() statements detected in the code diff.")

    return findings